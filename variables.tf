
variable "backend_image" {
  description = "Docker Hub image for the backend API"
  type        = string
  default     = "haythemhs/eventmanager-backend:latest"
}

variable "replicas" {
  description = "Number of backend replicas"
  type        = number
  default     = 2
}
variable "backend_api_url" {
  description = "Internal Kubernetes backend service URL"
  type        = string
  default     = "http://backend-service:8000"
}

variable "postgres_user" {
  description = "PostgreSQL username"
  type        = string
  default     = "eventmanager"
}

variable "postgres_password" {
  description = "PostgreSQL password"
  type        = string
  sensitive   = true
}

variable "postgres_db" {
  description = "PostgreSQL database name"
  type        = string
  default     = "eventsdb"
}
