# Task 7 - Design Trade-offs

## 1. Overview

This document explains the major design decisions and trade-offs considered while developing the Task 7 Pay-Per-Application Recommendation System.

A recommendation system requires balancing multiple factors:

- Recommendation quality
- Explainability
- Computational cost
- Scalability
- Implementation complexity
- User trust

The selected approach focuses on building a reliable quality baseline before moving towards advanced models.

---

# 2. Recommendation Algorithm Selection Trade-off


## Selected Approach

The system uses:

TF-IDF Vectorization

Cosine Similarity

Threshold-Based Filtering

---

## Why This Method Was Chosen

### Explainability

The similarity score clearly represents how closely student skills match job requirements.

Example:

Student Skills:
Python, SQL, Machine Learning

Job Skills:
Python, SQL, Analytics

Match Score:
75.36%

Users can understand why a recommendation was generated.

---

### Low Data Dependency

The method does not require a large labeled dataset.

This is suitable because initial marketplace systems may not have enough historical application data.

---

### Faster Development

Compared with deep learning models, TF-IDF provides:

- Faster implementation
- Easier debugging
- Lower computational requirements

---

# 3. TF-IDF vs Advanced Embedding Models

## TF-IDF Approach

Advantages:

- Simple implementation
- Fast execution
- Transparent scoring
- Works well for keyword-based matching

Limitations:

- Cannot understand deep semantic relationships
- Depends on exact word similarity

Example:

Machine Learning

ML

may not always be considered the same.

---

## Embedding-Based Models

Examples:

- Sentence Transformers
- BERT-based models

Advantages:

- Better semantic understanding
- Handles similar meanings
- More accurate for complex text

Limitations:

- Higher computational cost
- More complex deployment
- Harder explanation generation

---

## Decision

TF-IDF was selected because Task 7 focuses on creating a reliable and explainable baseline recommendation system.

Future versions can integrate embeddings for improved accuracy.

---

# 4. Rule-Based Validation vs Machine Learning Classification

## Rule-Based Threshold

Selected approach:

if match_score >= 75:
accept recommendation

Advantages:

- Easy to understand
- Easy to modify
- Direct quality control

Limitations:

- Requires manual threshold tuning
- Does not learn automatically

---

## ML-Based Acceptance Model

Advantages:

- Learns from historical applications
- Can predict conversion probability

Limitations:

- Requires sufficient labeled data
- Less transparent
- Requires model monitoring

---

## Decision

Threshold validation was selected because it provides a clear and explainable quality baseline.

---

# 5. Explainability vs Prediction Complexity

## Explainable System

The system provides:

- Match score
- Skill overlap
- Recommendation reasons

Advantages:

- Builds user trust
- Easier debugging
- Suitable for marketplace applications

Limitations:

- May sacrifice some prediction accuracy

---

## Complex Black-Box Models

Advantages:

- Potentially higher accuracy
- Learns complex patterns

Limitations:

- Difficult to explain decisions
- Requires additional explainability techniques

---

## Decision

Explainability was prioritized because users are paying to apply for jobs and need confidence in recommendations.

---

# 6. Real-Time Processing vs Batch Processing


## Batch Recommendation

Example:

Generate recommendations daily.

Advantages:

- Lower system load
- Efficient for large datasets

Limitations:

- Recommendations may become outdated

---

## Real-Time Recommendation

Example:

Generate recommendation during user request.

Advantages:

- Fresh results
- Better user experience

Limitations:

- Requires more computation

---

## Decision

The Task 7 system supports real-time API-based validation and recommendation flow because payment happens during user interaction.

---

# 7. Payment Simulation vs Real Payment Gateway

## Simulated Payment

Selected approach:

payment_status = SUCCESS / FAILED

Advantages:

- Safe for testing
- Easy demonstration
- No external dependency

Limitations:

- Does not process actual transactions

---

## Real Payment Gateway

Examples:

- Razorpay
- Stripe

Advantages:

- Production-ready payments
- Real transaction handling

Limitations:

- Requires API keys
- Requires security handling
- Requires financial compliance

---

## Decision

Payment simulation is appropriate for Task 7 evaluation because the objective is demonstrating the complete application workflow.

---

# 8. Accuracy Metrics vs Recommendation Metrics

## Traditional Classification Metrics

Examples:

- Accuracy
- Precision
- Recall
- F1 Score

Limitations:

These metrics do not fully represent recommendation quality.

---

## Recommendation Metrics

Selected metrics:

### Precision@K

Measures relevance of top recommendations.

### Recall@K

Measures retrieved suitable opportunities.

### Coverage

Measures users receiving recommendations.

### Match Score Distribution

Shows recommendation quality range.

---

## Decision


Recommendation-specific metrics are preferred because the system ranks jobs instead of only predicting labels.


---

# 9. Scalability Trade-off


## Current Baseline

Uses:

- TF-IDF vectors
- Similarity calculation

Advantages:

- Suitable for small and medium datasets
- Easy deployment

Limitations:

- Large-scale marketplaces may require optimization

---

# 10. Summary of Final Design Decisions

| Component | Selected Method | Reason |
|---|---|---|
| Text Matching | TF-IDF | Explainable baseline |
| Similarity | Cosine Similarity | Simple compatibility scoring |
| Filtering | Threshold Validation | Quality control |
| Explanation | Skill-based reasons | User trust |
| Payment | Simulation | Safe testing |
| Evaluation | Precision@K, Recall@K, Coverage | Recommendation-focused metrics |
| API | FastAPI | Easy integration |

---

# Conclusion


The Task 7 system intentionally selects simple, explainable, and reliable methods instead of complex black-box approaches.

The chosen design provides a strong quality baseline while maintaining transparency, easy debugging, and practical deployment considerations.