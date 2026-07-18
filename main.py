"""
=========================================================
Task 7 - Pay Per Application Main Pipeline
=========================================================

Purpose
-------
Runs complete end-to-end workflow.

=========================================================
"""


# =====================================================
# Import Libraries
# =====================================================

import pandas as pd


from src.logger import create_logger

from src.matching_model import (
    train_matching_model,
    generate_tuned_matches
)

from src.ranking import (
    rank_all_students,
    save_recommendations,
    save_tuned_results
)

from src.validation import (
    run_validation
)


from src.explainability import (
    explain_recommendation
)

from src.evaluation import evaluate_system

from src.payment_flow import (
    process_application_payment,
    save_payment_log,
    save_payment_summary
)



# =====================================================
# Logger
# =====================================================

logger = create_logger(

    "main",

    "logs/execution.log"

)



# =====================================================
# Configuration
# =====================================================

THRESHOLD = 75



# =====================================================
# Main Pipeline
# =====================================================

def main():

    try:

        logger.info(
            "=" * 60
        )

        logger.info(
            "TASK 7 PIPELINE STARTED"
        )

        logger.info(
            "=" * 60
        )


        # ---------------------------------------------
        # Load Processed Data
        # ---------------------------------------------

        logger.info(
            "Loading processed data..."
        )


        student_features = pd.read_csv(

            "data/processed/student_features.csv"

        )


        job_features = pd.read_csv(

            "data/processed/job_features.csv"

        )


        applications_df = pd.read_csv(

            "data/raw/applications.csv"

        )


        # ---------------------------------------------
        # Train Matching Model  
        # ---------------------------------------------

        logger.info(
            "Training matching model..."
        )

        vectorizer = train_matching_model(
            student_features,
            job_features
        )

        # ---------------------------------------------
        # Generate Match Scores
        # ---------------------------------------------

        logger.info(
            "Generating match scores..."
        )

        matches = generate_tuned_matches(
            student_features,
            job_features,
            vectorizer
        )

        # Save tuned matching results

        save_tuned_results(
            matches
        )


        # ---------------------------------------------
        # Rank Recommendations
        # ---------------------------------------------

        logger.info(
            "Ranking recommendations..."
        )

        recommendations_df = rank_all_students(
            matches,
            top_k=5
        )

        # ---------------------------------------------
        # Save Recommendations
        # ---------------------------------------------

        save_recommendations(
            recommendations_df
        )

        # ---------------------------------------------
        # Evaluation Step
        # ---------------------------------------------

        logger.info(
            "Running evaluation..."
        )

        metrics = evaluate_system(
            recommendations_df,
            applications_df,
            job_features
        )

        # ---------------------------------------------
        # Validation Step
        # ---------------------------------------------

        logger.info(
            "Running recommendation validation..."
        )


        validation_result = run_validation(

            recommendations_df,

            student_features,

            job_features,

            applications_df,

            THRESHOLD

        )


        print(
            validation_result.head()
        )



        # ---------------------------------------------
        # Select Valid Recommendation
        # ---------------------------------------------

        valid_recommendations = validation_result[

            validation_result["valid"]

            ==

            True

        ]


        if valid_recommendations.empty:

            raise ValueError(

                "No valid recommendation available."

            )



        recommendation = (

            valid_recommendations.iloc[0]

        )



        # ---------------------------------------------
        # Explain Recommendation
        # ---------------------------------------------

        logger.info(

            "Generating explanation..."

        )


        explanation = explain_recommendation(

            recommendation,

            student_features,

            job_features

        )


        print(
            explanation
        )



        # ---------------------------------------------
        # Payment Simulation
        # ---------------------------------------------

        logger.info(

            "Starting payment simulation..."

        )


        payment_records = []



        payment_result = process_application_payment(

            student_id=

            recommendation["student_id"],


            job_id=

            recommendation["job_id"],


            payment_status=

            "SUCCESS",


            payment_records=

            payment_records

        )

        print("\n================ PAYMENT FLOW RESULT ================\n")
        print(payment_result)
        print("\n======================================================\n")



        # ---------------------------------------------
        # Save Payment Evidence
        # ---------------------------------------------

        save_payment_log(

            payment_records

        )


        save_payment_summary(

            payment_records

        )

        print(payment_result)

        print("\n================ EVALUATION METRICS ================")
        print(f"Accuracy : {metrics['accuracy']:.4f}")
        print(f"Precision: {metrics['precision']:.4f}")
        print(f"Recall   : {metrics['recall']:.4f}")
        print(f"F1 Score : {metrics['f1_score']:.4f}")
        print(f"FPR      : {float(metrics['false_positive_rate']):.4f}")


        print("\n========== RECOMMENDATION METRICS ==========")
        print(f"Precision@5       : {metrics['precision_at_5']:.4f}")
        print(f"Recall@5          : {metrics['recall_at_5']:.4f}")
        print(f"Coverage          : {metrics['coverage']:.4f}")
        
        logger.info(

            "TASK 7 PIPELINE COMPLETED SUCCESSFULLY"

        )



    except Exception as error:


        logger.error(

            f"Pipeline failed: {error}"

        )

        raise




# =====================================================
# Run
# =====================================================

if __name__ == "__main__":

    main()