# Task 7 - Pay Per Application System Demo Steps

## 1. Purpose

This document explains how to run and demonstrate the complete Task 7 workflow.

The demo verifies:

- Recommendation generation
- Job ranking
- Recommendation validation
- Explainability output
- Payment processing
- Application submission
- Error handling


---

# 2. Environment Setup

## Create Virtual Environment

```bash
python -m venv .venv

```
Activate Environment

Windows:
```bash
.venv\Scripts\activate
```
Install Dependencies

```bash
pip install -r requirements.txt
```

3. Run Automated Tests

Execute:

```bash

pytest -v
```

Expected Output:

24 passed

The tests verify:

Dataset loading
Matching logic
Ranking logic
Payment flow
Edge case handling

--- 

4. Run Complete Pipeline

Execute:

```bash

python main.py

```

The pipeline performs:

Raw Data
   |
   |
Feature Engineering
   |
   |
Matching Model
   |
   |
Ranking
   |
   |
Validation
   |
   |
Explanation
   |
   |
Payment Simulation
   |
   |
Application Submission

---

5. Live Pipeline Output Verification

The execution displays:

Recommendation Validation

Example:

student_id   job_id   match_score   valid

S0001        J0116      61.17       False
S0156        J0067      75.36       True

This confirms that recommendations are filtered using the configured threshold.

--- 

6. Recommendation Explanation Demo

Example output:

TASK 7 - RECOMMENDATION EXPLANATION


Student ID : S0156

Student Name : Kiran_156


Recommended Job : J0067

Job Title : BI Analyst


Final Match Score : 75.36%


Strong overall match (75.36%).

5 out of 5 required skills matched (100%).

Experience below job requirement.

The explanation improves transparency by showing why the recommendation was generated.

--- 

7. Payment Flow Demo

After successful recommendation validation:

Example:

================ PAYMENT FLOW RESULT ================


{
'payment_id': 'PAY_ff893f8f',
'student_id': 'S0156',
'job_id': 'J0067',
'amount': 100,
'status': 'SUCCESS',
'application_status': 'SUBMITTED',
'reason': 'Payment successful.'
}


======================================================

Verification:

Payment amount recorded
Payment status validated
Application submitted after successful payment

---

8. Run API Demo

Start FastAPI:

```bash

uvicorn app:app --reload
```

Server starts:

http://127.0.0.1:8000

Open:

http://127.0.0.1:8000/docs

Swagger UI provides interactive API testing.

---

9. Test Successful Application

Request:

{
 "student_id": "S0156",
 "job_id": "J0067",
 "payment_status": "SUCCESS"
}

Expected:

{
 "validation": {
     "valid": true
 },

 "payment": {
     "status": "SUCCESS",
     "application_status": "SUBMITTED"
 }
}

---

10. Test Invalid Student ID

Request:

{
 "student_id": "S9999",
 "job_id": "J0067",
 "payment_status": "SUCCESS"
}

Expected:

{
 "status":"REJECTED",
 "reason":
 "Student ID S9999 not found."
}

---

11. Test Invalid Job ID

Request:

{
 "student_id": "S0156",
 "job_id": "J9999",
 "payment_status": "SUCCESS"
}

Expected:

{
 "status":"REJECTED",
 "reason":
 "Job ID J9999 not found."
}

---

12. Test Failed Payment

Request:

{
 "student_id":"S0156",
 "job_id":"J0067",
 "payment_status":"FAILED"
}

Expected:

Payment rejected.

Application status:
NOT_SUBMITTED

---

13. Evidence Generated

The demo generates:

Outputs
outputs/

recommendations.csv

baseline_scores.csv

payment_log.csv

payment_summary.csv

Logs
logs/

execution.log

app.log

training_log.txt

These files provide execution evidence and reproducibility.

---

14. Screen Recording Checklist

During recording show:

Step 1

Project structure:

data/
src/
tests/
outputs/
docs/
Step 2

Run tests:

```bash

pytest -v
 
```

Run pipeline:

```bash

python main.py

```

Run API:

```bash

uvicorn app:app --reload

```

Show Swagger UI:

/docs
Step 5

Test:

Valid application
Invalid student ID
Invalid job ID
Failed payment

---

15. Conclusion

The live demonstration verifies that the complete Task 7 workflow works using real dataset samples.

The demo successfully proves recommendation generation, ranking, validation, explainability, payment processing, and application submission as an integrated system.

Testing invalid inputs and payment failures demonstrates that the system can handle real-world edge cases safely.

The generated outputs, logs, and API responses provide evidence of end-to-end execution and system reliability.

