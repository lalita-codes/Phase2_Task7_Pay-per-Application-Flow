"""
=========================================================
Task 7 - Application Demo API
=========================================================

Purpose
-------
Provides API endpoints for live demonstration.

=========================================================
"""


# =====================================================
# Imports
# =====================================================

import pandas as pd


matches = pd.read_csv(
    "outputs/baseline_scores.csv"
)

from fastapi import FastAPI

from pydantic import BaseModel


import pandas as pd


from src.validation import (
    validate_recommendation
)

from src.ranking import rank_student_jobs

from src.explainability import (
    generate_explanation
)


from src.payment_flow import (
    process_application_payment
)


from src.logger import create_logger



# =====================================================
# Logger
# =====================================================

logger = create_logger(

    "app",

    "logs/app.log"

)



# =====================================================
# Create API
# =====================================================

app = FastAPI(

    title="Task 7 Pay Per Application API",

    version="1.0"

)



# =====================================================
# Load Data
# =====================================================

student_features = pd.read_csv(

    "data/processed/student_features.csv"

)


job_features = pd.read_csv(

    "data/processed/job_features.csv"

)


applications_df = pd.read_csv(

    "data/raw/applications.csv"

)



THRESHOLD = 75



# =====================================================
# Request Model
# =====================================================

class ApplicationRequest(BaseModel):

    student_id: str

    job_id: str

    payment_status: str



# =====================================================
# Home Endpoint
# =====================================================

@app.get("/")

def home():

    return {

        "message":

        "Task 7 Pay Per Application System Running"

    }


# =====================================================
# Apply Endpoint
# =====================================================

@app.post("/apply")

def apply_job(
        request: ApplicationRequest
):

    try:

        logger.info(

            "Application request received"

        )

        # -----------------------------------------
        # Edge Case Validation
        # -----------------------------------------

        student_exists = (
            request.student_id 
            in student_features["student_id"].values
        )

        job_exists = (
            request.job_id 
            in job_features["job_id"].values
        )


        # Both missing

        if not student_exists and not job_exists:

            return {

                "status": "REJECTED",

                "reason":
                    f"Student ID {request.student_id} and Job ID {request.job_id} not found"
                    "Please provide valid student_id and Job_id"

            }


        # Only student missing

        if not student_exists:

            return {

                "status": "REJECTED",

                "reason":
                    f"Student ID {request.student_id} not found"

            }


        # Only job missing

        if not job_exists:

            return {

                "status": "REJECTED",

                "reason":
                f"Job ID {request.job_id} not found"

        }

        # -----------------------------------------
        # Find requested student-job combination
        # -----------------------------------------

        recommendation = matches[

            (matches["student_id"] == request.student_id)

            &

            (matches["job_id"] == request.job_id)

        ]

        if recommendation.empty:

            return {

                "status": "REJECTED",

                "reason": "Requested student-job combination not found."

            }

        recommendation = recommendation.iloc[0]



        # -----------------------------------------
        # Validate recommendation
        # -----------------------------------------

        validation = validate_recommendation(

            recommendation,

            student_features,

            job_features,

            applications_df,

            THRESHOLD

        )


        if not validation["valid"]:

            return {


                "status":

                "REJECTED",


                "reason":

                validation["reason"]

            }



        # -----------------------------------------
        # Generate explanation
        # -----------------------------------------

        explanation = generate_explanation(

            recommendation,

            student_features,

            job_features

        )



        # -----------------------------------------
        # Payment
        # -----------------------------------------

        payment_records = []


        payment_result = process_application_payment(

            student_id=request.student_id,

            job_id=request.job_id,

            payment_status=request.payment_status,

            payment_records=payment_records

        )


        return {


            "student_id":

            request.student_id,


            "job_id":

            request.job_id,


            "validation":

            validation,


            "explanation":

            explanation,


            "payment":

            payment_result

        }



    except Exception as error:


        logger.error(

            f"Application failed: {error}"

        )


        return {


            "status":

            "ERROR",


            "message":

            str(error)

        }