"""
=========================================================
Task 7 - Pay Per Application Payment Flow Module
=========================================================

Purpose
-------
Simulates payment workflow for job applications.

The AI recommendation system does not directly
connect with a real payment gateway.

Instead, this module validates the payment
lifecycle.

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

from pathlib import Path

import uuid

import pandas as pd

from datetime import datetime

import json


from src.logger import create_logger

from src.utils import create_directory



# =====================================================
# Logger
# =====================================================

logger = create_logger(

    "payment_flow",

    "logs/payment.log"

)

# =====================================================
# Payment Configuration
# =====================================================

APPLICATION_FEE = 100


PAYMENT_STATUSES = [

    "SUCCESS",

    "FAILED",

    "PENDING"

]

# =====================================================
# Create Payment Transaction
# =====================================================

def create_payment(
        student_id,
        job_id,
        amount=APPLICATION_FEE
):
    """
    Creates a payment transaction.

    Returns payment record.

    """

    try:

        logger.info(
            "Creating payment transaction..."
        )


        if amount != APPLICATION_FEE:

            raise ValueError(

                "Invalid application amount."

            )


        payment_id = (

            "PAY_"

            +

            str(uuid.uuid4())[:8]

        )


        payment = {


            "payment_id":

            payment_id,


            "student_id":

            student_id,


            "job_id":

            job_id,


            "amount":

            amount,


            "status":

            "PENDING",


            "application_status":

            "NOT_SUBMITTED",


            "timestamp":

            datetime.now().strftime(

                "%Y-%m-%d %H:%M:%S"

            )


        }


        return payment


    except Exception as error:


        logger.error(

            f"Payment creation failed: {error}"

        )

        raise

# =====================================================
# Validate Payment
# =====================================================

def validate_payment(
        payment
):
    """
    Checks whether payment is successful.

    Only SUCCESS payments can proceed
    to application submission.

    """

    try:

        status = payment.get(
            "status"
        )


        if status == "SUCCESS":

            return True


        return False


    except Exception as error:

        logger.error(

            f"Payment validation failed: {error}"

        )

        return False
    
# =====================================================
# Complete Payment
# =====================================================

def complete_payment(
        payment,
        status
):
    """
    Updates payment result.

    Used for simulation.

    Example:

    SUCCESS

    FAILED

    PENDING

    """

    try:


        if status not in PAYMENT_STATUSES:

            raise ValueError(

                "Invalid payment status."

            )


        payment["status"] = status



        if status == "SUCCESS":

            payment["application_status"] = (

                "READY_FOR_SUBMISSION"

            )


        else:

            payment["application_status"] = (

                "NOT_SUBMITTED"

            )


        return payment


    except Exception as error:


        logger.error(

            f"Payment completion failed: {error}"

        )

        raise

# =====================================================
# Submit Application
# =====================================================

def submit_application(
        payment
):
    """
    Allows application only after
    successful payment.

    """

    try:


        if not validate_payment(payment):

            payment["application_status"] = (

                "NOT_SUBMITTED"

            )

            payment["reason"] = (

                "Payment unsuccessful."

            )


            return payment



        payment["application_status"] = (

            "SUBMITTED"

        )


        payment["reason"] = (

            "Payment successful."

        )


        return payment



    except Exception as error:


        logger.error(

            f"Application submission failed: {error}"

        )

        raise

# =====================================================
# Check Duplicate Payment
# =====================================================

def check_duplicate_payment(
        student_id,
        job_id,
        payment_history
):
    """
    Checks whether payment already exists
    for same student-job combination.

    Prevents duplicate charges.

    """

    try:

        if payment_history.empty:

            return False


        duplicate = payment_history[

            (payment_history["student_id"] == student_id)

            &

            (payment_history["job_id"] == job_id)

            &

            (payment_history["status"] == "SUCCESS")

        ]


        return not duplicate.empty


    except Exception as error:

        logger.error(

            f"Duplicate payment check failed: {error}"

        )

        return False
    
# =====================================================
# Save Payment Log
# =====================================================

def save_payment_log(
        payment_records,
        output_path="outputs/payment_log.csv"
):
    """
    Saves all payment transactions.

    This file acts as evidence during
    live verification.

    """

    try:

        logger.info(
            "Saving payment log..."
        )


        create_directory(

            Path(output_path).parent

        )


        payment_df = pd.DataFrame(
            payment_records
        )


        payment_df.to_csv(

            output_path,

            index=False

        )


        logger.info(

            "Payment log saved successfully."

        )


    except Exception as error:


        logger.error(

            f"Payment log saving failed: {error}"

        )

        raise
    
# =====================================================
# Save Payment Summary
# =====================================================

def save_payment_summary(
        payment_records,
        output_path="outputs/payment_summary.json"
):
    """
    Generates payment statistics.

    """

    try:

        logger.info(

            "Generating payment summary..."

        )


        payment_df = pd.DataFrame(
            payment_records
        )


        total = len(
            payment_df
        )


        successful = len(

            payment_df[

                payment_df["status"]

                ==

                "SUCCESS"

            ]

        )


        failed = len(

            payment_df[

                payment_df["status"]

                ==

                "FAILED"

            ]

        )


        amount_collected = (

            payment_df[

                payment_df["status"]

                ==

                "SUCCESS"

            ]

            ["amount"]

            .sum()

        )


        summary = {


            "total_payments":

            total,


            "successful_payments":

            successful,


            "failed_payments":

            failed,


            "total_amount_collected":

            int(amount_collected)


        }


        create_directory(

            Path(output_path).parent

        )


        with open(

            output_path,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                summary,

                file,

                indent=4

            )


        logger.info(

            "Payment summary saved."

        )


    except Exception as error:


        logger.error(

            f"Payment summary failed: {error}"

        )

        raise

# =====================================================
# Complete Payment Workflow
# =====================================================

def process_application_payment(
        student_id,
        job_id,
        payment_status,
        payment_records
):
    """
    Runs complete payment process.

    """

    try:

        logger.info(
            "Starting payment workflow..."
        )


        # -----------------------------------------
        # Create payment
        # -----------------------------------------

        payment = create_payment(

            student_id,

            job_id

        )


        # -----------------------------------------
        # Update payment status
        # -----------------------------------------

        payment = complete_payment(

            payment,

            payment_status

        )


        # -----------------------------------------
        # Submit application
        # -----------------------------------------

        payment = submit_application(

            payment

        )


        # -----------------------------------------
        # Store transaction
        # -----------------------------------------

        payment_records.append(

            payment

        )


        logger.info(

            "Payment workflow completed."

        )


        return payment



    except Exception as error:


        logger.error(

            f"Payment workflow failed: {error}"

        )

        raise