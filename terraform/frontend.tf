resource "kubernetes_deployment" "frontend" {
  metadata {
    name      = "frontend-dep"
    namespace = kubernetes_namespace.frontend.metadata[0].name
  }

  spec {
    replicas = 1

    selector {
      match_labels = {
        app = "frontend"
      }
    }

    template {
      metadata {
        labels = {
          app = "frontend"
        }
      }

      spec {
        container {
          name  = "frontend"
          image = "kirtiiapp/demo:frontend"

          port {
            container_port = 80
          }
        }
      }
    }
  }
}