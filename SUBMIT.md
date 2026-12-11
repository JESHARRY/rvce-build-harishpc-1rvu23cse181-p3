# P3 – Late Delivery Report

## 1. How to run

Command: `python app.py`

URL: http://localhost:8000

## 2. My first prompt

Tool used: ChatGPT

Exact prompt:

This is an interview assessment, help me to complete this within the given deadline. Tell what and all the steps to do after completing the project, I want to address the problem and give me the perfect, proper solution to show my interviewer ok.

## 3. Assumptions I made

All approved business assumptions are documented in ASSUMPTIONS.md with specific shipment IDs, including missing deliveries, holiday adjustments, inconsistent timestamp formats, exact deadline deliveries and invalid chronological records.

## 4. One thing the AI got wrong and how I caught it

The initial AI analysis missed shipment SF4010 as a holiday-delivery exception. Reviewing the original shipment data against the hub holiday file revealed this additional anomaly. The application now preserves and flags both SF4009 and SF4010.

## 5. One bug I hit and how I fixed it

During the initial GitHub push, Git returned the error "'origin' does not appear to be a git repository." I identified that the remote repository had not been configured. I fixed the issue using git remote add origin with the correct repository URL and successfully pushed the main branch.

## 6. What I would do with more time

- Introduce configurable report dates.
- Add historical hub performance analysis.
- Provide downloadable reports for operations teams.
- Introduce automated data-quality monitoring.
- Extend testing for additional holiday and timestamp scenarios.

## Submission note

My initial Git commit contained README.md instead of ASSUMPTIONS.md. No application code was included in that initial commit. My business assumptions were reviewed and approved before this commit.