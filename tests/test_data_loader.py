"""
=========================================================
Task 7 - Data Loader Tests
=========================================================

Purpose
-------
Tests the data loading functionality.

Test Cases
----------

1. Student dataset loading
2. Job dataset loading
3. Application dataset loading
4. Missing file handling
5. Empty dataset handling

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

import pandas as pd

import pytest


from src.data_loader import load_csv



# =====================================================
# Test Student Dataset Loading
# =====================================================

def test_load_student_dataset(tmp_path):

    """
    Checks whether student csv file
    loads successfully.
    """


    file = tmp_path / "students.csv"


    student_data = pd.DataFrame({

        "student_id":

        ["S001"],


        "skills":

        ["python sql"]

    })


    student_data.to_csv(

        file,

        index=False

    )


    result = load_csv(

        file

    )


    assert isinstance(

        result,

        pd.DataFrame

    )


    assert len(result) == 1


    assert "student_id" in result.columns



# =====================================================
# Test Job Dataset Loading
# =====================================================

def test_load_job_dataset(tmp_path):

    """
    Checks whether job csv file
    loads successfully.
    """


    file = tmp_path / "jobs.csv"


    job_data = pd.DataFrame({

        "job_id":

        ["J001"],


        "required_skills":

        ["python"]

    })


    job_data.to_csv(

        file,

        index=False

    )


    result = load_csv(

        file

    )


    assert isinstance(

        result,

        pd.DataFrame

    )


    assert len(result) == 1


    assert "job_id" in result.columns



# =====================================================
# Test Application Dataset Loading
# =====================================================

def test_load_application_dataset(tmp_path):

    """
    Checks whether application
    dataset loads correctly.
    """


    file = tmp_path / "applications.csv"


    application_data = pd.DataFrame({

        "student_id":

        ["S001"],


        "job_id":

        ["J001"],


        "status":

        ["APPLIED"]

    })


    application_data.to_csv(

        file,

        index=False

    )


    result = load_csv(

        file

    )


    assert isinstance(

        result,

        pd.DataFrame

    )


    assert len(result) == 1


    assert "job_id" in result.columns



# =====================================================
# Test Missing File Handling
# =====================================================

def test_missing_file():

    """
    Checks whether loader handles
    missing files correctly.
    """


    with pytest.raises(Exception):

        load_csv(

            "data/not_available.csv"

        )



# =====================================================
# Test Empty CSV Handling
# =====================================================

def test_empty_file(tmp_path):

    """
    Checks empty csv handling.
    """


    file = tmp_path / "empty.csv"


    file.write_text("")


    with pytest.raises(Exception):

        load_csv(

            file

        )