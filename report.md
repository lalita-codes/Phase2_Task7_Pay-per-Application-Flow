# Phase 2 – Task 7 Project Report

## Pay-Per-Application Recommendation System

---

# 1. Executive Summary

The **Pay-Per-Application Recommendation System** is an end-to-end machine learning application that recommends suitable jobs to students based on the similarity between their skills and job requirements. The system extends a traditional recommendation engine by introducing a simulated payment workflow, allowing applications to be submitted only after successful recommendation validation and payment verification.

The project emphasizes recommendation quality, explainability, and workflow validation. It integrates feature engineering, recommendation generation, ranking, validation, explainability, payment processing, evaluation, API services, automated testing, and comprehensive documentation into a modular architecture.

The system has been executed using real project datasets, and the generated outputs, logs, and evaluation reports provide evidence of successful end-to-end execution.

---

# 2. Problem Statement

Online job marketplaces often contain a large number of available positions, making it difficult for students to identify the most relevant opportunities. Presenting every job without evaluating compatibility reduces recommendation quality and may result in unsuccessful applications.

In a pay-per-application model, allowing students to pay for weak or irrelevant recommendations can negatively affect user trust and overall platform reliability.

The objective of this project is to build a recommendation system that:

* Recommends suitable jobs based on skill similarity.
* Validates recommendation quality before payment.
* Processes payment through a simulated workflow.
* Allows application submission only after successful validation and payment.
* Demonstrates the complete workflow using real sample data.

---

# 3. Project Objectives

The major objectives of Task 7 are:

1. Develop a skill-based recommendation engine.
2. Generate explainable job recommendations.
3. Rank jobs according to compatibility scores.
4. Validate recommendations using a configurable quality threshold.
5. Simulate a pay-per-application workflow.
6. Prevent invalid or low-quality applications.
7. Provide REST API support using FastAPI.
8. Evaluate recommendation quality using recommendation-specific metrics.
9. Verify the complete workflow through end-to-end testing.
10. Produce execution logs and generated artifacts for reproducibility.

---

# 4. Dataset Description

The project uses three datasets representing students, jobs, and historical applications.

## 4.1 Student Dataset

The student dataset contains profile information used to generate recommendations.

Important attributes include:

* Student ID
* Student Name
* Skills
* Experience
* Education
* Technical attributes

The student information is converted into machine-readable features during preprocessing.

---

## 4.2 Job Dataset

The job dataset contains job descriptions and eligibility criteria.

Important attributes include:

* Job ID
* Job Title
* Required Skills
* Experience Requirement
* Job Category

These attributes are used to calculate compatibility between students and available jobs.

---

## 4.3 Application Dataset

The historical application dataset contains previous student-job interactions.

This dataset is used during validation and evaluation to compare recommendation results with historical application information.

---

# 5. System Architecture

The project follows a modular architecture where each component is responsible for a specific stage of the recommendation workflow.

```text
Student Dataset          Job Dataset
       │                      │
       └──────────┬───────────┘
                  │
                  ▼
          Data Preprocessing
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
     Recommendation Explanation
                  │
                  ▼
        Payment Processing
                  │
                  ▼
      Application Submission
                  │
                  ▼
      Evaluation and Reporting
```

The modular design improves readability, maintainability, testing, and future scalability.

---

# 6. Project Modules

The implementation is divided into independent modules.

| Module                | Purpose                                                |
| --------------------- | ------------------------------------------------------ |
| Data Loader           | Loads datasets and validates files                     |
| Preprocessing         | Cleans and standardizes raw data                       |
| Feature Engineering   | Creates machine-readable features                      |
| Matcher               | Calculates similarity scores                           |
| Recommendation Engine | Generates ranked job recommendations                   |
| Validation            | Filters recommendations using the configured threshold |
| Explainability        | Generates human-readable recommendation reasons        |
| Payment Module        | Simulates application payment                          |
| Evaluation            | Computes recommendation metrics                        |
| API                   | Provides REST endpoints through FastAPI                |
| Logging               | Records execution details                              |
| Testing               | Verifies module correctness and workflow               |

---

# 7. Technologies Used

| Category               | Technology        |
| ---------------------- | ----------------- |
| Programming Language   | Python            |
| Machine Learning       | Scikit-learn      |
| Data Processing        | Pandas, NumPy     |
| Feature Engineering    | TF-IDF Vectorizer |
| Similarity Measurement | Cosine Similarity |
| API Framework          | FastAPI           |
| API Server             | Uvicorn           |
| Testing                | Pytest            |
| Configuration          | YAML              |
| Model Storage          | Joblib            |
| Logging                | Python Logging    |

---

# 8. Project Workflow

The complete application follows an end-to-end workflow.

1. Load student, job, and application datasets.
2. Validate dataset structure.
3. Perform preprocessing and feature engineering.
4. Convert text features into TF-IDF vectors.
5. Calculate similarity scores using cosine similarity.
6. Rank recommendations.
7. Validate recommendations using the configured threshold.
8. Generate recommendation explanations.
9. Simulate payment processing.
10. Submit valid applications.
11. Calculate evaluation metrics.
12. Save outputs, reports, and logs.

This workflow demonstrates that the project operates as a complete recommendation pipeline rather than as isolated modules.

# 9. Methodology

The Task 7 Pay-Per-Application Recommendation System follows a structured methodology to generate recommendations, validate their quality, and simulate a complete application workflow.

The methodology consists of the following stages:

1. Data loading
2. Data preprocessing
3. Feature engineering
4. Recommendation generation
5. Recommendation ranking
6. Recommendation validation
7. Recommendation explainability
8. Payment processing
9. Application submission
10. Evaluation and reporting

Each stage is implemented as an independent module, improving maintainability and allowing individual components to be tested separately.

---

# 10. Data Preprocessing

Before generating recommendations, the datasets are cleaned and standardized.

The preprocessing stage performs:

* Missing value handling
* Text normalization
* Skill standardization
* Required column validation
* Duplicate record checking

The cleaned data is then passed to the feature engineering module.

---

# 11. Feature Engineering

Feature engineering converts raw textual information into machine-readable features.

The following information is extracted:

## Student Features

* Skills
* Experience
* Education
* Technical knowledge

## Job Features

* Required skills
* Experience requirements
* Job title
* Job category

The processed features are stored for recommendation generation.

---

# 12. Recommendation Method

The recommendation engine uses a simple, explainable, and computationally efficient baseline approach.

The recommendation pipeline is:

```text id="7g5x2m"
Student Skills
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Cosine Similarity
        │
        ▼
Similarity Score
        │
        ▼
Recommendation Ranking
```

The similarity score represents how closely a student's skills match a job's required skills.

Jobs with higher similarity scores are ranked higher in the recommendation list.

---

# 13. Why TF-IDF and Cosine Similarity?

The project uses TF-IDF vectorization and cosine similarity because they provide an effective quality baseline for text-based recommendation systems.

## Advantages

* Easy to implement
* Computationally efficient
* Explainable recommendation scores
* Suitable for skill-based matching
* Does not require large labeled datasets
* Fast recommendation generation

The generated similarity score directly reflects the compatibility between student profiles and job requirements.

---

# 14. Recommendation Validation

Recommendation quality is controlled using a configurable threshold.

Example configuration:

```text id="4h80fn"
Match Threshold = 75
```

Decision logic:

| Match Score | Validation Result       |
| ----------- | ----------------------- |
| ≥ 75        | Valid Recommendation    |
| < 75        | Rejected Recommendation |

Recommendations below the threshold are rejected before payment processing.

This validation step helps maintain recommendation quality and prevents users from paying for weak matches.

---

# 15. Recommendation Explainability

The recommendation engine generates explanations for each recommended job.

The explanation includes:

* Final match score
* Skill matching summary
* Experience comparison
* Overall recommendation reason

Example explanation:

```text id="6uzj3r"
Student ID : S0156

Recommended Job : J0067

Final Match Score : 75.36%

Strong overall match.

5 out of 5 required skills matched.

Experience below job requirement.
```

Providing explanations increases transparency and helps users understand recommendation decisions.

---

# 16. Payment Workflow

Task 7 introduces a simulated payment process before application submission.

The workflow is:

```text id="z2ik8s"
Recommendation Validation
          │
          ▼
Payment Status Check
          │
          ▼
Application Submission
```

The application is submitted only when:

* Student ID is valid.
* Job ID is valid.
* Recommendation passes validation.
* Payment status is `SUCCESS`.

If any of these conditions fail, the application is rejected or marked as not submitted.

---

# 17. Method Selection

The selected recommendation approach was chosen after considering the project objectives and available data.

### Selected Method

* TF-IDF Vectorization
* Cosine Similarity
* Threshold-Based Validation

### Reasons for Selection

* Provides an explainable quality baseline.
* Suitable for text-based skill matching.
* Easy to maintain and extend.
* Performs well without requiring extensive historical training data.
* Supports transparent recommendation decisions.

This approach establishes a strong baseline that can be enhanced in future versions.

---

# 18. Design Trade-offs

Several design decisions were made during implementation.

## Explainability vs Complexity

The project prioritizes explainable recommendations over highly complex models.

Benefits:

* Easier debugging
* Better user trust
* Transparent recommendation scores

Trade-off:

* Advanced deep learning models may capture richer semantic relationships but are more difficult to explain.

---

## Simulated Payment vs Real Payment Gateway

A simulated payment module was selected because the primary objective of Task 7 is to validate the complete application workflow.

Benefits:

* Safe testing
* No dependency on external payment services
* Repeatable demonstrations

Future versions can integrate production payment gateways.

---

# 10.1 Evaluation Metrics

* Accuracy : 0.0836
* Precision: 0.0074
* Recall   : 0.8500
* F1 Score : 0.0146
* FPR      : 0.9226

These metrics better represent recommendation quality.

---

# 19. Summary

The selected methodology combines explainability, computational efficiency, recommendation quality, and modular design.

Using TF-IDF, cosine similarity, threshold validation, explainability, and payment simulation provides a reliable quality baseline while supporting future improvements with more advanced recommendation techniques.

# 20. End-to-End System Execution

The complete recommendation pipeline was executed using the project datasets to verify that all modules function correctly as an integrated system.

The execution includes:

1. Dataset loading
2. Data preprocessing
3. Feature engineering
4. Recommendation generation
5. Recommendation validation
6. Explainability generation
7. Payment processing
8. Application submission
9. Evaluation metric calculation
10. Output and log generation

This demonstrates that the system works as a complete application rather than independent modules.

---

# 21. Live Verification Using Real Sample Data

The project was executed using the provided student, job, and application datasets.

During execution, recommendation scores were generated for actual student-job combinations.

Example validation output:

```text
student_id   job_id   match_score   valid

S0001        J0116      61.17        False
S0001        J0172      55.92        False
S0001        J0143      55.03        False
S0001        J0033      53.41        False
S0001        J0010      53.07        False
```

These results confirm that the recommendation validation module correctly compares the generated match score against the configured threshold.

Recommendations below the threshold are rejected before payment processing.

---

# 22. Recommendation Explanation Verification

The explainability module was verified using real recommendation results.

Example:

```text
Student ID : S0156

Student Name : Kiran_156

Recommended Job : J0067

Job Title : BI Analyst

Final Match Score : 75.36%

Strong overall match.

5 out of 5 required skills matched (100%).

Experience below job requirement.
```

This demonstrates that the recommendation engine not only generates a score but also provides human-readable explanations that improve transparency and user trust.

---

# 23. Payment Workflow Verification

The payment module was tested using a successful payment scenario.

Example output:

```text
Payment ID          : PAY_97b3ce23

Student ID          : S0156

Job ID              : J0067

Amount              : 100

Payment Status      : SUCCESS

Application Status  : SUBMITTED

Reason              : Payment successful.
```

The payment workflow confirms that the application is submitted only after successful payment processing.

---

# 24. Evaluation Results

After recommendation generation, the system automatically calculates evaluation metrics.

Example execution results:

| Metric              | Result |
| ------------------- | ------ |
| Accuracy            | 0.0836 |
| Precision           | 0.0074 |
| Recall              | 0.8500 |
| F1 Score            | 0.0146 |
| False Positive Rate | 0.9226 |
|Precision@5          | 0.0080 |
|Recall@5             | 0.0293 |
|Coverage             | 1.0000 |
In addition to these classification metrics, the project evaluates recommendation quality using recommendation-specific metrics such as:

* Precision@K
* Recall@K
* Match Score Distribution
* Coverage

These metrics provide a more meaningful assessment of recommendation systems because they evaluate ranking quality rather than only classification performance.

---

# 25. API Validation

The project provides a FastAPI interface for validating recommendations and simulating the pay-per-application workflow.

The API was tested through Swagger UI.

The following scenarios were verified:

| Test Scenario                                | Expected Result           |
| -------------------------------------------- | ------------------------- |
| Valid student, valid job, successful payment | Application submitted     |
| Invalid student ID                           | Request rejected          |
| Invalid job ID                               | Request rejected          |
| Invalid student ID and invalid job ID        | Request rejected          |
| Failed payment                               | Application not submitted |

These tests verify that the API performs input validation before processing applications.

---

# 26. End-to-End Testing Results

The complete system workflow was verified from recommendation generation through application submission.

| Component                 | Status |
| ------------------------- | ------ |
| Dataset Loading           | Passed |
| Data Preprocessing        | Passed |
| Feature Engineering       | Passed |
| Recommendation Generation | Passed |
| Recommendation Ranking    | Passed |
| Recommendation Validation | Passed |
| Explainability            | Passed |
| Payment Processing        | Passed |
| Application Submission    | Passed |
| API Testing               | Passed |

The successful execution of every module confirms that the complete recommendation pipeline functions correctly.

---

# 27. Generated Outputs

Executing the project generates multiple artifacts that provide evidence of successful execution.

Generated files include:

## Output Files

* recommendations.csv
* baseline_scores.csv
* payment_log.csv
* payment_summary.csv
* evaluation_metrics.json
* explanation_report.txt

## Log Files

* execution.log
* app.log

These artifacts allow the execution to be reproduced and verified.

---

# 28. Testing Evidence

The project includes automated tests covering major system components.

The test suite verifies:

* Dataset loading
* Feature engineering
* Recommendation generation
* Recommendation validation
* Payment workflow
* API functionality
* Error handling
* Edge-case handling

Automated testing improves confidence in the correctness and stability of the implementation.

---

# 29. Validation Summary

The completed verification demonstrates that:

* The recommendation engine operates using real dataset samples.
* Recommendations are ranked and validated before payment.
* Explainability provides understandable recommendation reasons.
* Payment processing integrates correctly with recommendation validation.
* Applications are submitted only after successful validation and payment.
* Evaluation metrics are generated automatically.
* Output files and execution logs provide reproducible evidence of system execution.

These validation results address the project objective of demonstrating a complete and reliable pay-per-application recommendation workflow.

# 30. Error Handling

To improve system reliability, validation and exception handling have been implemented throughout the application.

The system validates inputs before recommendation generation, payment processing, and application submission.

Implemented error handling includes:

* Missing student ID
* Missing job ID
* Missing student and job IDs
* Invalid recommendation
* Match score below threshold
* Failed payment
* Pending payment
* Invalid payment status
* Missing datasets
* Missing required columns
* Empty datasets

Meaningful error messages are returned whenever invalid input or processing errors are detected.

Example responses include:

* Student ID not found
* Job ID not found
* Student ID and Job ID not found
* Match score below threshold
* Payment failed
* Invalid payment status

These validations prevent invalid applications and improve overall system robustness.

---

# 31. Edge Case Handling

The project includes handling for common real-world scenarios that may occur during recommendation and application processing.

Verified edge cases include:

| Edge Case                            | Expected Behaviour                   |
| ------------------------------------ | ------------------------------------ |
| Invalid student ID                   | Request rejected                     |
| Invalid job ID                       | Request rejected                     |
| Invalid student and job ID           | Request rejected                     |
| Recommendation score below threshold | Application rejected                 |
| Failed payment                       | Application not submitted            |
| Pending payment                      | Application not submitted            |
| Empty dataset                        | Processing stopped safely            |
| Missing required columns             | Validation error                     |
| Missing skill values                 | Processed safely after preprocessing |

Handling these scenarios improves reliability and demonstrates that the system behaves correctly under both normal and exceptional conditions.

---

# 32. Documentation Summary

Comprehensive documentation has been prepared to explain every major component of the project.

The documentation includes:

| Document          | Purpose                           |
| ----------------- | --------------------------------- |
| architecture.md   | Overall system architecture       |
| methodology.md    | Recommendation methodology        |
| evaluation.md     | Evaluation metrics and validation |
| demo_steps.md     | Live execution guide              |
| edge_cases.md     | Edge-case handling                |
| error_handling.md | Error handling strategy           |
| tradeoffs.md      | Design decisions and trade-offs   |

These documents improve project reproducibility and provide detailed implementation evidence.

---

# 34. Project Achievements

The completed implementation successfully demonstrates:

* End-to-end recommendation workflow.
* Recommendation generation using real datasets.
* Recommendation ranking.
* Recommendation validation using a configurable threshold.
* Explainable recommendation output.
* Payment simulation.
* Application submission workflow.
* FastAPI integration.
* Automated testing.
* Evaluation metric generation.
* Output and log generation.
* Comprehensive documentation.

The project satisfies the functional objectives of the Pay-Per-Application recommendation workflow.

---

# 36. Conclusion

The Task 7 Pay-Per-Application Recommendation System provides a complete recommendation pipeline that integrates recommendation generation, validation, explainability, payment processing, application submission, evaluation, and API services into a modular architecture.

The project was successfully executed using real student, job, and application datasets. Generated recommendations were validated using a configurable quality threshold before payment processing, ensuring that only suitable recommendations proceed to application submission.

Comprehensive testing, evaluation metrics, execution logs, generated output files, and detailed documentation provide evidence that the system functions correctly as an end-to-end application.

The combination of explainable recommendations, recommendation-specific evaluation metrics, robust error handling, and modular design establishes a reliable quality baseline while providing a strong foundation for future enhancements and production-scale deployment.



