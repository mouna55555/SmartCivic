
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

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASSWORD'
                )]) {
                    bat '''
                        @echo off
                        echo %DOCKER_PASSWORD% | docker login -u %DOCKER_USER% --password-stdin
                        if errorlevel 1 exit /b 1

                        docker push %DOCKER_IMAGE%:%IMAGE_TAG%
                        if errorlevel 1 exit /b 1

                        docker push %DOCKER_IMAGE%:latest
                        if errorlevel 1 exit /b 1

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                bat '''
                    docker container inspect smartcivic-jenkins >nul 2>&1
                    if not errorlevel 1 docker rm -f smartcivic-jenkins
                    if errorlevel 1 exit /b 1

                    docker run -d --name smartcivic-jenkins -p 5001:5000 %DOCKER_IMAGE%:%IMAGE_TAG%
                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }
}
