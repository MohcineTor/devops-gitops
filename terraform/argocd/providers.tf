provider "helm" {
  kubernetes = {
    config_path = pathexpand(var.kubeconfig_path)
    context     = var.kube_context
  }
}