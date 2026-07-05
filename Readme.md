# 🚀 DevSecOps GitOps EKS Project

Complete End-to-End DevSecOps Project with Jenkins CI/CD, Docker, SonarQube, OWASP Dependency Check, Trivy, Kubernetes (EKS), and ArgoCD GitOps deployment.

---

# 📌 Project Overview

This project demonstrates how to build and deploy a full-stack **E-Commerce Web Application** using DevSecOps and GitOps practices.

### Frontend

* HTML
* CSS
* Nginx

### Backend

* Python Flask

### Containerization

* Docker
* Docker Compose

### CI Tools

* Jenkins
* SonarQube
* OWASP Dependency Check
* Trivy
* DockerHub

### CD Tools

* Kubernetes (Amazon EKS)
* ArgoCD

---

# 🏗 Architecture

```
                    Developer
                        │
                        ▼
                  GitHub Repository
                        │
                        ▼
                  Jenkins CI Pipeline
                        │
      ┌─────────────────┼──────────────────┐
      ▼                 ▼                  ▼
 SonarQube      OWASP Dependency Check    Trivy
      │                 │                  │
      └─────────────────┼──────────────────┘
                        ▼
                 Docker Image Build
                        │
                        ▼
                  Trivy Image Scan
                        │
                        ▼
                 Push Images DockerHub
                        │
                        ▼
                Trigger CD Pipeline
                        │
                        ▼
            Update Kubernetes Manifests
                        │
                        ▼
                Trivy Kubernetes Scan
                        │
                        ▼
                  Push Changes GitHub
                        │
                        ▼
                     ArgoCD
                        │
                        ▼
                  AWS EKS Cluster
```

---

# 📂 Project Structure

```
devsecops-gitops-eks-project/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── nginx.conf
│   └── Dockerfile
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
│
├── Jenkins/
│   ├── Jenkinsfile-CI
│   └── Jenkinsfile-CD
│
├── k8s/
│   ├── namespace.yaml
│   ├── frontend-deployment.yaml
│   ├── frontend-service.yaml
│   ├── backend-deployment.yaml
│   ├── backend-service.yaml
│   └── ingress.yaml
│
├── argocd/
│   └── application.yaml
│
└── README.md
```

---

# ⚙ Features

✔ Full Stack E-Commerce Application

✔ Dockerized Frontend and Backend

✔ Docker Compose Setup

✔ Jenkins CI/CD

✔ SonarQube Static Analysis

✔ OWASP Dependency Scan

✔ Trivy Filesystem Scan

✔ Trivy Docker Image Scan

✔ Trivy Kubernetes Manifest Scan

✔ DockerHub Integration

✔ Kubernetes Deployment on AWS EKS

✔ GitOps with ArgoCD

✔ Automatic Image Updates

---

# 🐳 Docker Compose

Services:

* Frontend
* Backend

Uses:

* depends_on
* common network
* persistent volumes

Start Application

```bash
docker compose up -d
```

Stop Application

```bash
docker compose down
```

---

# 🔍 CI Pipeline Stages

## 1. Git Checkout

```groovy
checkout scm
```

---

## 2. SonarQube Scan

```bash
sonar-scanner
```

---

## 3. OWASP Dependency Check

```bash
dependency-check --scan .
```

---

## 4. Trivy Filesystem Scan

```bash
trivy fs .
```

---

## 5. Build Docker Images

```bash
docker build -t kana619373/frontend:${BUILD_NUMBER} frontend/

docker build -t kana619373/backend:${BUILD_NUMBER} backend/
```

---

## 6. Trivy Image Scan

```bash
trivy image kana619373/frontend:${BUILD_NUMBER}

trivy image kana619373/backend:${BUILD_NUMBER}
```

---

## 7. Push Docker Images

```bash
docker push kana619373/frontend:${BUILD_NUMBER}

docker push kana619373/backend:${BUILD_NUMBER}
```

---

## 8. Trigger CD Pipeline

```groovy
post{
success{
build job:'CD-PIPELINE'
}
}
```

---

# 🚀 CD Pipeline Stages

## Update Kubernetes Manifest

```bash
sed -i 's|image:.*|image: dockerhub/backend:${BUILD_NUMBER}|g' k8s/backend-deployment.yaml

sed -i 's|image:.*|image: dockerhub/frontend:${BUILD_NUMBER}|g' k8s/frontend-deployment.yaml
```

---

## Trivy Kubernetes Scan

```bash
trivy config k8s/
```

---

## Push Updated Manifest

```bash
git add .

git commit -m "update image ${BUILD_NUMBER}"

git push origin main
```

---

# ☸ Kubernetes Components

### Namespace

```yaml
namespace.yaml
```

### Frontend

* Deployment
* Service

### Backend

* Deployment
* Service

### Ingress

```yaml
ingress.yaml
```

---

# 🔄 GitOps Workflow

```
GitHub Commit
      │
      ▼
   ArgoCD
      │
      ▼
AWS EKS Cluster
```

ArgoCD watches the repository continuously and synchronizes changes automatically to EKS.

---

# 📦 ArgoCD Namespace

ArgoCD runs in:

```
argocd
```

Application runs inside:

```
ecommerce
```

Namespaces are isolated.

---

# ☁ AWS Services Used

* Amazon EKS
* EC2
* IAM
* VPC
* Security Groups


---

# 🔒 Security Tools

| Tool                   | Purpose                      |
| ---------------------- | ---------------------------- |
| SonarQube              | Static Code Analysis         |
| OWASP Dependency Check | Dependency Vulnerabilities   |
| Trivy FS Scan          | Filesystem Scan              |
| Trivy Image Scan       | Docker Image Vulnerabilities |
| Trivy Config Scan      | Kubernetes Manifest Scan     |

---

# 🛠 CI Pipeline Flow

```
GitHub
   │
   ▼
Jenkins
   │
   ▼
SonarQube
   │
   ▼
OWASP Dependency Check
   │
   ▼
Trivy FS Scan
   │
   ▼
Docker Build
   │
   ▼
Trivy Image Scan
   │
   ▼
DockerHub
   │
   ▼
Trigger CD Pipeline
```

---

# ☸ CD Pipeline Flow

```
Update YAML
      │
      ▼
Trivy Config Scan
      │
      ▼
Git Push
      │
      ▼
ArgoCD
      │
      ▼
AWS EKS

            --------------- Author-----------------

### Saksham Dasaniya

DevOps Engineer | AWS | Kubernetes | Docker | Jenkins | Terraform | GitOps | DevSecOps