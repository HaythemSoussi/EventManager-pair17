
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

module "postgres" {
  source = "./modules/postgres"

  postgres_user     = var.postgres_user
  postgres_password = var.postgres_password
  postgres_db       = var.postgres_db
}

module "backend" {
  source = "./modules/backend"

  backend_image = var.backend_image
  replicas      = var.replicas

  depends_on = [module.postgres]
}

module "frontend" {
  source = "./modules/frontend"

  backend_api_url = var.backend_api_url
}
