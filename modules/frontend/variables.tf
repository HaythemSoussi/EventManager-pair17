variable "frontend_image" {
  description = "Frontend Docker image"
  type        = string
  default     = "haythemhs/eventmanager-frontend:latest"
}

variable "backend_api_url" {
  description = "Backend API base URL on Laptop A"
  type        = string
  default     = "http://backend-service:8000"
}