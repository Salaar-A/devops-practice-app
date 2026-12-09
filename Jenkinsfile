pipeline {
  agent any

  environment {
    IMAGE      = 'allagaddamanikanteswara/run-app'
    KUBECONFIG = '/etc/rancher/k3s/k3s.yaml'
  }

  stages {
    stage('Build') {
      steps {
        sh 'docker build -t $IMAGE:$BUILD_NUMBER .'
      }
    }

    stage('Push') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub',
                         usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
          sh 'echo $DH_PASS | docker login -u $DH_USER --password-stdin'
          sh 'docker push $IMAGE:$BUILD_NUMBER'
        }
      }
    }

    stage('Deploy') {
      steps {
	//Default Env
        sh 'kubectl apply -f k8s/'
        sh 'kubectl set image deployment/run-app run-app=$IMAGE:$BUILD_NUMBER'
        sh 'kubectl rollout status deployment/run-app'

	//Dev env
	sh 'kubectl apply -f k8s-dev/'
	sh 'kubectl set image deployment/run-app run-app=$IMAGE:$BUILD_NUMBER -n dev'
	sh 'kubectl rollout status deployment/run-app -n dev'
      }
    }
  }
  post {
    always {
      sh 'docker rmi $IMAGE:$BUILD_NUMBER || true'
    }
  }
}
