
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('1. Clonacion del repositorio') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/AriMo05/calculadora-ci-cd.git'
            }
        }

        stage('2. Instalacion de dependencias') {
            steps {
                bat 'python -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('3. Ejecucion de pruebas basicas') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest -v'
            }
        }

        stage('4. Construccion del proyecto') {
            steps {
                bat '.venv\\Scripts\\python.exe -m build'
                archiveArtifacts artifacts: 'dist/*', fingerprint: true
            }
        }

        stage('5. Simulacion de despliegue') {
            steps {
                echo 'Despliegue realizado correctamente en ambiente de pruebas'
            }
        }
    }

    post {
        success {
            echo 'Pipeline ejecutado exitosamente'
        }
        failure {
            echo 'Error durante la ejecucion del pipeline'
        }
    }
}
