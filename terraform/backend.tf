resource "kubernetes_deployment" "backend" {
  metadata {
    name      = "backend-dep"
    namespace = kubernetes_namespace.backend.metadata[0].name
  }

  spec {
    replicas = 1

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
        container {
          name  = "backend"
          image = "kirtiiapp/demo:backend"

          port {
            container_port = 5000
          }

          env {
            name  = "DB_USER"
            value = "postgres"
          }

          env {
            name  = "DB_PASSWORD"
            value = "app"
          }

          env {
            name  = "DB_DATABASE"
            value = "mydb"
          }

          env {
            name  = "DB_HOST"
            value = "db-service.db.svc.cluster.local"
          }

          env {
            name  = "DB_PORT"
            value = "5432"
          }
        }
      }
    }
  }
}