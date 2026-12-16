# Data-Enginnering-task---01

Profile Source Data - Data Engineering Internship Task 01

## 1. Project Overview
This project focuses on profiling source data and performing basic data quality validation as part of a Data Engineering Internship.

## 2. Input Data
- Source File: practice-data.csv
- Total Records: 160
- Total Columns: 6

## 3. Tools and Technologies
- Python
- CSV Module
- VS Code
- Git and GitHub

## 4. Project Structure
- data/ - Original input files and validation template
- src/ - Python scripts for profiling and validation
- output/ - Working copy, profiling report and validation results

## 5. Tasks Performed
- Inspected the source CSV file.
- Reviewed the data dictionary.
- Created a separate working copy of the source data.
- Profiled event_id and order_id uniqueness.
- Checked updated_at timestamp format.
- Created a profiling report.
- Executed three validation test cases.

## 6. Data Profiling Results
- Total Records: 160
- Duplicate event_id: 0
- Duplicate order_id: 0
- Invalid timestamps: 0

## 7. Validation Results
- T01 - Normal Input: PASS
- T02 - Missing Input: PASS
- T03 - Constraint Violation: PASS

## 8. How to Run
Run the following commands from the project folder:

```bash
py src/profile_data.py
py src/create_working_copy.py
py src/profile_quality.py
py src/run_validation.py
```

## 9. Limitations
Only identifier uniqueness and timestamp format were checked in this initial profiling exercise. Other data fields may require additional validation.

## 10. Conclusion
The initial source data profiling and three validation test cases were completed successfully. The original source data was preserved, and a separate working copy was used.


## 11. Data Assumptions
- event_id and order_id are synthetic identifiers and must be preserved as text.
- updated_at must follow the ISO date/time format: YYYY-MM-DDTHH:MM:SSZ.
- Region values are fictional practice values.
- Amount values represent fictional practice data.
- Status values are treated as practice data.
- Original input data is preserved without modification.
- A separate working copy is used for profiling.
- Duplicate event_id is used as a synthetic constraint violation test.

## 12. Setup and Reproduction
Requirements:
- Python 3
- VS Code

Run commands from the project root folder:

1. py src/profile_data.py
2. py src/create_working_copy.py
3. py src/profile_quality.py
4. py src/run_validation.py

The generated working copy and reports are stored in the output folder.
