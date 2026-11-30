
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
