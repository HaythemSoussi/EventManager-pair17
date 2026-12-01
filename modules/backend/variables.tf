
variable "backend_image" {
  description = "Docker image for the EventManager backend"
  type        = string
}

variable "replicas" {
  description = "Number of backend replicas"
  type        = number
  default     = 2
}

