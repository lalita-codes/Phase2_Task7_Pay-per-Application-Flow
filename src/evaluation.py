"""
=========================================================
Task 7 - Evaluation Module
=========================================================

Purpose
-------
Evaluates the quality of the recommendation system using
real historical application data.

This module compares:

1. Baseline Matching
2. Tuned Matching

against actual application history.

The generated reports act as proof that the recommendation
system works correctly on real data.

=========================================================
"""

# =====================================================
# Import Libraries
# =====================================================

from pathlib import Path
import json

import pandas as pd

import matplotlib.pyplot as plt

from sklearn.metrics import (

    accuracy_score,

    precision_score,

    recall_score,

    f1_score,

    confusion_matrix,

    classification_report,

    ConfusionMatrixDisplay,

    precision_recall_curve,
    
    PrecisionRecallDisplay,
    
    average_precision_score,

)


from src.logger import create_logger

from src.utils import (

    save_json,

    save_dataframe,

    create_directory

)



# =====================================================
# Logger
# =====================================================

# All evaluation information is stored in
# experiment_log.txt.

logger = create_logger(

    "evaluation",

    "logs/experiment_log.txt"

)

# =====================================================
# Create Ground Truth
# =====================================================

def create_ground_truth(
        applications_df
):
    """
    Creates actual labels from historical applications.

    Purpose
    -------
    Recommendation quality can only be measured if
    predictions are compared with actual applications.

    Historical applications become the
    "ground truth".

    Example
    -------

    student_id    job_id    applied

    S001          J001      1

    S002          J003      0


    Output
    ------

    student_id

    job_id

    actual_label

    """

    try:

        logger.info(
            "Creating ground truth..."
        )


        # -------------------------------
        # Empty dataframe check
        # -------------------------------

        if applications_df.empty:

            raise ValueError(
                "Applications dataframe is empty."
            )


        # -------------------------------
        # Required columns validation
        # -------------------------------

        required_columns = [

            "student_id",

            "job_id",

            "status"

        ]


        missing_columns = (

            set(required_columns)

            -

            set(applications_df.columns)

        )


        if missing_columns:

            raise ValueError(

                f"Missing columns: {missing_columns}"

            )


        # -------------------------------
        # Remove duplicate applications
        # -------------------------------

        ground_truth = (

            applications_df

            .drop_duplicates(

                subset=[

                    "student_id",

                    "job_id"

                ]

            )

            .copy()

        )


        # -------------------------------
        # Create actual label
        # -------------------------------

        ground_truth["actual_label"] = (
            ground_truth["status"]
            .isin(["Applied", "Shortlisted"])
            .astype(int)
        )


        logger.info(

            f"Ground truth created with "

            f"{len(ground_truth)} records."

        )


        return ground_truth


    except Exception as error:

        logger.error(

            f"Ground truth creation failed: {error}"

        )

        raise

# =====================================================
# Compare Recommendation Results
# =====================================================

def compare_recommendations(
        recommendations_df,
        applications_df
):
    """
    Compares recommendation output with
    historical application records.

    Purpose
    -------

    Recommendation System

            VS

    Actual Applications


    The merged dataframe becomes the
    evaluation dataset.


    Example
    -------

    Recommendation

    Student S001

    Job J001

    Match Score = 88


    Actual

    Applied = 1


    Prediction = Correct

    """

    try:

        logger.info(

            "Comparing recommendations "

            "with applications..."

        )


        # -------------------------------
        # Check empty recommendation file
        # -------------------------------

        if recommendations_df.empty:

            raise ValueError(

                "Recommendation dataframe is empty."

            )


        # -------------------------------
        # Create labels
        # -------------------------------

        ground_truth = create_ground_truth(

            applications_df

        )


        # -------------------------------
        # Merge recommendation output
        # with actual applications
        # -------------------------------

        comparison_df = recommendations_df.merge(

            ground_truth[

                [

                    "student_id",

                    "job_id",

                    "actual_label"

                ]

            ],

            on=[

                "student_id",

                "job_id"

            ],

            how="left"

        )


        # -------------------------------
        # Jobs never applied become
        # negative class.
        # -------------------------------

        comparison_df[

            "actual_label"

        ] = comparison_df[

            "actual_label"

        ].fillna(0)


        # -------------------------------
        # Create prediction labels
        #
        # Threshold:
        #
        # >=50
        #
        # Recommended
        #
        # <50
        #
        # Not Recommended
        # -------------------------------

        comparison_df[

            "predicted_label"

        ] = (

            comparison_df[

                "match_score"

            ] >= 50

        ).astype(int)


        logger.info(

            f"Comparison dataset created "

            f"({len(comparison_df)} rows)."

        )


        return comparison_df


    except Exception as error:

        logger.error(

            f"Comparison failed: {error}"

        )

        raise

# =====================================================
# Calculate Classification Metrics
# =====================================================

def calculate_metrics(
        comparison_df
):
    """
    Calculates standard evaluation metrics.

    These metrics compare predicted labels with
    actual historical application labels.

    Metrics Calculated
    ------------------

    Accuracy

    Precision

    Recall

    F1 Score

    False Positive Rate

    Returns
    -------

    Dictionary containing all metrics.

    """

    try:

        logger.info(
            "Calculating evaluation metrics..."
        )

        # -----------------------------------
        # Validate dataframe
        # -----------------------------------

        if comparison_df.empty:

            raise ValueError(
                "Comparison dataframe is empty."
            )

        # -----------------------------------
        # Extract labels
        # -----------------------------------

        y_true = comparison_df[
            "actual_label"
        ]

        y_pred = comparison_df[
            "predicted_label"
        ]

        # -----------------------------------
        # Standard Metrics
        # -----------------------------------

        accuracy = accuracy_score(
            y_true,
            y_pred
        )

        precision = precision_score(
            y_true,
            y_pred,
            zero_division=0
        )

        recall = recall_score(
            y_true,
            y_pred,
            zero_division=0
        )

        f1 = f1_score(
            y_true,
            y_pred,
            zero_division=0
        )

        # -----------------------------------
        # Confusion Matrix
        # -----------------------------------

        cm = confusion_matrix(
            y_true,
            y_pred
        )

        # Handle edge case where only one class
        # exists in the evaluation data.

        if cm.shape == (2, 2):

            tn, fp, fn, tp = cm.ravel()

            false_positive_rate = (

                fp /

                (fp + tn)

            ) if (fp + tn) > 0 else 0

        else:

            false_positive_rate = 0

        metrics = {

            "accuracy":
            round(accuracy, 4),

            "precision":
            round(precision, 4),

            "recall":
            round(recall, 4),

            "f1_score":
            round(f1, 4),

            "false_positive_rate":
            round(false_positive_rate, 4)

        }

        logger.info(
            "Evaluation metrics calculated successfully."
        )

        return metrics

    except Exception as error:

        logger.error(
            f"Metric calculation failed: {error}"
        )

        raise

# =====================================================
# Precision@K
# =====================================================

def precision_at_k(
        recommendations_df,
        applications_df,
        k=5
):
    """
    Calculates Precision@K.

    Precision@K answers:

    Out of the Top-K recommended jobs,

    how many were actually applied?

    This is more meaningful than accuracy
    for recommendation systems.

    """

    try:

        logger.info(
            f"Calculating Precision@{k}..."
        )

        precisions = []

        for student in recommendations_df["student_id"].unique():

            recommended = (

                recommendations_df[
                    recommendations_df["student_id"] == student
                ]

                .sort_values(
                    "match_score",
                    ascending=False
                )

                .head(k)

            )

            actual = applications_df[
                (applications_df["student_id"] == student)
                &
                (applications_df["status"].isin(["Applied", "Shortlisted"]))
            ]

            if len(recommended) == 0:

                continue

            relevant = recommended.merge(

                actual,

                on=["student_id", "job_id"]

            )

            precisions.append(

                len(relevant) /

                len(recommended)

            )

        if len(precisions) == 0:

            return 0

        return round(

            sum(precisions) /

            len(precisions),

            4

        )

    except Exception as error:

        logger.error(
            f"Precision@K failed: {error}"
        )

        return 0
    
# =====================================================
# Recall@K
# =====================================================

def recall_at_k(
        recommendations_df,
        applications_df,
        k=5
):
    """
    Calculates Recall@K.

    Recall@K answers:

    Out of all jobs the student actually
    applied for,

    how many appeared in the Top-K
    recommendations?

    """

    try:

        logger.info(
            f"Calculating Recall@{k}..."
        )

        recalls = []

        for student in recommendations_df["student_id"].unique():

            recommended = (

                recommendations_df[
                    recommendations_df["student_id"] == student
                ]

                .sort_values(
                    "match_score",
                    ascending=False
                )

                .head(k)

            )

            actual = applications_df[
                (applications_df["student_id"] == student)
                &
                (applications_df["status"].isin(["Applied", "Shortlisted"]))
            ]

            if len(actual) == 0:

                continue

            relevant = recommended.merge(

                actual,

                on=["student_id", "job_id"]

            )

            recalls.append(

                len(relevant) /

                len(actual)

            )

        if len(recalls) == 0:

            return 0

        return round(

            sum(recalls) /

            len(recalls),

            4

        )

    except Exception as error:

        logger.error(
            f"Recall@K failed: {error}"
        )

        return 0
    
# =====================================================
# Recommendation Coverage
# =====================================================

def calculate_coverage(
        recommendations_df,
        jobs_df
):
    """
    Calculates recommendation coverage.

    Coverage tells us:

    What percentage of available jobs
    appeared in at least one recommendation?

    Higher coverage generally indicates
    that recommendations are not limited
    to only a few jobs.

    """

    try:

        logger.info(
            "Calculating recommendation coverage..."
        )

        total_jobs = jobs_df["job_id"].nunique()

        recommended_jobs = (

            recommendations_df["job_id"]

            .nunique()

        )

        if total_jobs == 0:

            return 0

        coverage = (

            recommended_jobs /

            total_jobs

        )

        return round(
            coverage,
            4
        )

    except Exception as error:

        logger.error(
            f"Coverage calculation failed: {error}"
        )

        return 0
    
# =====================================================
# Save Metrics JSON
# =====================================================

def save_metrics(
        metrics,
        output_path="outputs/metrics.json"
):
    """
    Saves evaluation metrics in JSON format.

    This file provides machine-readable
    evidence of model performance.

    Example:
    --------
    {
        "accuracy":0.91,
        "precision":0.84,
        "recall":0.79
    }

    """

    try:

        logger.info(
            "Saving metrics.json..."
        )

        create_directory(
            Path(output_path).parent
        )

        save_json(
            metrics,
            output_path
        )

        logger.info(
            "metrics.json saved successfully."
        )

    except Exception as error:

        logger.error(
            f"Saving metrics failed: {error}"
        )

        raise


# =====================================================
# Save Evaluation Report
# =====================================================

def save_evaluation_report(
        metrics,
        precision_k,
        recall_k,
        coverage,
        baseline_precision=None,
        tuned_precision=None,
        output_path="outputs/evaluation_report.txt"
):
    """
    Generates a human-readable evaluation report.

    This report is useful during
    live demonstration and project review.

    """

    try:

        logger.info(
            "Generating evaluation report..."
        )

        create_directory(
            Path(output_path).parent
        )

        with open(
            output_path,
            "w"
        ) as file:

            file.write(
                "=" * 60 + "\n"
            )

            file.write(
                "TASK 7 - MATCHING TUNE EVALUATION REPORT\n"
            )

            file.write(
                "=" * 60 + "\n\n"
            )

            if baseline_precision is not None:

                file.write(
                    f"Baseline Precision@5 : {baseline_precision:.4f}\n"
                )

            if tuned_precision is not None:

                file.write(
                    f"Tuned Precision@5    : {tuned_precision:.4f}\n\n"
                )

            file.write(
                f"Accuracy             : {metrics['accuracy']:.4f}\n"
            )

            file.write(
                f"Precision            : {metrics['precision']:.4f}\n"
            )

            file.write(
                f"Recall               : {metrics['recall']:.4f}\n"
            )

            file.write(
                f"F1 Score             : {metrics['f1_score']:.4f}\n"
            )

            file.write(
                f"False Positive Rate  : {metrics['false_positive_rate']:.4f}\n"
            )

            file.write(
                f"Precision@5          : {precision_k:.4f}\n"
            )

            file.write(
                f"Recall@5             : {recall_k:.4f}\n"
            )

            file.write(
                f"Coverage             : {coverage:.4f}\n"
            )

        logger.info(
            "Evaluation report generated."
        )

    except Exception as error:

        logger.error(
            f"Evaluation report failed: {error}"
        )

        raise


# =====================================================
# Save Classification Report
# =====================================================

def save_classification_results(
        comparison_df,
        output_path="outputs/classification_report.txt"
):
    """
    Saves sklearn classification report.

    """

    try:

        report = classification_report(

            comparison_df["actual_label"],

            comparison_df["predicted_label"],

            zero_division=0

        )

        with open(
            output_path,
            "w"
        ) as file:

            file.write(report)

        logger.info(
            "Classification report saved."
        )

    except Exception as error:

        logger.error(
            f"Classification report failed: {error}"
        )

        raise


# =====================================================
# Save Coverage Report
# =====================================================

def save_coverage_report(
        coverage,
        output_path="outputs/coverage_report.csv"
):
    """
    Saves recommendation coverage.

    """

    try:

        coverage_df = pd.DataFrame(

            {

                "metric": ["Coverage"],

                "value": [coverage]

            }

        )

        save_dataframe(
            coverage_df,
            output_path
        )

        logger.info(
            "Coverage report saved."
        )

    except Exception as error:

        logger.error(
            f"Coverage report failed: {error}"
        )

        raise


# =====================================================
# Plot Confusion Matrix
# =====================================================

def plot_confusion_matrix(
        comparison_df,
        output_path="outputs/confusion_matrix.png"
):
    """
    Saves confusion matrix image.

    """

    try:

        cm = confusion_matrix(

            comparison_df["actual_label"],

            comparison_df["predicted_label"]

        )

        display = ConfusionMatrixDisplay(
            confusion_matrix=cm
        )

        display.plot()

        plt.title(
            "Confusion Matrix"
        )

        plt.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        logger.info(
            "Confusion matrix saved."
        )

    except Exception as error:

        logger.error(
            f"Confusion matrix failed: {error}"
        )

        raise

# =====================================================
# Plot Precision-Recall Curve
# =====================================================

def plot_precision_recall_curve(
        comparison_df,
        output_path="outputs/precision_recall_curve.png"
):
    """
    Generates and saves the Precision-Recall Curve.

    Purpose
    -------
    The Precision-Recall Curve shows the trade-off
    between precision and recall for different
    decision thresholds.

    This metric is especially useful for
    recommendation systems and imbalanced datasets,
    where accuracy alone can be misleading.

    """

    try:

        logger.info(
            "Generating Precision-Recall Curve..."
        )

        # -----------------------------------------
        # Validate dataframe
        # -----------------------------------------

        if comparison_df.empty:

            raise ValueError(
                "Comparison dataframe is empty."
            )

        required_columns = [

            "actual_label",

            "match_score"

        ]

        missing_columns = (

            set(required_columns)

            -

            set(comparison_df.columns)

        )

        if missing_columns:

            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        # -----------------------------------------
        # True labels
        # -----------------------------------------

        y_true = comparison_df[
            "actual_label"
        ]

        # Use continuous match scores instead of
        # binary predictions to generate the curve.

        y_scores = comparison_df[
            "match_score"
        ] / 100.0

        # -----------------------------------------
        # Need at least two classes
        # -----------------------------------------

        if y_true.nunique() < 2:

            logger.warning(
                "Precision-Recall Curve skipped. "
                "Only one class present."
            )

            return

        # -----------------------------------------
        # Calculate PR values
        # -----------------------------------------

        precision, recall, _ = precision_recall_curve(

            y_true,

            y_scores

        )

        average_precision = average_precision_score(

            y_true,

            y_scores

        )

        # -----------------------------------------
        # Plot
        # -----------------------------------------

        display = PrecisionRecallDisplay(

            precision=precision,

            recall=recall,

            average_precision=average_precision

        )

        display.plot()

        plt.title(
            "Precision-Recall Curve"
        )

        plt.savefig(

            output_path,

            dpi=300,

            bbox_inches="tight"

        )

        plt.close()

        logger.info(
            "Precision-Recall Curve saved successfully."
        )

    except Exception as error:

        logger.error(
            f"Precision-Recall Curve failed: {error}"
        )

        raise

# =====================================================
# Plot Match Score Distribution
# =====================================================

def plot_score_distribution(
        recommendations_df,
        output_path="outputs/match_score_distribution.png"
):
    """
    Plots match score distribution.

    Useful for checking whether
    scores are properly distributed.

    """

    try:

        plt.figure(figsize=(8,5))

        plt.hist(

            recommendations_df["match_score"],

            bins=20

        )

        plt.xlabel("Match Score")

        plt.ylabel("Frequency")

        plt.title("Match Score Distribution")

        plt.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        logger.info(
            "Score distribution saved."
        )

    except Exception as error:

        logger.error(
            f"Score distribution failed: {error}"
        )

        raise

# =====================================================
# Complete Evaluation Pipeline
# =====================================================

def evaluate_system(
        recommendations_df,
        applications_df,
        jobs_df
):
    """
    Runs the complete evaluation pipeline.

    Automatically generates all
    reports, plots and metrics.

    Returns
    -------
    metrics dictionary

    """

    logger.info(
        "=" * 60
    )

    logger.info(
        "Evaluation Started"
    )

    comparison_df = compare_recommendations(

        recommendations_df,

        applications_df

    )

    metrics = calculate_metrics(
        comparison_df
    )

    precision_k = precision_at_k(

        recommendations_df,

        applications_df

    )

    recall_k = recall_at_k(

        recommendations_df,

        applications_df

    )

    coverage = calculate_coverage(

        recommendations_df,

        jobs_df

    )

    save_metrics(metrics)

    save_evaluation_report(

        metrics,

        precision_k,

        recall_k,

        coverage

    )

    save_classification_results(
        comparison_df
    )

    save_coverage_report(
        coverage
    )

    plot_confusion_matrix(
        comparison_df
    )

    plot_precision_recall_curve(
    comparison_df
    )

    plot_score_distribution(
        recommendations_df
    )

    logger.info(
        "Evaluation Completed Successfully"
    )

    logger.info(
        "=" * 60
    )

    # Add recommendation metrics
    metrics["precision_at_5"] = precision_k
    metrics["recall_at_5"] = recall_k
    metrics["coverage"] = coverage


    return metrics