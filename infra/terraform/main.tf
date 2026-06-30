terraform {
  required_version = ">= 1.6.0"
}

variable "environment" {
  description = "Deployment environment represented by this lab."
  type        = string
  default     = "ci"

  validation {
    condition     = contains(["dev", "ci", "staging", "prod"], var.environment)
    error_message = "environment must be one of dev, ci, staging, or prod."
  }
}

locals {
  services = {
    api = {
      port     = 8080
      replicas = var.environment == "prod" ? 3 : 1
    }
    web = {
      port     = 8080
      replicas = var.environment == "prod" ? 3 : 1
    }
    worker = {
      schedule = "*/15 * * * *"
    }
  }
}

output "environment" {
  value = var.environment
}

output "service_names" {
  value = keys(local.services)
}
