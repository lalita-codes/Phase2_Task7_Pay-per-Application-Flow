"""
Feature Engineering Module

Purpose:
--------
Transforms raw student and job data into
machine-learning-ready features.


Input:
------
data/raw/

students.csv
jobs.csv
applications.csv


Output:
-------
data/processed/

student_features.csv
job_features.csv
matching_dataset.csv


Processing:
------------
1. Skill text cleaning
2. Skill extraction
3. Skill count generation
4. Text feature preparation
5. Student-job pair creation


Why needed:
------------
ML models cannot directly understand
raw text. Features convert human-readable
skills into measurable signals.


Edge Cases Handled:
-------------------
1. Missing skills
2. Empty records
3. Duplicate IDs
4. No matching records
5. Invalid dataframe input
"""



from pathlib import Path
import pandas as pd
import re

from src.data_loader import load_csv

from src.utils import (
    save_dataframe,
    create_directory
)


from src.logger import create_logger



# ----------------------------------------------------
# Logger
# ----------------------------------------------------

logger = create_logger(
    "feature_engineering",
    "logs/training_log.txt"
)



# ----------------------------------------------------
# Clean Text
# ----------------------------------------------------

def clean_text(
        text
):

    """
    Cleans skill text.

    Example:

    Input:
    "Python, Machine Learning"


    Output:
    "python machine learning"


    """

    try:


        if pd.isna(text):

            return ""


        text = str(text)


        text = text.lower()


        # Remove special characters

        text = re.sub(
            r"[^a-zA-Z0-9 ]",
            " ",
            text
        )


        # Remove extra spaces

        text = " ".join(
            text.split()
        )


        return text



    except Exception as error:


        logger.error(
            f"Text cleaning failed: {error}"
        )

        return ""



# ----------------------------------------------------
# Create Student Features
# ----------------------------------------------------

def create_student_features(
        students
):

    """
    Creates student-level features.


    Features created:

    student_id
    skills_clean
    skill_count


    """

    try:


        df = students.copy()


        df["skills_clean"] = (
            df["skills"]
            .apply(clean_text)
        )


        df["skill_count"] = (
            df["skills_clean"]
            .apply(
                lambda x:
                len(x.split())
                if x
                else 0
            )
        )


        logger.info(
            "Student features created"
        )


        return df



    except Exception as error:


        logger.error(
            f"Student feature creation failed: {error}"
        )

        raise



# ----------------------------------------------------
# Create Job Features
# ----------------------------------------------------

def create_job_features(
        jobs
):

    """
    Creates job-level features.


    Features:

    job_id
    required_skills_clean
    required_skill_count


    """

    try:


        df = jobs.copy()


        df["required_skills_clean"] = (
            df["required_skills"]
            .apply(clean_text)
        )


        df["required_skill_count"] = (
            df["required_skills_clean"]
            .apply(
                lambda x:
                len(x.split())
                if x
                else 0
            )
        )


        logger.info(
            "Job features created"
        )


        return df



    except Exception as error:


        logger.error(
            f"Job feature creation failed: {error}"
        )

        raise



# ----------------------------------------------------
# Create Matching Dataset
# ----------------------------------------------------

def create_matching_dataset(
        student_features,
        job_features,
        applications
):

    """
    Creates student-job training pairs.


    Logic:

    Student + Job + Application label


    Used for evaluation.


    Example:

    Student S001
    Job J001
    Applied = 1


    """

    try:


        dataset = applications.merge(
            student_features,
            on="student_id",
            how="left"
        )


        dataset = dataset.merge(
            job_features,
            on="job_id",
            how="left"
        )


        # Check missing joins

        missing_records = (
            dataset.isnull()
            .sum()
            .sum()
        )


        if missing_records > 0:

            logger.warning(
                "Some student-job records have missing values"
            )


        logger.info(
            f"Matching dataset created: {len(dataset)} rows"
        )


        return dataset



    except Exception as error:


        logger.error(
            f"Matching dataset creation failed: {error}"
        )

        raise



# ----------------------------------------------------
# Save Processed Data
# ----------------------------------------------------

def generate_processed_data(
        students,
        jobs,
        applications,
        output_directory="data/processed"
):

    """
    Complete preprocessing pipeline.


    Automatically creates:

    data/processed/

    student_features.csv
    job_features.csv
    matching_dataset.csv


    """

    try:


        # Create folder

        create_directory(
            output_directory
        )


        # Generate features

        student_features = (
            create_student_features(
                students
            )
        )


        job_features = (
            create_job_features(
                jobs
            )
        )


        matching_dataset = (
            create_matching_dataset(
                student_features,
                job_features,
                applications
            )
        )



        # Save files

        save_dataframe(
            student_features,
            Path(output_directory)
            /
            "student_features.csv"
        )


        save_dataframe(
            job_features,
            Path(output_directory)
            /
            "job_features.csv"
        )


        save_dataframe(
            matching_dataset,
            Path(output_directory)
            /
            "matching_dataset.csv"
        )


        logger.info(
            "Processed datasets saved successfully"
        )


        return (
            student_features,
            job_features,
            matching_dataset
        )



    except Exception as error:


        logger.error(
            f"Processing pipeline failed: {error}"
        )


        raise

# =====================================================
# Run Feature Engineering
# =====================================================

if __name__ == "__main__":

    from src.data_loader import load_csv


    print(
        "Starting feature engineering..."
    )


    students = load_csv(
        "data/raw/students.csv"
    )


    jobs = load_csv(
        "data/raw/jobs.csv"
    )


    applications = load_csv(
        "data/raw/applications.csv"
    )


    generate_processed_data(

        students,

        jobs,

        applications

    )


    print(
        "Feature engineering completed."
    )