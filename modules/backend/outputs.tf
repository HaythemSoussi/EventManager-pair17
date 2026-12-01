
output "backend_service_name" {
  description = "Name of the backend Kubernetes service"
  value       = kubernetes_service.backend.metadata[0].name
}

output "backend_service_port" {
  description = "Port exposed by the backend service"
  value       = kubernetes_service.backend.spec[0].port[0].port
}

output "sqlite_pvc_name" {
  description = "Name of the SQLite persistent volume claim"
  value       = kubernetes_persistent_volume_claim.sqlite_pvc.metadata[0].name
}

output "backend_deployment_name" {
  description = "Name of the backend deployment"
  value       = kubernetes_deployment.backend.metadata[0].name
}
