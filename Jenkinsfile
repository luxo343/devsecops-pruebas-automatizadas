pipeline {
  agent any
  stages {
    stage('Build') {
      steps { sh 'python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt' }
    }
    stage('Test') {
      steps { sh '. venv/bin/activate && python -m pytest -v' }
    }
    stage('Deploy') {
      steps {
        sh '''
          docker build -t flask-app-test:latest .
          docker rm -f app-test || true
          docker run -d --name app-test --network devsecops-net -p 5000:5000 flask-app-test:latest
        '''
      }
    }
  }
}
