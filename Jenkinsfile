pipeline {
    agent {
        label 'docker-agent-python'
    }
    triggers {
        // pollSCM('H/5 * * * *')
        githubPush()
    }
    stages {
        stage('Build') {
            steps {
                dir('my_app') {
                    sh 'pip install -r requirements.txt'
                }
            }
        }
        stage('Test') {
            steps {
                dir('my_app') {
                    sh '''
                        python3 hello.py
                        python3 hello.py --name=Brad
                    '''
                }
            }
        }
        stage('Deliver') {
            steps {
                echo "Build #${env.BUILD_ID} verified and ready for registry push!"
            }
        }
    }
}
