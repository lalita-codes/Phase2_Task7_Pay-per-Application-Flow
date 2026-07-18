"""
=====================================================
Task 7 - Recommendation Ranking Module

Purpose:
--------
Ranks jobs based on generated match scores.


Input:
------
Student-job match scores


Example:

student_id | job_id | score

S001        J001      88
S001        J002      70



Output:
-------
Top ranked jobs for every student.


Generated File:
---------------

outputs/recommendations.csv


Why needed:
-----------
A recommendation system is not only
about predicting similarity.

It must show the most valuable jobs
first.

Ranking directly impacts:

- student experience
- paid application conversion
- marketplace quality



Edge Cases:
-----------

1. No jobs available
2. Empty scores dataframe
3. Invalid student ID
4. Missing score values
5. Duplicate jobs

=====================================================
"""


# =====================================================
# Imports
# =====================================================


import pandas as pd


from pathlib import Path


from src.logger import create_logger


from src.utils import (
    save_dataframe,
    create_directory
)



# =====================================================
# Logger
# =====================================================


logger = create_logger(
    "ranking",
    "logs/demo_run_log.txt"
)



# =====================================================
# Validate Match Data
# =====================================================


def validate_match_data(
        matches
):

    """
    Validates input dataframe.

    Required columns:

    student_id
    job_id
    match_score

    """

    required_columns = [

        "student_id",

        "job_id",

        "match_score"

    ]


    missing = (

        set(required_columns)

        -

        set(matches.columns)

    )


    if missing:

        raise ValueError(
            f"Missing columns: {missing}"
        )


    return True



# =====================================================
# Rank Single Student Jobs
# =====================================================


def rank_student_jobs(
        matches,
        student_id,
        top_k=5
):

    """
    Generates recommendations
    for one student.


    Example:

    Input:

    Student:
    S001


    Output:


    Rank | Job | Score

    1      J001 88

    2      J005 80


    """


    try:


        validate_match_data(
            matches
        )


        # Check student exists

        student_matches = matches[

            matches["student_id"]

            ==

            student_id

        ]



        if student_matches.empty:


            logger.warning(

                f"No jobs found for {student_id}"

            )


            return pd.DataFrame()



        # Remove invalid scores

        student_matches = (

            student_matches

            .dropna(
                subset=[
                    "match_score"
                ]
            )

        )



        # Remove duplicate jobs

        student_matches = (

            student_matches

            .drop_duplicates(
                subset=[
                    "job_id"
                ]
            )

        )



        # Sort highest score first

        ranked = (

            student_matches

            .sort_values(

                by="match_score",

                ascending=False

            )

            .head(top_k)

        )



        # Add ranking number

        ranked["rank"] = range(

            1,

            len(ranked)+1

        )


        logger.info(

            f"Generated {len(ranked)} recommendations for {student_id}"

        )


        return ranked



    except Exception as error:


        logger.error(

            f"Ranking failed: {error}"

        )


        raise



# =====================================================
# Rank All Students
# =====================================================


def rank_all_students(
        matches,
        top_k=5
):

    """
    Generates recommendations
    for every student.


    Used for:

    - evaluation
    - CSV output
    - demo


    """


    try:


        validate_match_data(
            matches
        )


        all_rankings = []



        students = (

            matches["student_id"]

            .unique()

        )



        for student_id in students:


            ranked = rank_student_jobs(

                matches,

                student_id,

                top_k

            )


            if not ranked.empty:


                all_rankings.append(
                    ranked
                )



        if not all_rankings:


            raise ValueError(

                "No recommendations generated"

            )


        final_results = pd.concat(

            all_rankings,

            ignore_index=True

        )


        return final_results



    except Exception as error:


        logger.error(

            f"Complete ranking failed: {error}"

        )


        raise



# =====================================================
# Save Recommendation Output
# =====================================================


def save_recommendations(
        recommendations,
        output_path="outputs/baseline_scores.csv"

):

    """
    Saves final ranked recommendations.

    """

    try:


        if recommendations.empty:


            raise ValueError(

                "No recommendations to save"

            )



        create_directory(

            Path(output_path).parent

        )


        save_dataframe(

            recommendations,

            output_path

        )


        logger.info(

            "Recommendations saved successfully"

        )



    except Exception as error:


        logger.error(

            f"Saving recommendations failed: {error}"

        )


        raise

# =====================================================
# Save Tuned Results
# =====================================================

def save_tuned_results(
        tuned_results,
        output_path="outputs/tuned_results.csv"
):

    """
    Saves tuned recommendation scores.

    Output:
    outputs/tuned_results.csv
    """

    try:

        if tuned_results.empty:

            raise ValueError(
                "No tuned results available"
            )


        create_directory(
            Path(output_path).parent
        )


        save_dataframe(
            tuned_results,
            output_path
        )


        logger.info(
            "Tuned results saved successfully"
        )


    except Exception as error:

        logger.error(
            f"Saving tuned results failed: {error}"
        )

        raise