# DevOps-GitOps - Flask API Deployment on Kubernetes

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![ArgoCD](https://img.shields.io/badge/ArgoCD-EF7B4D?style=for-the-badge&logo=argo&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

A complete, automated DevOps pipeline to deploy a Python Flask API on Kubernetes using a GitOps approach.

## Architecture & CI/CD Flow

```mermaid
flowchart TD
    Dev[👨‍💻 Developer] -->|git push| Repo[(GitHub Repository)]
    Repo -->|Triggers| GHA[⚙️ GitHub Actions]
    
    subgraph CI [Continuous Integration]
        GHA --> Test[🧪 Pytest Tests]
        Test --> Build[🐳 Docker Build]
        Build --> Push[📦 Push to GHCR]
        Push --> Tag[🏷️ Update Kustomize Tag]
    end
    
    Tag -->|GitOps Commit| Repo
    
    subgraph CD [GitOps Continuous Deployment]
        Argo[🐙 ArgoCD] -.->|Watches & Syncs| Repo
        Argo -->|Deploys| K8s[☸️ Kubernetes kind]
    end
    
    subgraph Cluster [Namespace: dev]
        K8s --> Ingress[🌐 Ingress / Service]
        Ingress --> Flask[🐍 Flask API]
        Flask --> DB[(🐘 PostgreSQL)]
    end
```

## Tech Stack

| Category | Tools |
| :--- | :--- |
| **Backend & Testing** | Python 3.13, Flask, Waitress, Pytest, PostgreSQL |
| **Containerization** | Docker, GitHub Container Registry (GHCR) |
| **CI/CD & GitOps** | GitHub Actions, ArgoCD, Kustomize |
| **Infrastructure** | Kubernetes (kind), Terraform |

## Project Structure

```text
DEVOPS-GITOPS/
├── .github/workflows/ci.yml   # CI/CD Pipeline
├── app/                       # Flask API source code
├── argocd/shop-dev.yaml       # ArgoCD Application configuration
├── k8s/                       # Kubernetes manifests (base & overlays/dev)
├── terraform/                 # Infrastructure as Code
├── tests/                     # Pytest unit tests
├── Dockerfile                 # Application image build
└── test-kind.sh               # Local automation script
```

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Application info and version |
| `GET` | `/healthz` | API health check (Liveness) |
| `GET` | `/readyz` | PostgreSQL availability check (Readiness) |
| `GET` | `/api/products` | Retrieve product list |
| `GET` | `/api/fail` | Simulate an HTTP 500 error |

## Quick Start

### Prerequisites
`Python 3.13+` · `Docker` · `Git` · `kubectl` · `kind`

### 1. Local Execution (Docker)

```bash
# Clone the repository
git clone https://github.com/MohcineTor/devops-gitops.git
cd devops-gitops

# Run tests
python3 -m venv venv && source venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -v

# Build and run the container
docker build -t shop-api:local .
docker run -d --name shop-api -p 8080:8080 -e APP_VERSION=local shop-api:local

# Test the endpoint
curl http://localhost:8080/healthz
```

### 2. Kubernetes Deployment (kind)

Run the entire local environment automatically using those dedicated commands:

```bash
kind create cluster --name kind
docker build -t shop-api:local .
kind load docker-image shop-api:local --name kind
kubectl apply -k k8s/overlays/dev
```

## CI/CD & GitOps Workflow

1. **Continuous Integration (GitHub Actions)**: On every `push` to `main`, the pipeline runs Pytest tests, builds the Docker image, pushes it to **GHCR** tagged with the commit SHA, and updates the image tag in `k8s/overlays/dev`.

2. **Continuous Deployment (ArgoCD)**: ArgoCD monitors `k8s/overlays/dev` on the `main` branch and automatically syncs changes to the `dev` namespace (`prune: true` and `selfHeal: true`).

## Useful Commands (Debugging)

```bash
kubectl get all -n dev                        # Check resource status
kubectl logs deployment/dev-shop -n dev       # View application logs
kubectl get applications -n argocd            # Check ArgoCD sync status
```

## Security & Best Practices

* Container runs as a **non-root** user.
* Configuration and sensitive data managed via **ConfigMaps** and **Secrets**.
* CPU/Memory limits and **Probes** (`healthz` / `readyz`) configured.
* Strict image traceability using the **commit SHA**.

## Learning Objectives

This project provides hands-on practice with the following skills:
* Developing a Python API.
* Writing automated tests.
* Building and optimizing Docker images.
* Managing Kubernetes resources.
* Configuring Kustomize overlays.
* Creating CI/CD pipelines.
* Publishing images to a container registry.
* Implementing a GitOps architecture.
* Deploying and troubleshooting on Kubernetes.

## Author

Personal training project focused on practicing DevOps and GitOps technologies.

**Technologies:** `Python` · `Flask` · `Docker` · `Kubernetes` · `GitHub Actions` · `GHCR` · `Kustomize` · `ArgoCD` · `PostgreSQL` · `Terraform`