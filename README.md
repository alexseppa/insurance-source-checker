
# Insurance Source Checker

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![Tests](https://github.com/alexseppa/insurance-source-checker/actions/workflows/tests.yml/badge.svg)

## Live Demo

[Try the application](https://insurance-source-checker-drtmdxwi2oda8h4vzvbr9o.streamlit.app/)

## About the Project

Insurance Source Checker is a Python application for retrieving
fictional insurance clauses and verifying their sources.

I developed this project as a learning project and a work sample
for a junior software developer position. My goal was to improve
my skills in Python, automated testing, static type checking
and professional software development workflows.

## Features

- Insurance clause retrieval from JSON data.
- Support for predefined Finnish, English and Swedish questions.
- Source identification and exact text verification.
- Handling of unknown and ambiguous questions.
- Preservation of insurance coverage restrictions.
- Browser-based user interface with Streamlit.
- Command-line interface.
- Automated unit, regression and user interface tests.

## Technologies

- Python
- Python Type Hints
- Pytest
- Mypy (strict mode)
- Streamlit
- JSON
- Git and GitHub
- GitHub Actions
- Streamlit Community Cloud

## Project Structure

    insurance-source-checker/
    ├── .github/workflows/
    │   └── tests.yml
    ├── data/
    │   └── clauses.json
    ├── insurance_checker/
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── models.py
    │   ├── repository.py
    │   └── service.py
    ├── tests/
    │   ├── test_service.py
    │   └── test_app.py
    ├── app.py
    ├── mypy.ini
    ├── requirements.txt
    ├── requirements-dev.txt
    └── README.md

## Architecture

    User question
         |
    Streamlit UI / CLI
         |
    Insurance clause retrieval
         |
    JSON source data
         |
    Answer and source verification
         |
    Result

The user interface, data models, data loading and business
logic are separated into their own modules.

## Testing and Code Quality

The project contains 24 automated tests:

- 17 tests for application logic and source verification.
- 7 automated Streamlit UI tests.

The tests cover:

- Correct insurance clause retrieval.
- Supported question languages.
- Unknown and ambiguous questions.
- Incorrect source IDs.
- Modified answer content.
- Missing coverage restrictions.
- Duplicate source IDs.
- Empty user input.
- User interface responses.

All 24 tests passed locally.
Strict mypy checking passed with no issues in 8 source files.

GitHub Actions runs automated tests and static type checking
on pushes and pull requests.

## Run Locally

Clone the repository:

    git clone https://github.com/alexseppa/insurance-source-checker.git
    cd insurance-source-checker

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

On Linux or macOS:

    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements-dev.txt

Start the application:

    python -m streamlit run app.py

Run automated tests:

    python -m pytest -v

Run strict type checking:

    python -m mypy --strict insurance_checker tests app.py

## Development Workflow

The project was developed using Git feature branches,
commits, pull requests and automated checks.

Development steps included:

1. Initial Python application.
2. Theft coverage and regression tests.
3. Strict static type checking with mypy.
4. Streamlit user interface.
5. Automated user interface testing.
6. Cloud deployment.

## AI Assistance

ChatGPT was used to generate the initial project scaffold
and to assist with development and learning.

I worked with the project locally, implemented changes
with AI assistance, ran automated tests and type checking,
managed feature branches and pull requests, and deployed
the application.

## Limitations

- All insurance data is fictional.
- Retrieval is based on predefined question aliases.
- The application does not use a large language model.
- The application does not translate answers.
- Source verification is based on exact text matching.
- The application does not provide real insurance advice.

This is an independent learning project and is not
affiliated with any insurance company or employer.
