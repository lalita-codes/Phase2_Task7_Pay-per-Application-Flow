"""
=========================================================
Task 7 - Explainability Module
=========================================================

Purpose
-------
Generates human-readable explanations for every
recommended job.

Instead of showing only a numerical match score,
this module explains WHY a recommendation was made.

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

from pathlib import Path

import pandas as pd

import json


from src.logger import create_logger

from src.utils import (

    create_directory

)



# =====================================================
# Logger
# =====================================================

logger = create_logger(

    "explainability",

    "logs/demo_run_log.txt"

)

# =====================================================
# Extract Skill Set
# =====================================================

def extract_skill_set(
        skill_text
):
    """
    Converts skill string into a Python set.

    Example

    Input

    "python sql machine-learning"

    Output

    {
        python,
        sql,
        machine-learning
    }

    Returns empty set if skill text
    is missing.

    """

    try:

        if pd.isna(skill_text):

            return set()

        return set(

            skill_text

            .lower()

            .split()

        )

    except Exception as error:

        logger.error(

            f"Skill extraction failed: {error}"

        )

        return set()
    
# =====================================================
# Explain Skill Matching
# =====================================================

def explain_skill_match(
        student_skills,
        job_skills
):
    """
    Generates skill matching explanation.

    Example

    Student Skills

    Python SQL ML

    Job Skills

    Python SQL AWS

    Output

    2 out of 3 required skills matched.

    """

    try:

        student_set = extract_skill_set(
            student_skills
        )

        job_set = extract_skill_set(
            job_skills
        )

        matched = (

            student_set

            &

            job_set

        )

        total_required = len(job_set)

        matched_count = len(matched)

        if total_required == 0:

            return (

                "No required skills "

                "available."

            )

        percentage = (

            matched_count /

            total_required

        ) * 100

        explanation = (

            f"{matched_count} out of "

            f"{total_required} required "

            f"skills matched "

            f"({percentage:.2f}%)."

        )

        return explanation

    except Exception as error:

        logger.error(

            f"Skill explanation failed: {error}"

        )

        return "Skill explanation unavailable."
    
# =====================================================
# Explain Experience Match
# =====================================================

def explain_experience(
        student,
        job
):
    """
    Explains whether candidate experience
    satisfies job requirements.

    Handles different experience
    column names safely.

    """

    try:
        # -------------------------------
        # Get student experience
        # -------------------------------

        if "experience_years" in student.index:

            student_exp = student[
                "experience_years"
            ]

        elif "experience" in student.index:

            student_exp = student[
            "experience"
        ]

        else:

            return (
                "Student experience "
                "information unavailable."
            )
        
        # -------------------------------
        # Get job requirement
        # -------------------------------

        if "experience_required" not in job.index:

            return (
                "Job experience "
                "requirement unavailable."
            )

        required_exp = job[
            "experience_required"
        ]

        if student_exp >= required_exp:

            return (

                f"Experience requirement "

                f"satisfied "

                f"({student_exp} years "

                f">= {required_exp} years)."

            )

        return (

            f"Experience below job "

            f"requirement "

            f"({student_exp} years "

            f"< {required_exp} years)."

        )

    except Exception as error:

        logger.error(

            f"Experience explanation failed: {error}"

        )

        return "Experience explanation unavailable."
    
# =====================================================
# Explain Final Match Score
# =====================================================

def explain_match_score(
        recommendation
):
    """
    Generates explanation for
    overall match score.

    """

    try:

        score = recommendation[
            "match_score"
        ]

        if score >= 85:

            return (

                f"Excellent overall match "

                f"({score:.2f}%)."

            )

        elif score >= 70:

            return (

                f"Strong overall match "

                f"({score:.2f}%)."

            )

        elif score >= 50:

            return (

                f"Moderate overall match "

                f"({score:.2f}%)."

            )

        return (

            f"Low overall match "

            f"({score:.2f}%)."

        )

    except Exception as error:

        logger.error(

            f"Score explanation failed: {error}"

        )

        return "Match score unavailable."
    
# =====================================================
# Generate Recommendation Explanation
# =====================================================

def generate_explanation(
        recommendation,
        student_features,
        job_features
):
    """
    Generates a complete explanation for one
    recommendation.

    Purpose
    -------
    Converts numerical recommendation scores
    into simple human-readable text.

    """

    try:

        logger.info(
            "Generating recommendation explanation..."
        )

        # ------------------------------------------
        # Get student information
        # ------------------------------------------

        student = student_features[

            student_features["student_id"]

            ==

            recommendation["student_id"]

        ]

        if student.empty:

            raise ValueError(
                "Student not found."
            )

        student = student.iloc[0]

        # ------------------------------------------
        # Get job information
        # ------------------------------------------

        job = job_features[

            job_features["job_id"]

            ==

            recommendation["job_id"]

        ]

        if job.empty:

            raise ValueError(
                "Job not found."
            )

        job = job.iloc[0]

        # ------------------------------------------
        # Build explanation line by line
        # ------------------------------------------

        explanation = []

        explanation.append(
            "=" * 60
        )

        explanation.append(
            "TASK 7 - RECOMMENDATION EXPLANATION"
        )

        explanation.append(
            "=" * 60
        )

        explanation.append("")

        explanation.append(
            f"Student ID : {student['student_id']}"
        )

        if "student_name" in student.index:

            explanation.append(
                f"Student Name : {student['student_name']}"
            )

        explanation.append("")

        explanation.append(
            f"Recommended Job : {job['job_id']}"
        )

        if "job_title" in job.index:

            explanation.append(
                f"Job Title : {job['job_title']}"
            )

        explanation.append("")

        explanation.append(
            f"Final Match Score : "
            f"{recommendation['match_score']:.2f}%"
        )

        explanation.append("")

        explanation.append(
            explain_match_score(
                recommendation
            )
        )

        explanation.append("")

        explanation.append(
            explain_skill_match(

                student["skills_clean"],

                job["required_skills_clean"]

            )

        )

        explanation.append("")

        explanation.append(

            explain_experience(

                student,

                job

            )

        )

        explanation.append("")

        if "rank" in recommendation.index:

            explanation.append(

                f"Recommendation Rank : "

                f"{recommendation['rank']}"

            )

        explanation.append("")

        explanation.append(
            "=" * 60
        )

        return "\n".join(
            explanation
        )

    except Exception as error:

        logger.error(
            f"Explanation generation failed: {error}"
        )

        raise

# =====================================================
# Save Explanation Report
# =====================================================

def save_explanation_report(
        explanation,
        output_path="outputs/explanation_report.txt"
):
    """
    Saves explanation to a text file.

    This report acts as documentation
    and evidence during evaluation.

    """

    try:

        logger.info(
            "Saving explanation report..."
        )

        create_directory(
            Path(output_path).parent
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                explanation
            )

        logger.info(
            "Explanation report saved successfully."
        )

    except Exception as error:

        logger.error(
            f"Saving explanation failed: {error}"
        )

        raise

# =====================================================
# Save Demo Output
# =====================================================

def save_demo_output(
        recommendation,
        explanation,
        output_path="outputs/demo_output.json"
):
    """
    Saves recommendation and explanation
    in JSON format.


    """

    try:

        logger.info(
            "Saving demo output..."
        )

        output = {

            "student_id":

            recommendation["student_id"],

            "job_id":

            recommendation["job_id"],

            "match_score":

            float(

                recommendation["match_score"]

            ),

            "explanation":

            explanation

        }

        with open(

            output_path,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                output,

                file,

                indent=4

            )

        logger.info(
            "Demo output saved successfully."
        )

    except Exception as error:

        logger.error(
            f"Demo output failed: {error}"
        )

        raise

# =====================================================
# Complete Explainability Pipeline
# =====================================================

def explain_recommendation(
        recommendation,
        student_features,
        job_features
):
    """
    Runs the complete explainability
    pipeline.

    """

    logger.info(
        "=" * 60
    )

    logger.info(
        "Explainability Started"
    )

    explanation = generate_explanation(

        recommendation,

        student_features,

        job_features

    )

    save_explanation_report(
        explanation
    )

    save_demo_output(

        recommendation,

        explanation

    )

    logger.info(
        "Explainability Completed Successfully"
    )

    logger.info(
        "=" * 60
    )

    return explanation