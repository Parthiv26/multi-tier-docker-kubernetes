# Multi-Tier Application Deployment Using Docker and Kubernetes

A containerised task management application built using HTML, CSS, JavaScript, Python Flask and PostgreSQL.

## Project Overview

This project demonstrates containerisation and deployment of a multi-tier application using Docker, Docker Compose and Kubernetes.

## Architecture

```text
User / Browser
      |
NGINX Ingress
      |
Frontend (NGINX)
      |
Backend (Flask)
      |
PostgreSQL Database
      |
PersistentVolumeClaim

## Project Screenshots

### 1. Application Dashboard
![Application Dashboard](screenshots/01-application-dashboard.png)

### 2. Docker Containers
![Docker Containers](screenshots/02-docker-containers.png)

### 3. Kubernetes Pods
![Kubernetes Pods](screenshots/03-kubernetes-pods.png)

### 4. Kubernetes Resources
![Kubernetes Resources](screenshots/04-kubernetes-resources.png)

### 5. Horizontal Pod Autoscaling
![Kubernetes HPA](screenshots/05-kubernetes-hpa.png)
