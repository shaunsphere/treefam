terraform {
  required_version = ">= 1.6.0"

  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.38"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config"
}

resource "kubernetes_namespace" "treefam" {
  metadata {
    name = "treefam"
  }
}

resource "kubernetes_deployment" "treefam_http" {
  metadata {
    name      = "treefam-http"
    namespace = kubernetes_namespace.treefam.metadata[0].name
  }

  wait_for_rollout = true

  spec {
    replicas = 1

    selector {
      match_labels = {
        app = "treefam-http"
      }
    }

    template {
      metadata {
        labels = {
          app = "treefam-http"
        }
      }

      spec {
        automount_service_account_token = false
        enable_service_links            = false

        container {
          name  = "treefam-http"
          image = "ghcr.io/shaunsphere/treefam-http:${var.image_tag}"

          port {
            container_port = 8000
            protocol       = "TCP"
          }
        }
      }
    }
  }
}

resource "kubernetes_service" "treefam_http" {
  metadata {
    name      = "treefam-http"
    namespace = kubernetes_namespace.treefam.metadata[0].name
  }

  spec {
    selector = {
      app = "treefam-http"
    }

    port {
      port        = 8000
      target_port = 8000
      protocol    = "TCP"
    }

    type = "ClusterIP"
  }
}

resource "kubernetes_deployment" "treefam_tcp" {
  metadata {
    name      = "treefam-tcp"
    namespace = kubernetes_namespace.treefam.metadata[0].name
  }

  wait_for_rollout = true

  spec {
    replicas = 1

    selector {
      match_labels = {
        app = "treefam-tcp"
      }
    }

    template {
      metadata {
        labels = {
          app = "treefam-tcp"
        }
      }

      spec {
        automount_service_account_token = false
        enable_service_links            = false

        container {
          name  = "treefam-tcp"
          image = "ghcr.io/shaunsphere/treefam-tcp:${var.image_tag}"

          port {
            container_port = 5314
            protocol       = "TCP"
          }
        }
      }
    }
  }
}

resource "kubernetes_service" "treefam_tcp" {
  metadata {
    name      = "treefam-tcp"
    namespace = kubernetes_namespace.treefam.metadata[0].name
  }

  spec {
    selector = {
      app = "treefam-tcp"
    }

    port {
      port        = 5314
      target_port = 5314
      protocol    = "TCP"
    }

    type = "ClusterIP"
  }
}
