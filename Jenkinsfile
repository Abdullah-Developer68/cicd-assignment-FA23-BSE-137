// CI/CD pipeline for Lab Assignment 3 (Abdullah, FA23-BSE-137)
// Checkout -> Package (docker build) -> Start Staging -> Test (Selenium Docker agent) -> Deploy
// Deploy only runs when every Selenium test passes.
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    environment {
        SITE_IMAGE  = "cicd-site:${env.BUILD_NUMBER}"
        TEST_IMAGE  = "cicd-test-agent:${env.BUILD_NUMBER}"
        NETWORK     = 'cicd-net'
        STAGING     = 'staging-site'
        LIVE        = 'live-site'
        TEST_AGENT  = "selenium-agent-${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --pretty=format:"Commit %h: %s (%an)"'
            }
        }

        stage('Package') {
            steps {
                sh 'docker build -t "$SITE_IMAGE" .'
                sh 'docker build -t "$TEST_IMAGE" tests'
            }
        }

        stage('Start Staging') {
            steps {
                sh '''
                    docker network inspect "$NETWORK" >/dev/null 2>&1 || docker network create "$NETWORK"
                    docker rm -f "$STAGING" >/dev/null 2>&1 || true
                    docker run -d --name "$STAGING" --network "$NETWORK" -p 8081:80 "$SITE_IMAGE"
                    for i in $(seq 1 30); do
                        docker exec "$STAGING" wget -q -O /dev/null http://localhost/ && break
                        sleep 1
                    done
                    echo "Staging is up on port 8081"
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker rm -f "$TEST_AGENT" >/dev/null 2>&1 || true
                    docker run --name "$TEST_AGENT" --network "$NETWORK" --shm-size=1g \
                        -e BASE_URL="http://$STAGING" "$TEST_IMAGE"
                '''
            }
            post {
                always {
                    sh '''
                        rm -rf test-reports
                        docker cp "$TEST_AGENT":/tests/reports test-reports || true
                        docker rm -f "$TEST_AGENT" >/dev/null 2>&1 || true
                    '''
                    junit allowEmptyResults: true, testResults: 'test-reports/junit.xml'
                    archiveArtifacts artifacts: 'test-reports/**', allowEmptyArchive: true
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f "$LIVE" >/dev/null 2>&1 || true
                    docker run -d --name "$LIVE" --restart unless-stopped -p 80:80 "$SITE_IMAGE"
                    for i in $(seq 1 30); do
                        docker exec "$LIVE" wget -q -O /dev/null http://localhost/ && break
                        sleep 1
                    done
                    docker tag "$SITE_IMAGE" cicd-site:live
                    echo "Deployed $SITE_IMAGE to the live site on port 80"
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f "$STAGING" >/dev/null 2>&1 || true'
        }
        success {
            echo 'All Selenium tests passed. The live site was updated.'
        }
        failure {
            echo 'Pipeline failed. Deploy was skipped, so the live site was not changed.'
        }
    }
}
