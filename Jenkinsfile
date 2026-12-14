pipeline {
    agent any

    environment {
        AWS_REGION = 'us-east-1'
        AWS_ACCOUNT_ID = 'REPLACE_WITH_ACCOUNT_ID'
        ECR_REPOSITORY = 'training-app'
        ECR_REGISTRY = 'REPLACE_WITH_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com'
        IMAGE_TAG = "${BUILD_NUMBER}"
        ECS_CLUSTER = 'training-cluster'
        ECS_SERVICE = 'training-service'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build & Test') {
            steps {
                sh '''
                    python3 -m pip install -r requirements.txt
                    python3 -c 'import os; os.environ["TRAINING_DAY"]="ci"; from app import app; client=app.test_client(); home=client.get("/"); health=client.get("/health"); assert home.status_code==200; assert "TRAINING_DAY: ci" in home.get_data(as_text=True); assert health.status_code==200; assert health.get_json()=={"status":"ok"}; print("Flask smoke checks passed")'
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t "$ECR_REPOSITORY:$IMAGE_TAG" .'
            }
        }

        stage('Push to ECR') {
            steps {
                sh '''
                    docker tag "$ECR_REPOSITORY:$IMAGE_TAG" "$ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG"
                    aws ecr get-login-password --region "$AWS_REGION" |
                        docker login --username AWS --password-stdin "$ECR_REGISTRY"
                    docker push "$ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG"
                '''
            }
        }

        stage('Deploy to ECS') {
            steps {
                sh 'aws ecs update-service --cluster "$ECS_CLUSTER" --service "$ECS_SERVICE" --force-new-deployment --region "$AWS_REGION"'
            }
        }
    }
}
