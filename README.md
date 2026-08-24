
# 🚀 Python FastAPI CI/CD with GitHub Actions & Kubernetes

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Automation-2088FF?logo=githubactions&logoColor=white)
![Docker Hub](https://img.shields.io/badge/Docker%20Hub-Registry-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Deployment-326CE5?logo=kubernetes&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-Automated-success)

> **Modern, automated, and production-oriented CI/CD pipeline for deploying a containerized Python FastAPI application to Kubernetes.**

---

### ⚡ Architecture

```text
Code → GitHub → GitHub Actions → Build → Test
                                      ↓
                                 Docker Image
                                      ↓
                                  Docker Hub
                                      ↓
                              Kubernetes Deployment
                                      ↓
                              🚀 FastAPI Application

```
---

## 📌 Project Overview

This project demonstrates how to automate the deployment of a Python web application using a modern CI/CD pipeline.

The application is developed using **FastAPI** and is:

* Built using Python
* Containerized using Docker
* Stored in Docker Hub
* Automatically built and tested using GitHub Actions
* Automatically deployed to Kubernetes
* Exposed through a Kubernetes Service
* Verified using Kubernetes health checks

---

## 🛠️ Technology Stack

| Technology     | Purpose                            |
| -------------- | ---------------------------------- |
| Python 3.12    | Application runtime                |
| FastAPI        | Web framework                      |
| Uvicorn        | ASGI server                        |
| Jinja2         | HTML template rendering            |
| Git            | Version control                    |
| GitHub         | Source code management             |
| GitHub Actions | CI/CD automation                   |
| Docker         | Containerization                   |
| Docker Hub     | Container registry                 |
| Kubernetes     | Container orchestration            |
| kubectl        | Kubernetes CLI                     |
| Linux          | Application and runner environment |

---

# 📂 Project Structure

```text
Python-k8s-app/
│
├── app/
│   ├── main.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       └── style.css
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

---

# ⚙️ Application Features

The FastAPI application provides:

### Home Page

```text
GET /
```

Displays the modern Python application interface.

### Health Check

```text
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "application": "Modern Python Application",
  "version": "1.0.0"
}
```

### Application Information

```text
GET /api/info
```

Returns application and DevOps technology information.

### API Documentation

FastAPI automatically provides:

```text
/docs
```

and:

```text
/redoc
```

---

# 🔧 Prerequisites

Before starting, make sure the following are available:

* GitHub account
* GitHub repository
* Docker Hub account
* Linux machine or Ubuntu EC2 instance
* Python 3.12
* Docker
* kubectl
* Kubernetes cluster
* Git
* Internet connectivity

---

# 🐍 Python Installation

## Update System

```bash
sudo apt update
```

```bash
sudo apt upgrade -y
```

## Check Python

```bash
python3 --version
```

Expected:

```text
Python 3.12.x
```

## Install Python

If Python is not installed:

```bash
sudo apt install python3 python3-pip python3-venv -y
```

Verify:

```bash
python3 --version
```

```bash
pip3 --version
```

---

# 🐳 Docker Installation

## Install Docker

```bash
sudo apt update
```

```bash
sudo apt install docker.io -y
```

Enable Docker:

```bash
sudo systemctl enable docker
```

Start Docker:

```bash
sudo systemctl start docker
```

Check Docker:

```bash
sudo systemctl status docker
```

Verify installation:

```bash
docker --version
```

---

# 👤 Docker User Permission

Add the current user to the Docker group:

```bash
sudo usermod -aG docker $USER
```

Apply the group change:

```bash
newgrp docker
```

Verify:

```bash
docker ps
```

Docker should work without:

```bash
sudo docker
```

---

# ☸️ Kubernetes Installation

This project can be deployed to:

* Minikube
* kubeadm cluster
* Kubernetes on EC2
* Docker Desktop Kubernetes
* Any available Kubernetes cluster

Verify kubectl:

```bash
kubectl version --client
```

Check Kubernetes cluster:

```bash
kubectl get nodes
```

Expected:

```text
NAME            STATUS   ROLES           AGE
control-plane   Ready    control-plane   ...
worker-01       Ready    <none>          ...
```

---

# 🔑 kubectl Configuration

Verify the current Kubernetes context:

```bash
kubectl config current-context
```

Check cluster information:

```bash
kubectl cluster-info
```

Verify nodes:

```bash
kubectl get nodes -o wide
```

---

# 🐍 Create Python Virtual Environment

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Python-k8s-app.git
```

Move into the project:

```bash
cd Python-k8s-app
```

Create virtual environment:

```bash
python3 -m venv venv
```

Activate:

```bash
source venv/bin/activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

---

# 📦 Install Python Dependencies

Install dependencies:

```bash
pip install -r requirements.txt
```

Verify:

```bash
pip list
```

Expected packages include:

```text
fastapi
uvicorn
jinja2
```

---

# ▶️ Run Application Locally

Start the FastAPI application:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The application will start on:

```text
http://localhost:8000
```

For a remote server:

```text
http://SERVER-IP:8000
```

---

# 🔍 Application Verification

## Home Page

```text
http://localhost:8000
```

## Health Check

```text
http://localhost:8000/health
```

## API Information

```text
http://localhost:8000/api/info
```

## Swagger API Documentation

```text
http://localhost:8000/docs
```

## ReDoc

```text
http://localhost:8000/redoc
```

---

# 🐳 Docker Configuration

## Dockerfile

Create:

```text
Dockerfile
```

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

# 🏗️ Build Docker Image

Build the image:

```bash
docker build -t python-k8s-app:1.0 .
```

Verify:

```bash
docker images
```

Expected:

```text
python-k8s-app    1.0
```

---

# ▶️ Run Docker Container

Run the container:

```bash
docker run -d \
  --name python-k8s-app \
  -p 8000:8000 \
  python-k8s-app:1.0
```

Verify:

```bash
docker ps
```

Check application:

```text
http://localhost:8000
```

Check container logs:

```bash
docker logs python-k8s-app
```

Stop container:

```bash
docker stop python-k8s-app
```

Remove container:

```bash
docker rm python-k8s-app
```

---

# 🐙 GitHub Repository Setup

Create a GitHub repository:

```text
Python-k8s-app
```

Initialize Git:

```bash
git init
```

Configure Git:

```bash
git config --global user.name "YOUR_NAME"
```

```bash
git config --global user.email "YOUR_EMAIL"
```

Add remote repository:

```bash
git remote add origin https://github.com/YOUR_USERNAME/Python-k8s-app.git
```

Create main branch:

```bash
git branch -M main
```

---

# 📤 Push Application to GitHub

Add files:

```bash
git add .
```

Commit:

```bash
git commit -m "Initial Python FastAPI application"
```

Push:

```bash
git push -u origin main
```

---

# ⚙️ GitHub Actions

GitHub Actions is used to automate the CI/CD process directly from the GitHub repository.

The workflow performs:

```text
Git Push
   ↓
Checkout
   ↓
Python Setup
   ↓
Install Dependencies
   ↓
Build / Validate
   ↓
Test
   ↓
Docker Build
   ↓
Docker Push
   ↓
Kubernetes Deployment
```

---

# 📁 GitHub Actions Workflow

Create:

```text
.github/
└── workflows/
    └── deploy.yml
```

---

# 🔐 Configure GitHub Secrets

Navigate to:

```text
GitHub Repository
        ↓
Settings
        ↓
Secrets and variables
        ↓
Actions
        ↓
New repository secret
```

Create:

```text
DOCKERHUB_USERNAME
```

and:

```text
DOCKERHUB_TOKEN
```

Do not place credentials directly inside the workflow.

---

# 🚀 GitHub Actions Workflow

`deploy.yml`

```yaml
name: Python FastAPI CI/CD

on:
  push:
    branches:
      - main

  pull_request:
    branches:
      - main

jobs:

  build-and-test:

    name: Build and Test

    runs-on: ubuntu-latest

    steps:

      - name: Checkout source code
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Validate Python code
        run: |
          python -m compileall app

      - name: Test FastAPI application
        run: |
          python -c "from app.main import app; print('FastAPI application loaded successfully')"


  docker:

    name: Build and Push Docker Image

    needs: build-and-test

    runs-on: ubuntu-latest

    steps:

      - name: Checkout source code
        uses: actions/checkout@v4

      - name: Login to Docker Hub
        uses: docker/login-action@v3
        with:
          username: ${{ secrets.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Build Docker image
        run: |
          docker build \
            -t ${{ secrets.DOCKERHUB_USERNAME }}/python-k8s-app:latest \
            -t ${{ secrets.DOCKERHUB_USERNAME }}/python-k8s-app:${{ github.sha }} \
            .

      - name: Push latest image
        run: |
          docker push \
            ${{ secrets.DOCKERHUB_USERNAME }}/python-k8s-app:latest

      - name: Push versioned image
        run: |
          docker push \
            ${{ secrets.DOCKERHUB_USERNAME }}/python-k8s-app:${{ github.sha }}


  deploy:

    name: Deploy to Kubernetes

    needs: docker

    runs-on: self-hosted

    steps:

      - name: Checkout source code
        uses: actions/checkout@v4

      - name: Verify Kubernetes cluster
        run: |
          kubectl get nodes

      - name: Apply Kubernetes manifests
        run: |
          kubectl apply -f k8s/deployment.yaml
          kubectl apply -f k8s/service.yaml

      - name: Update application image
        run: |
          kubectl set image deployment/python-k8s-app \
            python-k8s-app=${{ secrets.DOCKERHUB_USERNAME }}/python-k8s-app:${{ github.sha }}

      - name: Wait for deployment
        run: |
          kubectl rollout status deployment/python-k8s-app

      - name: Verify Kubernetes resources
        run: |
          kubectl get pods
          kubectl get deployments
          kubectl get services
```

---

# 🏃 GitHub Actions Runner

The deployment job uses a **self-hosted runner** because the GitHub-hosted runner normally cannot directly access a private Kubernetes cluster.

Navigate to:

```text
GitHub Repository
        ↓
Settings
        ↓
Actions
        ↓
Runners
        ↓
New self-hosted runner
```

Select:

```text
Linux
x64
```

Follow the commands provided by GitHub.

---

# 👤 Self-Hosted Runner Permissions

The runner must be able to execute Docker and kubectl.

Add the runner user to Docker group:

```bash
sudo usermod -aG docker githubrunner
```

Apply the permission:

```bash
newgrp docker
```

Verify:

```bash
docker ps
```

Verify Kubernetes:

```bash
kubectl get nodes
```

The runner should be able to execute:

```bash
docker
```

and:

```bash
kubectl
```

without requiring `sudo`.

---

# ☸️ Kubernetes Configuration

Create the Kubernetes directory:

```bash
mkdir -p k8s
```

Project structure:

```text
k8s/
├── deployment.yaml
└── service.yaml
```

---

# 🚀 Kubernetes Deployment

Create:

```text
k8s/deployment.yaml
```

```yaml
apiVersion: apps/v1

kind: Deployment

metadata:
  name: python-k8s-app

spec:

  replicas: 2

  selector:
    matchLabels:
      app: python-k8s-app

  template:

    metadata:
      labels:
        app: python-k8s-app

    spec:

      containers:

        - name: python-k8s-app

          image: YOUR_DOCKERHUB_USERNAME/python-k8s-app:latest

          ports:
            - containerPort: 8000

          readinessProbe:
            httpGet:
              path: /health
              port: 8000

            initialDelaySeconds: 5
            periodSeconds: 10

          livenessProbe:
            httpGet:
              path: /health
              port: 8000

            initialDelaySeconds: 10
            periodSeconds: 20
```

Replace:

```text
YOUR_DOCKERHUB_USERNAME
```

with your Docker Hub username.

---

# 🌐 Kubernetes Service

Create:

```text
k8s/service.yaml
```

```yaml
apiVersion: v1

kind: Service

metadata:
  name: python-k8s-app

spec:

  type: NodePort

  selector:
    app: python-k8s-app

  ports:

    - port: 8000
      targetPort: 8000
      nodePort: 30080
```

---

# 🚀 Deploy to Kubernetes

Apply Deployment:

```bash
kubectl apply -f k8s/deployment.yaml
```

Apply Service:

```bash
kubectl apply -f k8s/service.yaml
```

---

# 🔍 Kubernetes Verification

## Check Nodes

```bash
kubectl get nodes
```

## Check Pods

```bash
kubectl get pods
```

## Check Deployments

```bash
kubectl get deployments
```

## Check Services

```bash
kubectl get services
```

## Check Rollout

```bash
kubectl rollout status deployment/python-k8s-app
```

## Check Pod Details

```bash
kubectl describe pods
```

## Check Application Logs

```bash
kubectl logs -l app=python-k8s-app
```

---

# 🌐 Access the Application

Get the Kubernetes node IP:

```bash
kubectl get nodes -o wide
```

Application:

```text
http://NODE-IP:30080
```

Health endpoint:

```text
http://NODE-IP:30080/health
```

API information:

```text
http://NODE-IP:30080/api/info
```

Swagger:

```text
http://NODE-IP:30080/docs
```

---

# 🔄 Complete CI/CD Execution

After making a code change:

```bash
git add .
```

```bash
git commit -m "Update application"
```

```bash
git push origin main
```

GitHub Actions automatically starts the pipeline:

```text
Git Push
    │
    ▼
GitHub Actions
    │
    ▼
Checkout
    │
    ▼
Python Setup
    │
    ▼
Install Dependencies
    │
    ▼
Build / Validate
    │
    ▼
Test
    │
    ▼
Docker Build
    │
    ▼
Docker Hub Push
    │
    ▼
Self-Hosted Runner
    │
    ▼
Kubernetes
    │
    ▼
Deployment Update
    │
    ▼
Rolling Update
    │
    ▼
Pods Running
    │
    ▼
Application Available
```

---

# 🔄 Kubernetes Rolling Update

GitHub Actions updates the image using:

```bash
kubectl set image deployment/python-k8s-app \
python-k8s-app=YOUR_DOCKERHUB_USERNAME/python-k8s-app:IMAGE_TAG
```

Check rollout:

```bash
kubectl rollout status deployment/python-k8s-app
```

Check Pods:

```bash
kubectl get pods -o wide
```

---

# 📊 Kubernetes Resource Verification

Run:

```bash
kubectl get all
```

Detailed deployment:

```bash
kubectl describe deployment python-k8s-app
```

Service details:

```bash
kubectl describe service python-k8s-app
```

Pod logs:

```bash
kubectl logs -l app=python-k8s-app
```

---

# 🧪 Application Verification

Check health:

```bash
curl http://NODE-IP:30080/health
```

Check API:

```bash
curl http://NODE-IP:30080/api/info
```

Expected health response:

```json
{
  "status": "healthy",
  "application": "Modern Python Application",
  "version": "1.0.0"
}
```

---

# 🔐 Security

Never commit sensitive information to GitHub.

Do not expose:

```text
GitHub Tokens
Docker Hub Tokens
AWS Access Keys
AWS Secret Keys
Kubernetes Credentials
Passwords
SSH Private Keys
Runner Tokens
```

Use GitHub Secrets:

```text
DOCKERHUB_USERNAME
DOCKERHUB_TOKEN
```

Never hard-code credentials:

```yaml
# ❌ Do not do this

password: mypassword123
```

Use:

```yaml
# ✅ Use GitHub Secrets

password: ${{ secrets.DOCKERHUB_TOKEN }}
```

---

# 🚫 Recommended .gitignore

Create `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo

# Virtual environment
venv/
.venv/

# Environment files
.env
.env.*

# IDE
.vscode/
.idea/

# OS
.DS_Store

# Logs
*.log

# Kubernetes sensitive files
kubeconfig
admin.conf

# Docker
*.tar
```

---

# 🧹 Cleanup

Delete Kubernetes resources:

```bash
kubectl delete -f k8s/
```

Delete Docker container:

```bash
docker rm -f python-k8s-app
```

Remove Docker image:

```bash
docker rmi python-k8s-app:1.0
```

---

# 🧠 GitHub Actions Concepts

| Concept  | Description                       |
| -------- | --------------------------------- |
| Workflow | Complete automation process       |
| Job      | Group of tasks                    |
| Step     | Individual task                   |
| Action   | Reusable automation component     |
| Runner   | Machine executing the job         |
| Trigger  | Event starting workflow           |
| Secret   | Secure sensitive value            |
| Variable | Non-sensitive configuration value |

---

# 🆚 Jenkins vs GitHub Actions

| Feature                | Jenkins                | GitHub Actions       |
| ---------------------- | ---------------------- | -------------------- |
| Platform               | Standalone             | GitHub integrated    |
| Configuration          | Jenkinsfile            | YAML                 |
| Agent                  | Jenkins Agent          | Runner               |
| Credentials            | Jenkins Credentials    | GitHub Secrets       |
| Plugins                | Jenkins Plugins        | GitHub Actions       |
| GitHub Integration     | Requires configuration | Native               |
| Server Management      | Required               | GitHub-hosted option |
| Kubernetes Integration | Supported              | Supported            |
| CI/CD                  | Yes                    | Yes                  |

---

# 📈 CI/CD Benefits

This project demonstrates:

* Automated source code checkout
* Automated dependency installation
* Automated application validation
* Automated testing
* Automated Docker image creation
* Automated Docker image publishing
* Automated Kubernetes deployment
* Kubernetes rolling updates
* Deployment verification
* Health monitoring
* Secure credential management

---

# 🎯 Final Workflow

```text
Developer
    │
    │ git push
    ▼
GitHub Repository
    │
    ▼
GitHub Actions
    │
    ├── Checkout
    │
    ├── Python Setup
    │
    ├── Install Dependencies
    │
    ├── Build
    │
    ├── Test
    │
    ├── Docker Build
    │
    └── Docker Push
             │
             ▼
        Docker Hub
             │
             ▼
     Self-Hosted Runner
             │
             ▼
        Kubernetes
             │
             ├── Deployment
             │
             ├── Pods
             │
             └── Service
             │
             ▼
      Python FastAPI App
```

---

# 🏁 Outcome

Successfully implemented an automated **Python FastAPI → GitHub Actions → Docker Hub → Kubernetes CI/CD pipeline** with build, test, containerization, deployment, and verification.

