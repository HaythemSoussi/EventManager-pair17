
resource "kubernetes_persistent_volume_claim" "sqlite_pvc" {
  metadata {
    name = "sqlite-pvc"
  }

  spec {
    access_modes = ["ReadWriteOnce"]

    resources {
      requests = {
        storage = "1Gi"
      }
    }
  }
}

resource "kubernetes_deployment" "backend" {
  metadata {
    name = "backend-deployment"

    labels = {
      app = "backend"
    }
  }

  spec {
    replicas = var.replicas

    selector {
      match_labels = {
        app = "backend"
      }
    }

    template {
      metadata {
        labels = {
          app = "backend"
        }
      }

      spec {
        security_context {
          run_as_non_root = true
          run_as_user     = 1000
          fs_group        = 1000
        }
        automount_service_account_token = false
        enable_service_links            = false
        container {
          name  = "backend"
          image = var.backend_image
          env {
            name  = "DATABASE_URL"
            value = "sqlite:////app/data/events.db"
          }
          port {
            container_port = 8000
          }

          resources {
            limits = {
              cpu    = "500m"
              memory = "512Mi"
            }
          }

          liveness_probe {
            http_get {
              path = "/events/"
              port = 8000
            }
          }

          readiness_probe {
            http_get {
              path = "/events/"
              port = 8000
            }
          }

          volume_mount {
            name       = "sqlite-data"
            mount_path = "/app/data"
          }
        }

        volume {
          name = "sqlite-data"

          persistent_volume_claim {
            claim_name = kubernetes_persistent_volume_claim.sqlite_pvc.metadata[0].name
          }
        }
      }
    }
  }
}

resource "kubernetes_service" "backend" {
  metadata {
    name = "backend-service"
  }

  spec {
    selector = {
      app = "backend"
    }

    port {
      port        = 8000
      target_port = 8000
    }

    type = "ClusterIP"
  }
}
