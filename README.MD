# SEZ Playwright Automation Framework

> **Professional End-to-End Web Automation Framework built using Playwright + Python + Pytest + EasyOCR**

## Project Overview

The **SEZ Playwright Automation Framework** is a robust, modular, and reusable automation framework developed to automate workflows on the SEZ Online portal.

The framework follows the **Page Object Model (POM)** design pattern and emphasizes:

* Reusability
* Maintainability
* Readability
* Scalability
* Easy debugging
* Enterprise-style project structure

The framework automates:

* Login
* CAPTCHA solving
* Dashboard navigation
* Popup handling
* Report download
* PDF generation
* Logging
* Screenshot capture

---

# Features

* Playwright Sync API
* Python
* Pytest
* Page Object Model
* EasyOCR CAPTCHA Recognition
* OpenCV Image Processing
* Automatic Excel Download
* PDF Generation
* Custom Logging
* Config Driven Execution
* Screenshot Support
* Cross Browser Ready
* Reusable BasePage
* Modular Design

---

# Technology Stack

| Technology | Purpose              |
| ---------- | -------------------- |
| Python     | Programming Language |
| Playwright | Browser Automation   |
| Pytest     | Test Execution       |
| EasyOCR    | CAPTCHA Recognition  |
| OpenCV     | Image Processing     |
| Colorlog   | Colored Console Logs |
| JSON       | Configuration        |
| Git        | Version Control      |

---

# Project Structure

```
SEZ_Playwright
│
├── config
│   ├── config.json
│   └── config.template.json
│
├── pages
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests
│   ├── test_login.py
│   └── test_print_boe.py
│
├── utils
│   ├── logger.py
│   ├── ocr_engine.py
│   └── config_reader.py
│
├── screenshots
│
├── logs
│
├── reports
│
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Framework Architecture

```
                Test Cases
                     │
                     ▼
             Page Objects
                     │
                     ▼
               Base Page
                     │
     ┌───────────────┼───────────────┐
     ▼               ▼               ▼
 Browser         OCR Engine       Logger
                     │
                     ▼
                 EasyOCR
```

---

# Workflow

```
Start
   │
   ▼
Launch Browser
   │
   ▼
Open Login Page
   │
   ▼
Enter Credentials
   │
   ▼
Capture CAPTCHA
   │
   ▼
EasyOCR Reads Image
   │
   ▼
Enter CAPTCHA
   │
   ▼
Login
   │
   ▼
Dashboard
   │
   ▼
Handle Welcome Popup
   │
   ▼
Navigate Reports
   │
   ▼
Download Excel
   │
   ▼
Logout
```

---

# Design Pattern

The framework follows **Page Object Model (POM).**

Responsibilities:

* Test files contain only business flow.
* Page classes contain page actions.
* BasePage contains reusable methods.

Example:

```
test_login.py

↓

login_page.py

↓

dashboard_page.py

↓

base_page.py

↓

Playwright API
```

---

# BasePage

All common browser actions are centralized inside `BasePage`.

Methods include:

* wait_page_ready()
* wait_visible()
* wait_hidden()
* click()
* type()
* enter_date()
* select_dropdown()
* capture_element()
* save_page_as_pdf()
* verify_file_exists()

Advantages:

* No duplicate code
* Easy maintenance
* Consistent interaction across pages

---

# CAPTCHA Handling

The portal uses image CAPTCHA.

Workflow:

```
CAPTCHA Image

↓

Capture Screenshot

↓

EasyOCR

↓

Extract Text

↓

Fill CAPTCHA

↓

Login
```

Implementation:

* Element Screenshot
* EasyOCR Processing
* Automatic Text Entry

---

# Welcome Popup Handling

The dashboard displays a Driver.js guided tour.

Instead of deleting DOM elements or forcing page reloads, the framework:

1. Detects popup.
2. Waits for visibility.
3. Closes gracefully.
4. Waits until popup disappears.
5. Continues execution.

Benefits:

* Stable automation
* No scrolling issues
* No DOM manipulation

---

# Download Handling

Playwright's download event is used.

Workflow:

```
Click Export

↓

expect_download()

↓

Download Object

↓

save_as()

↓

Local Folder
```

This ensures reports are saved to the configured directory.

---

# PDF Generation

The framework also supports PDF generation.

Workflow:

```
Search Request

↓

Open Print Window

↓

Capture New Page

↓

Save as PDF
```

---

# Logging

A centralized logger records:

* Test Start
* Login
* Navigation
* OCR Result
* Downloads
* PDF Generation
* Logout
* Errors

Both console and file logging are supported.

---

# Configuration

Sensitive information is stored outside the source code.

Example:

```
config.json
```

```json
{
  "url": "...",
  "username": "...",
  "password": "...",
  "download_path": "..."
}
```

Do **not** commit this file.

Commit:

```
config.template.json
```

instead.

---

# Installation

Clone repository

```
git clone <repository-url>
```

Create virtual environment

```
python -m venv myvenv
```

Activate

PowerShell

```
.\myvenv\Scripts\Activate.ps1
```

Install dependencies

```
pip install -r requirements.txt
```

Install Playwright

```
playwright install
```

---

# Running Tests

Run all tests

```
python -m pytest -v
```

Run login

```
python -m pytest tests/test_login.py::test_login -v
```

Run print

```
python -m pytest tests/test_print_boe.py::test_print_boe -v
```

Collect tests

```
python -m pytest --collect-only
```

---

# Common Issues

## Play Button Missing

Possible causes:

* Wrong interpreter
* Pytest discovery failure
* Invalid pytest.ini
* Missing dependencies

Solutions:

* Select correct interpreter.
* Reload VS Code.
* Configure tests.
* Verify:

```
python -m pytest --collect-only
```

---

## ModuleNotFoundError

Example:

```
No module named cv2
```

Install:

```
pip install opencv-python
```

Verify:

```
python -c "import cv2"
```

---

## Wrong Interpreter

Check

```
python -c "import sys; print(sys.executable)"
```

Always execute tests using

```
python -m pytest
```

instead of

```
pytest
```

This guarantees the current virtual environment is used.

---

# Git Ignore

The following are intentionally excluded:

* config.json
* myvenv
* logs
* screenshots
* downloads
* PDFs
* Excel reports
* **pycache**

---

# Future Enhancements

* Parallel execution
* Cross Browser Suite
* Allure Reports
* CI/CD Pipeline
* Docker Support
* Retry Mechanism
* Database Validation
* API Integration
* Email Reporting

---

# Best Practices Followed

* Page Object Model
* Reusable Components
* Centralized Logging
* Config Driven Framework
* Separation of Concerns
* Clean Code Principles
* Explicit Waits
* Exception Handling
* Modular Design

---

# Author

**Rajesh Gotur**

AI Automation Engineer Intern

Python • Playwright • Pytest • EasyOCR • Automation Framework Development

---
