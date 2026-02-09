# Autonomous Insurance Claims Processing Agent

This project can read FNOL (First Notice of Loss) documents, extract important information, validate it, and automatically route the claim to the correct processing queue.

## Features
- PDF/TXT parsing
- Field extraction using regex
    - A predefined list of required fields is created (policy number, insured name, date of loss, description, estimated damage, claim type, etc.).
    - For each field, a regular-expression pattern is defined.
    - The system scans the text and extracts matching values.
    - If a field is not found, it is stored as None.
- Missing field detection
    - Any field that has None value is added to a missingFields list.
- Rule-based routing
- JSON output

## Run
To run the program use the command
python main.py
