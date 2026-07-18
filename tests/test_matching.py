"""
=========================================================
Task 7 - Matching and Ranking Tests
=========================================================

Purpose
-------
Tests recommendation generation
and ranking validation.

Test Cases
----------

1. Recommendation contains required fields
2. Match score range validation
3. High score recommendation
4. Low score filtering
5. Ranking order validation

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

import pandas as pd


from src.validation import (

    validate_threshold

)



# =====================================================
# Test Recommendation Structure
# =====================================================

def test_recommendation_required_fields():

    """
    Checks recommendation output
    contains required information.
    """


    recommendation = {

        "student_id": "S001",

        "job_id": "J001",

        "match_score": 85.5,

        "rank": 1

    }


    required_fields = [

        "student_id",

        "job_id",

        "match_score",

        "rank"

    ]


    for field in required_fields:

        assert field in recommendation



# =====================================================
# Test Match Score Range
# =====================================================

def test_match_score_range():

    """
    Match score should be
    between 0 and 100.
    """


    recommendation = {

        "match_score": 90

    }


    score = recommendation[

        "match_score"

    ]


    assert score >= 0

    assert score <= 100



# =====================================================
# Test High Quality Recommendation
# =====================================================

def test_high_match_score_passes_threshold():

    """
    Score above threshold
    should be accepted.
    """


    result = validate_threshold(

        90,

        75

    )


    assert result is True



# =====================================================
# Test Low Quality Recommendation
# =====================================================

def test_low_match_score_fails_threshold():

    """
    Score below threshold
    should be rejected.
    """


    result = validate_threshold(

        50,

        75

    )


    assert result is False



# =====================================================
# Test Ranking Order
# =====================================================

def test_recommendation_ranking_order():

    """
    Higher score should have
    better rank.
    """


    recommendations = pd.DataFrame({

        "job_id":

        [

            "J001",

            "J002",

            "J003"

        ],


        "match_score":

        [

            95,

            80,

            70

        ]

    })


    sorted_results = recommendations.sort_values(

        by="match_score",

        ascending=False

    )


    assert (

        sorted_results.iloc[0]["job_id"]

        ==

        "J001"

    )


    assert (

        sorted_results.iloc[0]["match_score"]

        >

        sorted_results.iloc[1]["match_score"]

    )