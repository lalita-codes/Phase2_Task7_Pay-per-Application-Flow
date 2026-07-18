"""
Data Loader Module

Purpose:
--------
Loads raw datasets required for
Task 7 - Pay-per-Application Flow.

Datasets:
---------
1. Students dataset
2. Jobs dataset
3. Applications dataset


Input:
------
data/raw/

students.csv
jobs.csv
applications.csv


Output:
-------
Cleaned DataFrames


Why needed:
-----------
Matching quality depends on correct
input data. Bad data creates bad
recommendations.


Edge Cases Handled:
-------------------
1. Dataset file missing
2. Empty CSV file
3. Incorrect columns
4. Duplicate IDs
5. Missing values
6. Corrupted file format
"""


from pathlib import Path
import pandas as pd


from src.utils import (
    validate_columns
)

from src.logger import create_logger



# ----------------------------------------------------
# Logger setup
# ----------------------------------------------------

logger = create_logger(
    "data_loader",
    "logs/training_log.txt"
)



# ----------------------------------------------------
# Generic CSV Loader
# ----------------------------------------------------

def load_csv(
        file_path
):

    """
    Loads CSV file safely.

    Parameters:
    -----------
    file_path:
        CSV file location


    Returns:
    --------
    pandas DataFrame
    """

    try:

        path = Path(
            file_path
        )


        # Check file exists

        if not path.exists():

            raise FileNotFoundError(
                f"File not found: {path}"
            )


        # Read CSV

        dataframe = pd.read_csv(
            path
        )


        # Check empty file

        if dataframe.empty:

            raise ValueError(
                f"Empty dataset: {path}"
            )


        logger.info(
            f"Loaded dataset successfully: {path}"
        )


        return dataframe



    except Exception as error:


        logger.error(
            f"Dataset loading failed: {error}"
        )


        raise



# ----------------------------------------------------
# Load Students Dataset
# ----------------------------------------------------

def load_students(
        path
):

    """
    Loads student information.

    Required columns:

    student_id
    skills
    skill_score


    """

    students = load_csv(
        path
    )


    validate_columns(
        students,
        [
            "student_id",
            "skills"
        ]
    )


    # Remove duplicate students

    students = students.drop_duplicates(
        subset="student_id"
    )


    # Fill missing skills

    students["skills"] = (
        students["skills"]
        .fillna("")
    )


    logger.info(
        f"Students loaded: {len(students)}"
    )


    return students



# ----------------------------------------------------
# Load Jobs Dataset
# ----------------------------------------------------

def load_jobs(
        path
):

    """
    Loads job information.


    Required columns:

    job_id
    required_skills


    """

    jobs = load_csv(
        path
    )


    validate_columns(
        jobs,
        [
            "job_id",
            "required_skills"
        ]
    )


    jobs = jobs.drop_duplicates(
        subset="job_id"
    )


    jobs["required_skills"] = (
        jobs["required_skills"]
        .fillna("")
    )


    logger.info(
        f"Jobs loaded: {len(jobs)}"
    )


    return jobs



# ----------------------------------------------------
# Load Applications Dataset
# ----------------------------------------------------

def load_applications(
        path
):

    """
    Loads historical applications.

    Used as ground truth
    for evaluation.


    Required columns:

    student_id
    job_id
    applied


    """

    applications = load_csv(
        path
    )


    validate_columns(
        applications,
        [
            "student_id",
            "job_id",
            "applied"
        ]
    )


    applications = applications.drop_duplicates(
        subset=[
            "student_id",
            "job_id"
        ]
    )


    logger.info(
        f"Applications loaded: {len(applications)}"
    )


    return applications



# ----------------------------------------------------
# Load Complete Dataset
# ----------------------------------------------------

def load_all_data(
        data_directory="data/raw"
):

    """
    Loads complete Task 7 dataset.

    Returns:
    --------

    students,
    jobs,
    applications


    Used by:
    --------

    main.py

    """

    try:


        students = load_students(
            Path(data_directory)
            /
            "students.csv"
        )


        jobs = load_jobs(
            Path(data_directory)
            /
            "jobs.csv"
        )


        applications = load_applications(
            Path(data_directory)
            /
            "applications.csv"
        )


        logger.info(
            "All datasets loaded successfully"
        )


        return (
            students,
            jobs,
            applications
        )



    except Exception as error:


        logger.error(
            f"Complete data loading failed: {error}"
        )


        raise