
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