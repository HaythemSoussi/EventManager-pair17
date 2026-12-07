
terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.20"
    }
  }
}

provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "docker-desktop"
}

module "backend" {
  source = "./modules/backend"

  backend_image = var.backend_image
  replicas      = var.replicas
}

module "frontend" {
  source = "./modules/frontend"

  backend_api_url = var.backend_api_url
}
