# Jenkins Assignment Submission Portal

## 1. Project Overview

The Jenkins Assignment Submission Portal is a Flask-based web application developed as part of the DevOps Assignment (CSC418).

The application allows students to submit their assignments by providing their name, registration number, assignment title, and assignment URL.

The project uses GitHub for source code management and Jenkins for Continuous Integration (CI). Jenkins runs automated tests on a separate Agent and generates a JSON test report after every build.

The pipeline also sends the generated report to a local Flask receiver application.

## 2. Project Objectives

The main objectives of this project are:

- Develop a working Flask-based assignment submission portal.
- Store and display student assignment submissions.
- Validate user input and reject invalid submissions.
- Maintain project source code in a GitHub repository.
- Configure Jenkins Controller and Agent in separate Docker containers.
- Execute automated tests through a Jenkins pipeline.
- Generate and archive test reports.
- Send test reports to a local receiver application.
- Demonstrate successful and failed builds by introducing and fixing a deliberate defect.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application and automation scripts |
| Flask | Web application and report receiver |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code repository |
| Jenkins | Continuous Integration |
| Docker | Running Jenkins Controller and Agent |
| JSON | Storing generated test reports |
| JUnit XML | Test result reporting |

## 4. Project Structure

The repository contains the following files and folders:

```text
portal/
│
├── app.py
├── tests/
│   └── test_app.py
├── Jenkinsfile
├── ci/
│   ├── generate_report.py
│   └── send_report.py
├── receiver.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Description of Important Files

- **app.py:** Contains the Flask application, submission form, input validation, and submission handling.
- **tests/test_app.py:** Contains automated test cases for valid and invalid submissions.
- **Jenkinsfile:** Defines the Jenkins pipeline and its seven stages.
- **ci/generate_report.py:** Reads JUnit test results and generates a JSON report.
- **ci/send_report.py:** Sends the generated JSON report to the receiver application.
- **receiver.py:** Receives and displays reports sent by the Jenkins pipeline.
- **requirements.txt:** Contains the Python dependencies required by the project.
- **README.md:** Provides project information and setup instructions.
- **.gitignore:** Specifies files and folders that should not be committed to GitHub.

## 5. Prerequisites

The following software is required:

1. Python installed on the system.
2. Git installed on the system.
3. Docker Desktop installed and running.
4. Jenkins Controller and Agent configured.
5. A web browser.
6. VS Code or another code editor.

## 6. Running the Flask Application

Follow these steps to run the application locally.

### Step 1: Open the Project Folder

Open the project folder in VS Code or a terminal.

### Step 2: Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### Step 3: Start the Application

Run:

```bash
python app.py
```

Open the application in a web browser:

```text
http://127.0.0.1:5000
```

The portal displays a form where students can enter their assignment information.

### Step 4: Test the Application

Submit valid information through the form.

The application validates the submitted data and displays the submission if the information is valid.

## 7. Running Automated Tests

The project uses Pytest to verify application functionality.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the tests:

```bash
pytest -v
```

To generate a JUnit XML test report, run:

```bash
pytest --junitxml=junit.xml
```

### Test Cases

The project includes the following three test cases:

1. **Valid Submission:** Verifies that a valid assignment submission is accepted and saved.
