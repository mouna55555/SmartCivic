
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\ADMIN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
        DOCKER_IMAGE = 'mouna55555/smartcivic-app'
        IMAGE_TAG = "build-${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Smart Civic source code checked out from GitHub'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %DOCKER_IMAGE%:%IMAGE_TAG% .'
                bat 'docker tag %DOCKER_IMAGE%:%IMAGE_TAG% %DOCKER_IMAGE%:latest'
            }
        }

        stage('Trivy Security Scan') {
            steps {
                bat 'trivy image --format table --scanners vuln --severity CRITICAL,HIGH %DOCKER_IMAGE%:%IMAGE_TAG%'
            }
        }
    }
}
