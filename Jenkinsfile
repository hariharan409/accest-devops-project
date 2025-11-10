
pipeline {
  agent any
  environment {
    DOCKERHUB_CREDENTIALS = credentials('dockerhub-creds')
    DOCKER_IMAGE = "your-dockerhub-username/aceest-fitness:${env.BUILD_NUMBER}"
  }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }
    stage('Unit Tests') {
      steps {
        sh 'pip install -r requirements.txt'
        sh 'pytest -q --junitxml=reports/junit.xml || true'
        junit 'reports/junit.xml'
      }
    }
    stage('SonarQube analysis') {
      steps {
        withSonarQubeEnv('SonarQube') {
          sh 'sonar-scanner -Dsonar.projectKey=aceest -Dsonar.sources=app'
        }
      }
    }
    stage('Build Docker') {
      steps {
        sh 'docker build -t ${DOCKER_IMAGE} .'
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKERHUB_USER', passwordVariable: 'DOCKERHUB_PASS')]) {
          sh 'echo $DOCKERHUB_PASS | docker login -u $DOCKERHUB_USER --password-stdin'
        }
        sh 'docker push ${DOCKER_IMAGE}'
      }
    }
    stage('Deploy to Kubernetes') {
      steps {
        sh 'kubectl apply -f k8s/'
      }
    }
  }
  post {
    failure {
      echo "Build failed"
    }
  }
}
