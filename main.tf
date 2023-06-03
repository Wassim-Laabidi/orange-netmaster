terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = ">= 2.0.0"
    }
  }
}
provider "kubernetes" {
  config_path = "~/.kube/config"
  config_context = "kubernetes-admin@kubernetes"
}

resource "kubernetes_deployment" "app_deployment" {
  metadata {
    name = "app-gestion-reseau"
  }

  spec {
    replicas = 3

    selector {
      match_labels = {
        app = "app-gestion-reseau"
      }
    }

    template {
      metadata {
        labels = {
          app = "app-gestion-reseau"
        }
      }

      spec {
        container {
          name  = "app-gestion-reseau"
          image = "aimvector/python:metrics"
          image_pull_policy = "Always"
          port {
            container_port = 5000
          }
        }
      }
    }
  }
}