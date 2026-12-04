pipeline {
    agent any

    environment {
        SCANNER_HOME = tool 'sonar-scanner'
    }

    stages {
        stage('Build') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    python -m pytest -v
                '''
            }
        }

        stage('Analyze') {
            steps {
                withSonarQubeEnv('sonarqube') {
                    sh '''
                        $SCANNER_HOME/bin/sonar-scanner \
                            -Dsonar.projectKey=devsecops-flask \
                            -Dsonar.projectName=devsecops-flask \
                            -Dsonar.sources=. \
                            -Dsonar.exclusions=venv/**,tests/** \
                            -Dsonar.scm.disabled=true
                    '''
                }
            }
        }

        stage('Security Test - Dependency-Check') {
            steps {
                withCredentials([string(credentialsId: 'nvd-api-key', variable: 'NVD_KEY')]) {
                    dependencyCheck(
                        additionalArguments: '--scan requirements.txt --scan venv/lib --format HTML --format XML --enableExperimental --data /var/jenkins_home/odc-data --nvdApiKey ${NVD_KEY}',
                        odcInstallation: 'dependency-check'
                    )
                }
                dependencyCheckPublisher pattern: 'dependency-check-report.xml'
                archiveArtifacts artifacts: 'dependency-check-report.html', allowEmptyArchive: true
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker network create devsecops-net || true
                    docker build -t flask-app-test:latest .
                    docker rm -f app-test || true
                    docker run -d --name app-test --network devsecops-net -p 5000:5000 flask-app-test:latest
                '''
            }
        }

        stage('Security Test - ZAP') {
            steps {
                sh '''
                    sleep 5
                    docker rm -f zap-scan || true
                    docker run -d --name zap-scan --network devsecops-net \
                        ghcr.io/zaproxy/zaproxy:stable \
                        zap-baseline.py -t "http://app-test:5000/hello?name=TEST" -r /tmp/zap-report.html || true
                    docker wait zap-scan || true
                    docker cp zap-scan:/tmp/zap-report.html ./zap-report.html || true
                    docker rm -f zap-scan || true
                '''
                archiveArtifacts artifacts: 'zap-report.html', allowEmptyArchive: true
            }
        }
    }
}
