# SRE End Term Project

## Project Title

Comprehensive SRE Implementation for a Distributed Microservices System

## Project Description

This project demonstrates Site Reliability Engineering practices in a distributed microservices system.  
The system includes six independent microservices, Docker containerization, Docker Compose deployment, Kubernetes manifests, Terraform infrastructure description, Ansible automation, Prometheus monitoring, Grafana visualization, incident simulation, and capacity planning.

## Microservices

The project contains the following services:

1. Auth Service
2. Product Service
3. Order Service
4. Payment Service
5. Notification Service
6. User Profile Service

Each service has:

- Flask application
- Dockerfile
- Health endpoint
- Metrics endpoint for Prometheus

## Service Ports

| Service | Port | Endpoint |
|---|---:|---|
| Auth Service | 5001 | http://localhost:5001 |
| Product Service | 5002 | http://localhost:5002/products |
| Order Service | 5003 | http://localhost:5003/orders |
| Payment Service | 5004 | http://localhost:5004/payment |
| Notification Service | 5005 | http://localhost:5005/notify |
| User Profile Service | 5006 | http://localhost:5006/profile |
| Prometheus | 9090 | http://localhost:9090 |
| Grafana | 3000 | http://localhost:3000 |

## Run with Docker Compose

```bash
docker compose up --build