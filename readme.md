# Deployment of Django Signup Application

A simple **Django-based signup application** styled with **Tailwind CSS**, packaged with **Docker**, deployed on **Minikube**, and monitored using **Prometheus** and **Grafana**. This project demonstrates end-to-end DevOps practices including containerization, orchestration, and observability.

![A1](photos/A1.jpg)

## Features
- User signup functionality  
- Styled with **Tailwind CSS** for modern UI  
- Dockerized for consistent environment  
- Image stored and distributed via **Docker Hub**  
- Deployed on **Minikube** Kubernetes cluster  
- Monitored using **Prometheus** and **Grafana**  
- Showcases CI/CD, container orchestration, and observability principles

## Technologies Used
- **Backend**: Django  
- **Frontend styling**: Tailwind CSS  
- **Containerization**: Docker  
- **Image registry**: Docker Hub  
- **Orchestration**: Kubernetes (Minikube)  
- **Monitoring**: Prometheus, Grafana  
- **Other tools**: Python, pip, kubectl

## Docker Setup
- Build the Docker Image
    ```
    docker build -t umair81/django-latest .
    ```

![A2](photos/A2.jpg)

- Push to Docker Hub
    ```
    docker push umair81/django-latest:latest
    ```

## Deploy on Minikube
- Start Minikube 
    ```
    minikube start
    ```

- Apply Kubernetes Configurations
    ```
    kubectl apply -f deployment.yaml
    ```

## Monitoring with Prometheus and Grafana
- We use Minikube as the local Kubernetes cluster for development and testing.
- The kube-prometheus-stack Helm chart is used to deploy both Prometheus and Grafana easily with default configurations.
- Prometheus automatically scrapes metrics from Kubernetes components and application pods using ServiceMonitors.
- Grafana is configured with Prometheus as the data source, enabling real-time visualization of metrics.

### Accessing Grafana
- Port-forward Grafana to access it locally:
    ```
    kubectl port-forward svc/prometheus-grafana 3000:80
    ```

- Open ```http://localhost:3000``` in browser
- Login with:
    - Username: `admin`
    - Password: `prom-operator`

- Available Dashboards
    ![A4](photos/A4.jpg)
    - Pre-configured dashboards are imported to monitor:
    - Pod-level metrics (CPU, memory, network).
    - Node-level resource usage.
    - Cluster health and performance metrics.

- See all services runnning 

    ```
    kubectl get services
    ```

    ![A3](photos/A3.jpg)

## Extending Monitoring
- Custom dashboards and alerts can be created using Prometheus queries (PromQL).
- Additional metrics can be scraped by configuring ServiceMonitors for other services.