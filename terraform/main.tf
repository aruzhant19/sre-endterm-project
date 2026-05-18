terraform {
  required_version = ">= 1.0.0"
}

provider "local" {}

resource "local_file" "sre_infrastructure_plan" {
  filename = "${path.module}/infrastructure-plan.txt"

  content = <<EOT
SRE Infrastructure Plan

This Terraform configuration represents the infrastructure provisioning part of the project.

Planned infrastructure:
- Virtual machine for microservices
- Docker environment
- Kubernetes cluster
- Monitoring server
- Network access rules
- Prometheus and Grafana monitoring stack

Purpose:
Terraform is used to describe infrastructure as code and make the environment reproducible.
EOT
}