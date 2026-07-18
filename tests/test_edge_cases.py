"""
=========================================================
Task 7 - Edge Case Tests
=========================================================

Purpose
-------
Tests system behavior for invalid
and unexpected scenarios.

Test Cases
----------

1. Missing student handling
2. Missing job handling
3. Duplicate application check
4. Low match score rejection
5. Missing columns validation
6. Empty skill handling
7. Invalid payment status handling

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

import pandas as pd

import pytest


from src.validation import (

    validate_student,

    validate_job,

    already_applied,

    validate_threshold,

    validate_columns

)


from src.explainability import (

    extract_skill_set

)


from src.payment_flow import (

    create_payment,

    complete_payment

)



# =====================================================
# Missing Student Test
# =====================================================

def test_missing_student():

    """
    Student ID not present
    should return False.
    """


    students = pd.DataFrame({

        "student_id":

        [

            "S001"

        ]

    })


    result = validate_student(

        "S999",

        students

    )


    assert result is False



# =====================================================
# Missing Job Test
# =====================================================

def test_missing_job():

    """
    Job ID not present
    should return False.
    """


    jobs = pd.DataFrame({

        "job_id":

        [

            "J001"

        ]

    })


    result = validate_job(

        "J999",

        jobs

    )


    assert result is False



# =====================================================
# Duplicate Application Test
# =====================================================

def test_duplicate_application():

    """
    Existing application should
    be detected.
    """


    applications = pd.DataFrame({

        "student_id":

        [

            "S001"

        ],


        "job_id":

        [

            "J001"

        ]

    })


    result = already_applied(

        "S001",

        "J001",

        applications

    )


    assert result is True



# =====================================================
# Low Match Score Test
# =====================================================

def test_low_match_score():

    """
    Recommendation below threshold
    should fail.
    """


    result = validate_threshold(

        40,

        75

    )


    assert result is False



# =====================================================
# Missing Columns Test
# =====================================================

def test_missing_required_columns():

    """
    Missing dataframe columns
    should raise error.
    """


    dataframe = pd.DataFrame({

        "student":

        [

            "S001"

        ]

    })


    with pytest.raises(ValueError):

        validate_columns(

            dataframe,

            [

                "student_id",

                "skills"

            ]

        )



# =====================================================
# Empty Skills Test
# =====================================================

def test_empty_skill_handling():

    """
    Empty skills should return
    empty set.
    """


    result = extract_skill_set(

        ""

    )


    assert result == set()



# =====================================================
# Invalid Payment Status Test
# =====================================================

def test_invalid_payment_status():

    """
    Invalid status should
    raise ValueError.
    """


    payment = create_payment(

        "S001",

        "J001"

    )


    with pytest.raises(ValueError):

        complete_payment(

            payment,

            "UNKNOWN"

        )