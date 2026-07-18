"""
=========================================================
Task 7 - Recommendation Validation Module
=========================================================

Purpose
-------
Validates recommendations before they are
forwarded to the payment and application flow.

This module ensures that only valid
recommendations are allowed.

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

from pathlib import Path

import json

import pandas as pd


from src.logger import create_logger

from src.utils import (

    save_dataframe,

    save_json,

    create_directory

)


# =====================================================
# Logger
# =====================================================

logger = create_logger(

    "validation",

    "logs/validation.log"

)

# =====================================================
# Validate Required Columns
# =====================================================

def validate_columns(
        dataframe,
        required_columns
):
    """
    Checks whether all required columns
    exist in the dataframe.

    Returns
    -------

    True if valid.

    Raises
    ------

    ValueError if any column is missing.

    """

    try:

        missing_columns = (

            set(required_columns)

            -

            set(dataframe.columns)

        )

        if missing_columns:

            raise ValueError(

                f"Missing columns: {missing_columns}"

            )

        return True

    except Exception as error:

        logger.error(

            f"Column validation failed: {error}"

        )

        raise

# =====================================================
# Validate Student
# =====================================================

def validate_student(
        student_id,
        student_features
):
    """
    Verifies that the student exists.

    """

    try:

        if student_id not in student_features[
            "student_id"
        ].values:

            return False

        return True

    except Exception as error:

        logger.error(

            f"Student validation failed: {error}"

        )

        return False
    
# =====================================================
# Validate Job
# =====================================================

def validate_job(
        job_id,
        job_features
):
    """
    Verifies that the job exists.

    """

    try:

        if job_id not in job_features[
            "job_id"
        ].values:

            return False

        return True

    except Exception as error:

        logger.error(

            f"Job validation failed: {error}"

        )

        return False
    
# =====================================================
# Validate Threshold
# =====================================================

def validate_threshold(
        match_score,
        threshold
):
    """
    Checks whether recommendation
    satisfies the configured threshold.

    """

    try:

        if pd.isna(match_score):

            return False

        if match_score >= threshold:

            return True

        return False

    except Exception as error:

        logger.error(

            f"Threshold validation failed: {error}"

        )

        return False
    
# =====================================================
# Validate Duplicate Application
# =====================================================

def already_applied(
        student_id,
        job_id,
        applications_df
):
    """
    Checks whether the student has
    already applied for the job.

    Prevents duplicate applications.

    """

    try:

        duplicate = applications_df[

            (applications_df["student_id"] == student_id)

            &

            (applications_df["job_id"] == job_id)

        ]

        return not duplicate.empty

    except Exception as error:

        logger.error(

            f"Duplicate application check failed: {error}"

        )

        return False
    
# =====================================================
# Validate Single Recommendation
# =====================================================

def validate_recommendation(
        recommendation,
        student_features,
        job_features,
        applications_df,
        threshold
):
    """
    Validates one recommendation.

    Returns
    Dictionary containing validation result.

    """

    try:

        student_id = recommendation[
            "student_id"
        ]

        job_id = recommendation[
            "job_id"
        ]

        match_score = recommendation[
            "match_score"
        ]


        result = {

            "student_id": student_id,

            "job_id": job_id,

            "match_score": match_score,

            "valid": True,

            "reason": "Recommendation approved"

        }


        # -----------------------------------------
        # Check student
        # -----------------------------------------

        if not validate_student(
            student_id,
            student_features
        ):

            result["valid"] = False

            result["reason"] = (
                "Student does not exist."
            )

            return result


        # -----------------------------------------
        # Check job
        # -----------------------------------------

        if not validate_job(
            job_id,
            job_features
        ):

            result["valid"] = False

            result["reason"] = (
                "Job does not exist."
            )

            return result


        # -----------------------------------------
        # Check match score
        # -----------------------------------------

        if pd.isna(match_score):

            result["valid"] = False

            result["reason"] = (
                "Match score missing."
            )

            return result


        # -----------------------------------------
        # Check threshold
        # -----------------------------------------

        if not validate_threshold(
            match_score,
            threshold
        ):

            result["valid"] = False

            result["reason"] = (

                f" Rejected because Match score  "
                " below threshold  "
                
                f"({match_score} < {threshold})"

            )

            return result


        # -----------------------------------------
        # Check duplicate application
        # -----------------------------------------

        if already_applied(
            student_id,
            job_id,
            applications_df
        ):

            result["valid"] = False

            result["reason"] = (
                "Student already applied."
            )

            return result


        return result


    except Exception as error:

        logger.error(

            f"Recommendation validation failed: {error}"

        )

        return {

            "student_id":

            recommendation.get(
                "student_id",
                None
            ),

            "job_id":

            recommendation.get(
                "job_id",
                None
            ),

            "valid":

            False,

            "reason":

            str(error)

        }
    
# =====================================================
# Validate All Recommendations
# =====================================================

def validate_all_recommendations(
        recommendations_df,
        student_features,
        job_features,
        applications_df,
        threshold
):
    """
    Validates complete recommendation dataframe.

    Used before payment/application flow.

    Returns
    -------

    Validation dataframe

    """

    try:

        logger.info(
            "Starting recommendation validation..."
        )


        results = []


        for _, recommendation in recommendations_df.iterrows():


            result = validate_recommendation(

                recommendation,

                student_features,

                job_features,

                applications_df,

                threshold

            )


            results.append(
                result
            )


        validation_df = pd.DataFrame(
            results
        )


        logger.info(

            "Recommendation validation completed."

        )


        return validation_df


    except Exception as error:

        logger.error(

            f"Bulk validation failed: {error}"

        )

        raise

# =====================================================
# Save Validation Report
# =====================================================

def save_validation_report(
        validation_df,
        output_path="outputs/validation_report.csv"
):
    """
    Saves validation results.

    """

    try:

        logger.info(
            "Saving validation report..."
        )


        create_directory(

            Path(output_path).parent

        )


        validation_df.to_csv(

            output_path,

            index=False

        )


        logger.info(

            "Validation report saved."

        )


    except Exception as error:

        logger.error(

            f"Saving validation report failed: {error}"

        )

        raise

# =====================================================
# Save Validation Summary
# =====================================================

def save_validation_summary(
        validation_df,
        output_path="outputs/validation_summary.json"
):
    """
    Creates validation summary.

    """

    try:

        logger.info(
            "Creating validation summary..."
        )


        total = len(
            validation_df
        )


        approved = len(

            validation_df[

                validation_df["valid"] == True

            ]

        )


        rejected = total - approved


        summary = {


            "total_recommendations":

            total,


            "approved":

            approved,


            "rejected":

            rejected,


            "success_rate":

            round(

                (approved / total) * 100,

                2

            )

            if total > 0

            else 0


        }


        create_directory(

            Path(output_path).parent

        )


        save_json(

            summary,

            output_path

        )


        logger.info(

            "Validation summary saved."

        )


    except Exception as error:

        logger.error(

            f"Summary generation failed: {error}"

        )

        raise

# =====================================================
# Run Complete Validation Pipeline
# =====================================================

def run_validation(
        recommendations_df,
        student_features,
        job_features,
        applications_df,
        threshold
):
    """
    Complete validation workflow.

    Flow:

    Recommendations

          ↓

    Validate

          ↓

    Save Report

          ↓

    Save Summary

          ↓

    Return Results


    """

    logger.info(
        "=" * 60
    )

    logger.info(
        "Validation Pipeline Started"
    )


    validation_df = validate_all_recommendations(

        recommendations_df,

        student_features,

        job_features,

        applications_df,

        threshold

    )


    save_validation_report(

        validation_df

    )


    save_validation_summary(

        validation_df

    )


    logger.info(

        "Validation Pipeline Completed"

    )

    logger.info(
        "=" * 60
    )


    return validation_df