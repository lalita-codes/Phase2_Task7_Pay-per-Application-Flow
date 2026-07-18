"""
Utility Module

Purpose:
--------
Contains reusable helper functions used
across the Task 7 pipeline.

Functions:
----------
1. Load configuration
2. Create required directories
3. Save dataframe safely
4. Save JSON output safely


Used by:
--------
- data_loader.py
- feature_engineering.py
- evaluation.py
- main.py


Edge Cases Handled:
-------------------
1. Missing configuration file
2. Invalid YAML format
3. Folder creation failure
4. Empty dataframe saving
5. Permission errors
"""


from pathlib import Path
import yaml
import json
import pandas as pd



# ------------------------------------------------------
# Load YAML Configuration
# ------------------------------------------------------

def load_config(
        config_path="config.yaml"
):

    """
    Loads project configuration.

    Parameters:
    -----------
    config_path:
        YAML configuration file path


    Returns:
    --------
    Dictionary containing configuration
    """

    try:

        path = Path(config_path)


        if not path.exists():

            raise FileNotFoundError(
                "Configuration file not found"
            )


        with open(
            path,
            "r"
        ) as file:


            config = yaml.safe_load(
                file
            )


        return config



    except Exception as error:


        raise Exception(
            f"Config loading failed: {error}"
        )



# ------------------------------------------------------
# Create Directory
# ------------------------------------------------------

def create_directory(
        directory
):

    """
    Creates directory if it does not exist.


    Example:
    --------

    data/processed/

    models/

    outputs/


    """

    try:

        Path(directory).mkdir(
            parents=True,
            exist_ok=True
        )


    except Exception as error:


        raise Exception(
            f"Directory creation failed: {error}"
        )



# ------------------------------------------------------
# Save DataFrame
# ------------------------------------------------------

def save_dataframe(
        dataframe,
        output_path
):

    """
    Saves dataframe safely.

    Used for:

    data/processed/
    outputs/


    Edge cases:
    -----------
    Empty dataframe
    Invalid path
    Permission error

    """

    try:


        if dataframe.empty:

            raise ValueError(
                "Cannot save empty dataframe"
            )


        output_path = Path(
            output_path
        )


        # Create parent directory

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        dataframe.to_csv(
            output_path,
            index=False
        )



    except Exception as error:


        raise Exception(
            f"Dataframe saving failed: {error}"
        )



# ------------------------------------------------------
# Save JSON
# ------------------------------------------------------

def save_json(
        data,
        output_path
):

    """
    Saves dictionary as JSON.


    Used for:

    outputs/metrics.json

    outputs/demo_output.json


    """

    try:


        output_path = Path(
            output_path
        )


        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        with open(
            output_path,
            "w"
        ) as file:


            json.dump(
                data,
                file,
                indent=4
            )



    except Exception as error:


        raise Exception(
            f"JSON saving failed: {error}"
        )



# ------------------------------------------------------
# Validate Required Columns
# ------------------------------------------------------

def validate_columns(
        dataframe,
        required_columns
):

    """
    Checks whether required columns
    exist in dataframe.


    Example:

    students dataset must contain:

    student_id
    skills


    """

    missing_columns = set(
        required_columns
    ) - set(
        dataframe.columns
    )


    if missing_columns:


        raise ValueError(
            f"Missing columns: {missing_columns}"
        )


    return True