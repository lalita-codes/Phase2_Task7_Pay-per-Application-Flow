# Phase 2 – Task 7: Pay-Per-Application Recommendation System

## Overview

The **Pay-Per-Application Recommendation System** is a machine learning–based job recommendation platform that allows students to discover suitable job opportunities and simulate a paid application workflow.

The system recommends jobs based on the similarity between student skills and job requirements. Before an application is submitted, multiple validation steps are performed to ensure recommendation quality and data integrity. Only valid recommendations with successful payment status are allowed to proceed to application submission.

The project demonstrates an end-to-end recommendation pipeline including feature engineering, recommendation generation, validation, explainability, payment processing, evaluation, API integration, automated testing, and documentation.

---

# Project Objectives

The objectives of Task 7 are:

* Build an explainable job recommendation system.
* Generate recommendations using student and job profile similarity.
* Validate recommendation quality before payment.
* Simulate a pay-per-application workflow.
* Prevent invalid applications through data validation.
* Demonstrate the complete workflow using real sample data.
* Evaluate recommendation quality using recommendation-specific metrics.
* Provide comprehensive documentation and testing evidence.

---

# Key Features

* Skill-based job recommendation
* TF-IDF feature engineering
* Cosine similarity matching
* Recommendation ranking
* Configurable match score threshold
* Recommendation explainability
* Payment simulation
* Application submission workflow
* FastAPI REST API
* Automated testing using Pytest
* Evaluation metrics generation
* Execution logging
* Edge-case handling
* Error handling
* Modular project architecture

---

# Project Structure

```text
Phase2_Task7_Pay-per-Application_Flow/
│
├── config.yaml
│
├── data/
│   ├── raw/
│   │   ├── students.csv
│   │   ├── jobs.csv
│   │   └── applications.csv
│   │
│   └── processed/
│       ├── student_features.csv
│       ├── job_features.csv
│       └── matching_dataset.csv
│
├── docs/
│   ├── architecture.md
│   ├── demo_steps.md
│   ├── edge_cases.md
│   ├── error_handling.md
│   ├── evaluation.md
│   ├── methodology.md
│   └── tradeoffs.md
│
├── logs/
│   ├── execution.log
│   ├── demo_run_log.txt
│   ├── execution_log.txt
│   ├── experiment_log.txt
│   ├── payment.log
│   ├── training_log.txt
│   ├── validation.log
│   └── app.log
│
├── models/
│   ├── matching_model.pkl
│   ├── scaler.pkl
│   ├── threshold.pkl
│   └── tfidf_vectorizer.pkl
│
├── outputs/
│   ├── recommendations.csv
│   ├── classification_report.txt
│   ├── confusion_matrix.png
│   ├── demo_output.json
│   ├── match_score_distribution.png
│   ├── metrics.json
│   ├── precision_recall_curve.png
│   ├── tuned_result.csv
│   ├── validation_report.csv
│   ├── validation_summary.json
│   ├── baseline_scores.csv
│   ├── payment_log.csv
│   ├── payment_summary.json
│   ├── evaluation_report.txt
│   └── explanation_report.txt
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── feature_engineering.py
│   ├── matching_model.py
│   ├── baseline_matching.py
│   ├── validation.py
│   ├── explainability.py
│   ├── payment_flow.py
│   ├── evaluation.py
│   ├── ranking.py
│   ├── logger.py
│   └── utils.py
│
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_edge_cases.py
│   ├── test_matching.py
│   └── test_payment.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── report.md
└── .gitignore
```

---

# Technologies Used

| Category               | Technology            |
| ---------------------- | --------------------- |
| Programming Language   | Python 3.x            |
| Machine Learning       | Scikit-learn          |
| Data Processing        | Pandas, NumPy         |
| Feature Engineering    | TF-IDF Vectorizer     |
| Similarity Measurement | Cosine Similarity     |
| API Framework          | FastAPI               |
| API Server             | Uvicorn               |
| Testing                | Pytest                |
| Model Storage          | Joblib                |
| Configuration          | YAML                  |
| Logging                | Python Logging Module |

---

# Recommendation Method

The recommendation engine follows a simple and explainable baseline approach.

1. Student skills are cleaned and preprocessed.
2. Job skill requirements are preprocessed.
3. TF-IDF converts text into numerical vectors.
4. Cosine similarity calculates compatibility between students and jobs.
5. Jobs are ranked according to similarity score.
6. Recommendations below the configured threshold are rejected.
7. Only valid recommendations continue to the payment stage.

This approach provides an explainable and computationally efficient recommendation baseline suitable for marketplace applications.

---

# System Workflow

```text
Student Dataset
        │
        ▼
Feature Engineering
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Cosine Similarity Matching
        │
        ▼
Recommendation Ranking
        │
        ▼
Recommendation Validation
        │
        ▼
Explanation Generation
        │
        ▼
Payment Processing
        │
        ▼
Application Submission
```

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>
```

Move into the project directory.

```bash
cd Phase2_Task7_Pay-per-Application_Flow
```

---

# Create a Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate the virtual environment.

```bash
.venv\Scripts\activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run the Complete Pipeline

Execute:

```bash
python main.py
```

The pipeline performs the following steps:

* Loads datasets
* Performs feature engineering
* Generates recommendations
* Validates recommendation quality
* Generates recommendation explanations
* Simulates payment processing
* Submits valid applications
* Calculates evaluation metrics
* Saves outputs and logs

---

# Run the REST API

Start the FastAPI server.

```bash
uvicorn app:app --reload
```

After the server starts, open:

```text
http://127.0.0.1:8000/docs
```

The Swagger UI can be used to test the complete pay-per-application workflow interactively.

---

# Run Automated Tests

Execute:

```bash
pytest -v
```

The automated tests verify:

* Dataset loading
* Feature engineering
* Recommendation generation
* Recommendation validation
* Payment workflow
* API functionality
* Edge-case handling
* Error handling

---

# 8. API Usage

The project provides a FastAPI-based REST API for validating recommendations and simulating the pay-per-application workflow.

Start the API server:

```bash
uvicorn app:app --reload
```

Open the Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 9. Example API Requests

## 9.1 Successful Application

### Request

```json
{
    "student_id": "S0156",
    "job_id": "J0067",
    "payment_status": "SUCCESS"
}
```

### Expected Response

```json
{
    "payment": {
        "status": "SUCCESS",
        "application_status": "SUBMITTED"
    }
}
```

---

## 9.2 Invalid Student ID

### Request

```json
{
    "student_id": "S9999",
    "job_id": "J0067",
    "payment_status": "SUCCESS"
}
```

### Expected Response

```json
{
    "status": "REJECTED",
    "reason": "Student ID S9999 not found"
}
```

---

## 9.3 Invalid Job ID

### Request

```json
{
    "student_id": "S0156",
    "job_id": "J9999",
    "payment_status": "SUCCESS"
}
```

### Expected Response

```json
{
    "status": "REJECTED",
    "reason": "Job ID J9999 not found"
}
```

---

## 9.4 Failed Payment

### Request

```json
{
    "student_id": "S0156",
    "job_id": "J0067",
    "payment_status": "FAILED"
}
```

### Expected Response

```json
{
    "payment": {
        "status": "FAILED",
        "application_status": "NOT_SUBMITTED"
    }
}
```

---

# 10. Evaluation

The recommendation system is evaluated using recommendation-specific metrics.

## 10.1 Evaluation Metrics

* Precision@K
* Recall@K
* Match Score Distribution
* Coverage
* Accuracy
* Precision
* Recall
* F1 Score
* False Positive Rate (FPR)

These metrics are generated automatically after executing:

```bash
python main.py
```

The evaluation report is saved in the **outputs** directory.

---

# 11. Real Sample Data Verification

The complete pipeline was executed using the provided student, job, and application datasets.

The execution verifies:

* Dataset loading
* Feature engineering
* Recommendation generation
* Recommendation validation
* Recommendation explanation
* Payment processing
* Application submission
* Evaluation metric calculation

This demonstrates that the project works with real sample data rather than mocked inputs.

---

# 12. Generated Outputs

Running the project generates several output files.

## Outputs

```text
outputs/

```

## Logs

```text
logs/

```

These files provide reproducible evidence of project execution.

---

# 13. Error Handling

The system validates inputs before processing applications.

Implemented validations include:

* Missing student ID
* Missing job ID
* Invalid recommendation
* Match score below threshold
* Failed payment
* Invalid payment status
* Missing datasets
* Missing required columns

Meaningful error messages are returned to improve reliability and debugging.

---

# 14. Edge Case Handling

The project includes handling for common real-world scenarios.

Examples include:

* Invalid student IDs
* Invalid job IDs
* Both student and job IDs missing
* Low recommendation score
* Duplicate applications
* Empty datasets
* Missing skill information
* Failed payment
* Pending payment

These cases are verified through automated testing and API validation.

---

# 15. Documentation

Detailed project documentation is available in the **docs** directory.

Included documents:

* architecture.md
* methodology.md
* evaluation.md
* demo_steps.md
* edge_cases.md
* error_handling.md
* tradeoffs.md

Each document explains a specific aspect of the system, including architecture, evaluation methodology, error handling, testing, and design decisions.

# 16. Testing

The project includes automated testing to verify the correctness of individual modules and the complete application workflow.

## 16.1 Test Coverage

The test suite verifies:

* Dataset loading
* Data preprocessing
* Feature engineering
* Recommendation generation
* Recommendation validation
* Explainability module
* Payment processing
* API endpoints
* Error handling
* Edge-case handling

Run the tests using:

```bash
pytest -v
```

Successful execution confirms that the system components work correctly and integrate as expected.

---

# 17. Design Decisions

The system was designed with a focus on simplicity, explainability, and maintainability.

## 17.1 Why TF-IDF and Cosine Similarity?

The recommendation engine uses TF-IDF vectorization and cosine similarity because:

* They provide an explainable recommendation score.
* They work well for skill-based text matching.
* They require minimal computational resources.
* They do not require a large labeled training dataset.
* They are suitable for establishing a quality baseline.

## 17.2 Why Threshold-Based Validation?

A configurable match score threshold is applied before payment processing.

Benefits include:

* Preventing low-quality recommendations from reaching the application stage.
* Improving recommendation reliability.
* Maintaining consistent recommendation quality.

## 17.3 Why Payment Simulation?

Task 7 focuses on demonstrating the complete application workflow rather than integrating a real payment gateway.

Using simulated payment statuses (`SUCCESS`, `FAILED`, and `PENDING`) allows:

* Safe testing
* Repeatable demonstrations
* End-to-end workflow validation without external payment services

---

# 19. Conclusion

The Task 7 Pay-Per-Application Recommendation System demonstrates a complete end-to-end workflow using real student, job, and application datasets.

The project successfully integrates feature engineering, recommendation generation, validation, explainability, payment simulation, application submission, API services, evaluation, automated testing, and comprehensive documentation into a single modular system.

The use of recommendation-specific evaluation metrics, robust error handling, edge-case validation, generated logs, and output artifacts provides evidence that the system operates correctly with real sample data.

The modular architecture and documented methodology establish a reliable quality baseline while allowing future enhancements with more advanced recommendation techniques and production-ready payment integration.


