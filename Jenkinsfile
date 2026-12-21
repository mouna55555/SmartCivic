
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Smart Civic source code checked out from GitHub'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }
    }
}
