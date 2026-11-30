output "frontend_service_name" {
  value = kubernetes_service.frontend_service.metadata[0].name
}

output "backend_api_url" {
  value = var.backend_api_url
}