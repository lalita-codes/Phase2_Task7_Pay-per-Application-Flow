# Task 7 - Pay Per Application System Architecture

## 1. Overview

Task 7 extends the student-job recommendation system by adding a pay-per-application workflow.

The system performs:

1. Student-job matching
2. Recommendation ranking
3. Recommendation validation
4. Explainability generation
5. Payment simulation
6. Application submission


## 2. High Level Architecture


                 Raw Data
                    |
                    |
        -------------------------
        |                       |
 students.csv              jobs.csv
 applications.csv
        |
        |
        v

 Feature Engineering
        |
        |
        v

Student Features
Job Features


        |
        |
        v


Matching Model
(TF-IDF + Cosine Similarity)

        |
        |
        v


Match Scores


        |
        |
        v


Ranking Module

        |
        |
        v


Top-K Recommendations


        |
        |
        v


Validation Layer

        |
        |
        +----------------+
        |                |
 Valid Recommendation   Invalid Recommendation
        |
        |
        v


Explainability Module


        |
        |
        v


Payment Flow

        |
        |
        v


Application Submitted



## 3. Module Description


## Feature Engineering

Purpose:

Converts raw student and job information into machine-readable features.


Input:

- students.csv
- jobs.csv


Output:

- student_features.csv
- job_features.csv



## Matching Model

Purpose:

Calculates compatibility between student skills and job requirements.


Technique Used:

TF-IDF Vectorization + Cosine Similarity


Output:

Match score between 0-100.



## Ranking Module

Purpose:

Ranks available jobs based on match score.


Logic:

Higher match score receives higher ranking.


Output:

Top recommended jobs.



## Validation Module

Purpose:

Ensures only eligible recommendations can proceed to paid application.


Checks:

- Student exists
- Job exists
- Match score threshold
- Required fields available



## Explainability Module

Purpose:

Provides human-readable reasons behind recommendations.


Example:
    5 out of 5 required skills matched.

    Strong overall match (75.36%).

    Experience below job requirement.



## Payment Module

Purpose:

Simulates pay-per-application workflow.


Flow:

User selects job

↓

Payment status received

↓

Payment validated

↓

Application submitted



## API Layer

FastAPI provides live demonstration endpoints.


Endpoint:

POST /apply


Input:

```json
{
 "student_id":"S0156",
 "job_id":"J0067",
 "payment_status":"SUCCESS"
}

## Payment Module

Purpose:

Simulates pay-per-application workflow.


Flow:

User selects job

↓

Payment status received

↓

Payment validated

↓

Application submitted



## API Layer

FastAPI provides live demonstration endpoints.


Endpoint:

POST /apply


Input:

```json
{
 "student_id":"S0156",
 "job_id":"J0067",
 "payment_status":"SUCCESS"
}

Output:

Contains:

validation result
explanation
payment result
application status
End-to-End Flow

Student ID + Job ID

↓

Recommendation Generation

↓

Validation

↓

Explanation

↓

Payment

↓

Application Submission

--- 

## Concusion

The Task 7 architecture provides a complete end-to-end workflow for a pay-per-application recommendation system.

The architecture separates each major responsibility into independent modules including feature engineering, matching, ranking, validation, explainability, payment processing, and API handling. This modular design improves maintainability, testing, and future scalability.

The system ensures that recommendations are not only generated based on compatibility scores but are also validated before allowing paid applications. The explainability layer improves user trust by showing clear reasons behind recommendations, while the payment module simulates a realistic marketplace application flow.

By combining recommendation generation, quality checks, error handling, and payment processing, the architecture provides a reliable foundation for a real-world job marketplace platform.
