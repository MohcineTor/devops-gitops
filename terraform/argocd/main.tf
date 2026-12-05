resource "helm_release" "argocd" {
    name       = var.argocd_name
    repository = "https://argoproj.github.io/argo-helm"
    chart      = "argo-cd"

    namespace = var.namespace
    create_namespace = true
    wait = true
    timeout = 600

    values = [
        file("${path.module}/templates/values.yaml")
    ]
}