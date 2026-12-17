pipeline {
    agent { label 'fa23-bse-015-linux' }

    environment {
        RECEIVER_URL = 'http://host.docker.internal:5001/report'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Check') {
            steps {
                echo "Job name    : ${env.JOB_NAME}"
                echo "Build number: ${env.BUILD_NUMBER}"
                echo "Agent name  : ${env.NODE_NAME}"
                sh 'hostname && whoami && pwd'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv && .venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh '.venv/bin/python -m pytest --junitxml=junit.xml'
                }
            }
        }

        stage('Generate Report') {
            steps {
                sh 'python3 ci/generate_report.py'
            }
        }

        stage('Archive Artifacts') {
            steps {
                junit allowEmptyResults: true, testResults: 'junit.xml'
                archiveArtifacts artifacts: 'junit.xml, test-report.json', allowEmptyArchive: true
            }
        }

        stage('Send Report') {
            steps {
                sh 'python3 ci/send_report.py'
            }
        }
    }
}