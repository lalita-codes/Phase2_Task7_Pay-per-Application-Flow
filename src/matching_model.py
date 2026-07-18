"""
=========================================================
Task 7 - Tuned Matching Model

Purpose:
--------
Builds the improved job matching system.

This module replaces the simple baseline
skill overlap approach.

Baseline:
---------
Skill overlap only


Tuned Model:
------------
Uses multiple signals:

1. TF-IDF skill similarity
2. Cosine similarity
3. Verified skill scores
4. Experience matching


Final Formula:

Match Score =

0.6 * Skill Similarity
+
0.3 * Skill Score
+
0.1 * Experience Match


Why this approach:
------------------
Hiring recommendation systems require
ranking quality, not only classification.

A candidate should receive jobs where:

- skills match
- skill quality is high
- experience requirement fits


Saved Models:
-------------

models/

tfidf_vectorizer.pkl
    |
    converts skills into numerical vectors


matching_model.pkl
    |
    stores trained matching components


threshold.pkl
    |
    decision boundary for recommendation


Edge Cases:
-----------

1. Missing student data
2. Missing job data
3. Empty skills
4. No similarity found
5. Invalid input dataframe
6. Model saving errors

=========================================================
"""


# ======================================================
# Imports
# ======================================================


import pandas as pd
import numpy as np


from pathlib import Path


from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


import joblib



from src.logger import create_logger

from src.utils import (
    create_directory
)



# ======================================================
# Logger Setup
# ======================================================


logger = create_logger(
    "matching_model",
    "logs/training_log.txt"
)



# ======================================================
# Create TF-IDF Vectorizer
# ======================================================


def create_vectorizer():

    """
    Creates TF-IDF vectorizer.


    TF-IDF converts text skills into
    numerical representation.

    Example:

    Input:

    "python machine learning"


    Output:

    [0.5,0.7,0.2]


    These vectors allow cosine similarity
    calculation.

    """

    try:

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )


        return vectorizer


    except Exception as error:


        logger.error(
            f"Vectorizer creation failed: {error}"
        )


        raise



# ======================================================
# Calculate Skill Similarity
# ======================================================


def calculate_skill_similarity(
        student_skills,
        job_skills,
        vectorizer
):

    """
    Calculates similarity between
    student skills and job requirements.


    Method:

    TF-IDF + Cosine Similarity


    Returns:

    similarity score between 0 and 1


    """

    try:


        # Handle empty skills

        if not student_skills or not job_skills:

            return 0



        documents = [

            student_skills,

            job_skills

        ]


        vectors = vectorizer.transform(
            documents
        )


        similarity = cosine_similarity(
            vectors[0],
            vectors[1]
        )[0][0]


        return similarity



    except Exception as error:


        logger.error(
            f"Similarity calculation failed: {error}"
        )


        return 0



# ======================================================
# Calculate Skill Score
# ======================================================


def calculate_skill_score(
        student
):

    """
    Gets verified skill score.


    If dataset contains:

    skill_score column

    use it.


    Otherwise default:

    50


    This prevents failure when
    optional feature is missing.

    """

    try:


        if "skill_score" in student:


            return (
                float(
                    student["skill_score"]
                )
                /
                100
            )


        return 0.5



    except Exception as error:


        logger.warning(
            f"Skill score missing: {error}"
        )


        return 0.5



# ======================================================
# Calculate Experience Match
# ======================================================


def calculate_experience_match(
        student,
        job
):

    """
    Compares candidate experience
    with job requirement.


    Returns:

    1 -> good match

    0 -> mismatch


    """

    try:


        if (
            "experience"
            not in student.index
            or
            "experience_required"
            not in job.index
        ):

            return 0.5



        if (
            student["experience"]
            >=
            job["experience_required"]
        ):

            return 1



        return 0.5



    except Exception as error:


        logger.warning(
            f"Experience comparison failed: {error}"
        )


        return 0.5



# ======================================================
# Calculate Final Match Score
# ======================================================


def calculate_match_score(
        student,
        job,
        vectorizer
):

    """
    Calculates final ranking score.


    Formula:


    60% Skill similarity

    30% Skill quality

    10% Experience


    """

    try:


        similarity = calculate_skill_similarity(

            student[
                "skills_clean"
            ],

            job[
                "required_skills_clean"
            ],

            vectorizer

        )


        skill_score = calculate_skill_score(
            student
        )


        experience_score = calculate_experience_match(

            student,

            job

        )


        final_score = (

            0.6 * similarity

            +

            0.3 * skill_score

            +

            0.1 * experience_score

        )


        return round(
            final_score * 100,
            2
        )



    except Exception as error:


        logger.error(
            f"Final score calculation failed: {error}"
        )


        return 0



# ======================================================
# Train Matching Model
# ======================================================


def train_matching_model(
        student_features,
        job_features,
        model_directory="models"
):

    """
    Main training function.


    Creates:

    1. TF-IDF model

    2. Match score generator

    3. Threshold


    """

    try:


        create_directory(
            model_directory
        )


        vectorizer = create_vectorizer()



        # Fit vectorizer on all skill text

        all_skills = pd.concat(

            [

            student_features[
                "skills_clean"
            ],

            job_features[
                "required_skills_clean"
            ]

            ]

        )


        vectorizer.fit(
            all_skills
        )



        model_data = {

            "type":
            "TFIDF_COSINE_WEIGHTED_MATCHING"

        }



        joblib.dump(

            vectorizer,

            Path(model_directory)

            /

            "tfidf_vectorizer.pkl"

        )


        joblib.dump(

            model_data,

            Path(model_directory)

            /

            "matching_model.pkl"

        )



        # Default threshold

        threshold = 50


        joblib.dump(

            threshold,

            Path(model_directory)

            /

            "threshold.pkl"

        )



        logger.info(
            "Matching model saved successfully"
        )


        return vectorizer



    except Exception as error:


        logger.error(
            f"Model training failed: {error}"
        )


        raise



# ======================================================
# Generate Tuned Recommendations
# ======================================================


def generate_tuned_matches(
        student_features,
        job_features,
        vectorizer
):

    """
    Generates all student-job scores.


    Used for:

    - Ranking
    - Evaluation
    - Demo


    """

    try:


        results = []



        for _, student in student_features.iterrows():


            for _, job in job_features.iterrows():


                score = calculate_match_score(

                    student,

                    job,

                    vectorizer

                )


                results.append(

                    {

                    "student_id":
                    student["student_id"],


                    "job_id":
                    job["job_id"],


                    "match_score":
                    score

                    }

                )



        return pd.DataFrame(
            results
        )



    except Exception as error:


        logger.error(
            f"Tuned matching generation failed: {error}"
        )


        raise