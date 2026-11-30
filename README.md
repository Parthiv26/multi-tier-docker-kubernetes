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
