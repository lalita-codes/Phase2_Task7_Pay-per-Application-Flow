# Task 7 - Edge Case Handling

## 1. Overview

A production recommendation and pay-per-application system must handle unexpected inputs and failure scenarios safely.

This document explains the edge cases handled in the Task 7 system and the expected behavior for each case.

The goal is to ensure:

- System reliability
- Data correctness
- Prevention of invalid applications
- Better user experience

---

# 2. Missing Student ID

## Scenario

A user provides a student ID that does not exist in the student dataset.

Example:
Student ID: S9999

## Handling

The system checks whether the student ID exists before processing the application.

## Expected Result

Status: REJECTED

Reason:
Student ID S9999 not found.

No recommendation or payment process is executed.

---

# 3. Missing Job ID

## Scenario

A user provides a job ID that is not available in the job dataset.

Example:

Job ID: J9999

## Handling

The system validates job availability before allowing application submission.


## Expected Result

Status: REJECTED

Reason:
Job ID J9999 not found.

---

# 4. Invalid Student and Job Combination

## Scenario

A student exists, and a job exists, but the generated recommendation is not valid for that combination.

Example:

Student ID: S0001

Job ID: J0116

Match Score: 61.17

## Handling

The validation layer compares the match score with the configured threshold.

Configured threshold:

75

## Expected Result

Status: REJECTED

Reason:
Match score below threshold.

---

# 5. Low Match Score


## Scenario

The recommendation score is below the minimum acceptable quality.


Example:

Match Score: 55.92
Required Threshold: 75


## Handling

The recommendation is rejected to protect paid application conversion quality.

## Expected Result

valid = False

reason:
Match score below threshold.

---

# 6. Empty Skill Information

## Scenario

Student or job records contain missing skill information.

Example:

skills = NULL

## Handling

The feature engineering module converts missing skills into empty strings.


Example:


Before:


None


After cleaning:

""

The system continues processing without failure.

---

# 7. Duplicate Applications

## Scenario

A student attempts to apply multiple times for the same job.

Example:

Student ID: S0156

Job ID: J0067

## Handling

The system checks previous application records and prevents duplicate submissions.

## Expected Result

Duplicate application detected.

---

# 8. Invalid Payment Status

## Scenario

Payment status received is not supported.

Example:

payment_status = "UNKNOWN"

## Allowed Values

SUCCESS

FAILED

PENDING


## Handling

The payment module validates payment status before processing.

## Expected Result

Invalid payment status.

---

# 9. Failed Payment


## Scenario

Payment transaction fails.


Example:

payment_status = FAILED

## Handling


The application should not be submitted.


## Expected Result

Payment Status:
FAILED

Application Status:
NOT_SUBMITTED

---

# 10. Pending Payment


## Scenario

Payment is still processing.


Example:



payment_status = PENDING



## Handling


The application remains incomplete until payment confirmation.

## Expected Result

Application Status:
NOT_SUBMITTED

---

# 11. Empty Dataset

## Scenario

Input CSV file exists but contains no records.

Example:

students.csv

(empty)


## Handling

The data loader validates file content before processing.


## Expected Result

Error:
No data available.

---

# 12. Missing Required Columns


## Scenario


Dataset does not contain required fields.


Example:


Missing:


student_id
skills

## Handling


Schema validation checks required columns.


## Expected Result

Missing required columns error.

---

# 13. Invalid API Request


## Scenario


API receives incomplete information.


Example:


Missing:


job_id



## Handling


Pydantic request validation rejects invalid input.


## Expected Result

Request validation error.

---

# 14. Edge Case Testing Evidence


All edge cases are verified through automated tests.


Test file:



tests/test_edge_cases.py



Covered cases:


| Test Case | Result |
|---|---|
| Missing student | Passed |
| Missing job | Passed |
| Duplicate application | Passed |
| Low match score | Passed |
| Missing columns | Passed |
| Empty skills | Passed |
| Invalid payment status | Passed |

---

# Conclusion


The Task 7 system includes comprehensive edge case handling across data processing, recommendation validation, API requests, and payment workflow.

By handling invalid inputs, low-quality recommendations, and 
payment failures, the system prevents incorrect applications and improves reliability for a real-world job marketplace environment.
