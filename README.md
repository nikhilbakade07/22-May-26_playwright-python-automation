# Playwright Python Automation Framework

## Project Overview
This repository contains a scalable Web UI automation testing framework built using Playwright and Python. It employs the Page Object Model (POM) design pattern.

## Folder Structure
```text
playwright-python-automation/
├── tests/              # Test case scripts
├── pages/              # Page Object classes
├── utils/              # Helper utilities
├── reports/            # Generated test execution reports
├── screenshots/        # Captured failure screenshots
├── requirements.txt    # Managed python dependencies
├── README.md           # Project documentation manual
└── .gitignore          # Rules for excluded file tracking
```

## Setup and Execution
1. Install dependencies: `pip install -r requirements.txt`
2. Install browsers: `playwright install`
3. Run tests: `pytest`
