# Taskly's deployed footprint: one container service and the database it talks to.

terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

variable "region" {
  type        = string
  default     = "us-east-1"
  description = "Region every Taskly resource lives in."
}

variable "environment" {
  type        = string
  default     = "dev"
  description = "Environment name, used to scope resource names."
}

resource "aws_ecr_repository" "api" {
  name                 = "taskly-api-${var.environment}"
  image_tag_mutability = "IMMUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }
}

resource "aws_db_instance" "tasks" {
  identifier             = "taskly-${var.environment}"
  engine                 = "postgres"
  engine_version         = "16"
  instance_class         = "db.t4g.micro"
  allocated_storage      = 20
  db_name                = "taskly"
  username               = "taskly"
  manage_master_user_password = true
  skip_final_snapshot    = var.environment != "prod"
  # Retained in prod only: a dev database is recreated more often than it is restored.
  backup_retention_period = var.environment == "prod" ? 7 : 0
}

output "ecr_repository_url" {
  value = aws_ecr_repository.api.repository_url
}
