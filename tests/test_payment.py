"""
=========================================================
Task 7 - Payment Flow Tests
=========================================================

Purpose
-------
Tests simulated pay-per-application workflow.

Test Cases
----------

1. Payment creation
2. Successful payment handling
3. Failed payment handling
4. Pending payment handling
5. Application submission after success
6. Application blocked after failure

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

import pytest


from src.payment_flow import (

    create_payment,

    complete_payment,

    validate_payment,

    submit_application

)



# =====================================================
# Test Payment Creation
# =====================================================

def test_payment_creation():

    """
    Checks initial payment creation.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    assert payment["student_id"] == "S001"

    assert payment["job_id"] == "J001"

    assert payment["amount"] == 100

    assert payment["status"] == "PENDING"



# =====================================================
# Test Successful Payment
# =====================================================

def test_successful_payment():

    """
    Checks successful payment flow.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    payment = complete_payment(

        payment,

        "SUCCESS"

    )


    assert payment["status"] == "SUCCESS"


    assert validate_payment(

        payment

    ) is True



# =====================================================
# Test Failed Payment
# =====================================================

def test_failed_payment():

    """
    Checks failed payment flow.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    payment = complete_payment(

        payment,

        "FAILED"

    )


    assert payment["status"] == "FAILED"


    assert validate_payment(

        payment

    ) is False



# =====================================================
# Test Pending Payment
# =====================================================

def test_pending_payment():

    """
    Pending payment should not
    allow application submission.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    assert validate_payment(

        payment

    ) is False



# =====================================================
# Test Application Submission
# =====================================================

def test_application_submitted_after_success():

    """
    Successful payment should allow
    application submission.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    payment = complete_payment(

        payment,

        "SUCCESS"

    )


    result = submit_application(

        payment

    )


    assert result["application_status"] == (

        "SUBMITTED"

    )



# =====================================================
# Test Application Block
# =====================================================

def test_application_blocked_after_failure():

    """
    Failed payment should block
    application submission.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    payment = complete_payment(

        payment,

        "FAILED"

    )


    result = submit_application(

        payment

    )


    assert result["application_status"] == (

        "NOT_SUBMITTED"

    )



# =====================================================
# Test Invalid Payment Status
# =====================================================

def test_invalid_payment_status():

    """
    Invalid payment status should
    raise error.
    """

    payment = create_payment(

        "S001",

        "J001"

    )


    with pytest.raises(ValueError):

        complete_payment(

            payment,

            "INVALID_STATUS"

        )