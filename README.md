# Deploying a Machine Learning Web App on a Kubernetes Cluster

In today’s era of cloud computing and AI-driven solutions, deploying secure and scalable machine learning applications is more important than ever. This project demonstrates an end-to-end workflow for **building, containerizing, and deploying a forecasting web application** using **Docker and Kubernetes**.

The system is designed to handle **up to 50,000 users**, with **5,000 concurrent requests**, and includes **automated scaling**, **stress testing**, and **security assessments** using modern best practices.

---

## 🚀 Project Overview

### 🔧 Key Features
- **Offline ML Model Training** using Python.
- **Containerization** with Docker for portability and consistency.
- **Kubernetes Cluster Deployment** using a multi-node local setup via [kind](https://kind.sigs.k8s.io/).
- **Horizontal Pod Autoscaling** to manage load efficiently.
- **Ingress Controller** for external access.
- **Stress Testing Tools** to simulate real-world network traffic.
- **Security Hardening** with Kubernetes tools and best practices.

---

## 📁 Project Structure

```
├── model.ipynb                # Offline ML model training
├── Dockerfile                 # Defines the container image
├── ClusterConfigurations/     # YAMLs for cluster setup and deployment
│   ├── multinode-config-with-port-mapping.yaml
│   ├── metrics-server.yaml
│   ├── k8s_phishing_deployment.yaml
│   ├── horizontal_autoscaling.yaml
│   └── nginx_ingress.yaml
├── pods.py                    # Logs pod status over time
├── nodes.py                   # Logs node status over time
├── simulation.py              # Simulates traffic
```

---

## 🛠️ Setup Instructions

### ✅ Step 1: Create and Export the Model

Run the model training notebook to generate the required model file.

```bash
# From the root directory
jupyter notebook model.ipynb
```

---

### ✅ Step 2: Build and Run the Docker Container

```bash
# Build the Docker image
docker build --tag phishing .

# Run the Docker container locally
docker run --publish 8501:8501 -it phishing
```

---

### ✅ Step 3: Create the Kubernetes Cluster

```bash
# Navigate to the ClusterConfigurations directory
cd ClusterConfigurations

# Create a multi-node Kubernetes cluster
kind create cluster --config=multinode-config-with-port-mapping.yaml --name phishing

# Deploy Metrics Server for autoscaling
kubectl create --filename metrics-server.yaml

# Deploy the ML Web App
kubectl create --filename k8s_phishing_deployment.yaml

# Enable Horizontal Pod Autoscaler
kubectl apply -f horizontal_autoscaling.yaml

# Apply Ingress Controller
kubectl apply -f nginx_ingress.yaml
```

---

### ✅ Step 4: Test and Monitor the System

#### 📊 Monitoring Tools

```bash
# Monitor Node resource usage
python nodes.py <seconds>

# Monitor Pod status
python pods.py <seconds>
```

#### 🧪 Simulate Network Traffic

```bash
# Simulate user traffic to test load behavior
python simulation.py
```

---

## 🧪 Tools Used

- **Python**
- **Scikit-learn / TensorFlow / PyTorch**
- **Docker**
- **Kubernetes + kind**
- **Metrics Server**
- **Horizontal Pod Autoscaler**
- **Ingress-NGINX**
- **Stress testing via custom scripts**
- **Security tools (e.g., kube-bench, Trivy – optional)**

---

## 📌 Notes

> ⚠️ **Disclaimer**: This project is intended for **educational and demonstration purposes only**. It is **not suitable for production use** in real-world applications.

---

## 📜 License

This project is open-sourced under the MIT License. See `LICENSE` for more information.
