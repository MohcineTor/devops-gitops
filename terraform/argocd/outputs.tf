output "namespace" {
  value       = var.namespace
  description = "Namespace where ArgoCD is deployed"
}

output "argocd_release_name" {
  value       = helm_release.argocd.name
  description = "Name of the ArgoCD Helm release"
  
}

output "argocd_release_status" {
  value       = helm_release.argocd.status
  description = "Status of the ArgoCD Helm release"
}