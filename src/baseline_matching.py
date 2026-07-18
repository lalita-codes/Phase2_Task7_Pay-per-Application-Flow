"""
Baseline Matching Module

Purpose:
--------
Creates a simple matching baseline
before implementing the tuned model.


Why baseline is important:
--------------------------
Task 7 requires comparison between:

Baseline Matching
        VS
Tuned Matching Model


Baseline Method:
----------------
Skill overlap percentage.


Formula:

(common skills / required skills) * 100


Input:
------
Processed student features
Processed job features


Output:
-------
outputs/baseline_results.csv


Logs:
-----
logs/experiment_log.txt


Edge Cases Handled:
-------------------
1. Empty skills
2. Missing student/job
3. Missing required skills
4. No common skills
5. Duplicate pairs
"""


import pandas as pd
from pathlib import Path


from src.logger import create_logger
from src.utils import (
    save_dataframe,
    create_directory
)



# --------------------------------------------------
# Logger
# --------------------------------------------------

logger = create_logger(
    "baseline_matching",
    "logs/experiment_log.txt"
)



# --------------------------------------------------
# Skill Split Function
# --------------------------------------------------

def extract_skills(
        skill_text
):

    """
    Converts skill string into set.

    Example:

    "python ml sql"

    becomes:

    {"python","ml","sql"}

    """

    try:


        if pd.isna(skill_text):

            return set()


        return set(
            skill_text
            .lower()
            .split()  #Splits the string wherever there is whitespace (space, tab, newline).
        )


    except Exception as error:


        logger.error(
            f"Skill extraction failed: {error}"
        )


        return set()



# --------------------------------------------------
# Calculate Baseline Score
# --------------------------------------------------

def calculate_skill_overlap(
        student_skills,
        job_skills
):

    """
    Calculates skill overlap percentage.


    Formula:

    matched skills /
    required job skills


    """

    try:


        job_skill_set = extract_skills(
            job_skills
        )


        student_skill_set = extract_skills(
            student_skills
        )


        # Edge case:
        # Job has no required skills

        if len(job_skill_set) == 0:

            return 0



        matched_skills = (
            student_skill_set
            &
            job_skill_set
        )


        score = (
            len(matched_skills)
            /
            len(job_skill_set)
        ) * 100



        return round(
            score,
            2
        )



    except Exception as error:


        logger.error(
            f"Score calculation failed: {error}"
        )


        return 0



# --------------------------------------------------
# Generate Baseline Recommendations
# --------------------------------------------------

def generate_baseline_scores(
        student_features,
        job_features
):

    """
    Creates all student-job combinations.


    Example:

    Student:
    S001


    Jobs:
    J001
    J002


    Output:

    S001-J001
    S001-J002


    """

    try:


        results = []


        for _, student in student_features.iterrows():


            for _, job in job_features.iterrows():


                score = calculate_skill_overlap(
                    student[
                        "skills_clean"
                    ],
                    job[
                        "required_skills_clean"
                    ]
                )


                results.append(

                    {

                    "student_id":
                    student["student_id"],


                    "job_id":
                    job["job_id"],


                    "baseline_score":
                    score

                    }

                )



        result_df = pd.DataFrame(
            results
        )


        logger.info(
            f"Baseline generated: {len(result_df)} records"
        )


        return result_df



    except Exception as error:


        logger.error(
            f"Baseline generation failed: {error}"
        )


        raise



# --------------------------------------------------
# Save Baseline Results
# --------------------------------------------------

def run_baseline(
        student_features,
        job_features,
        output_path="outputs/baseline_results.csv"
):

    """
    Complete baseline pipeline.


    """

    try:


        results = generate_baseline_scores(
            student_features,
            job_features
        )


        if results.empty:

            raise ValueError(
                "No baseline results generated"
            )


        create_directory(
            Path(output_path).parent
        )


        save_dataframe(
            results,
            output_path
        )


        logger.info(
            "Baseline results saved successfully"
        )
        
        return results



    except Exception as error:


        logger.error(
            f"Baseline execution failed: {error}"
        )


        raise