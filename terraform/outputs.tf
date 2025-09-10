output "vpc_id" {
  description = "VPC id"
  value       = module.vpc.vpc_id
}

output "eks_cluster_name" {
  description = "EKS cluster name"
  value       = module.eks.cluster_id
}

output "eks_cluster_endpoint" {
  description = "EKS cluster endpoint"
  value       = data.aws_eks_cluster.cluster.endpoint
}

output "kubeconfig" {
  description = "Kubeconfig (use with base64 decode) - printed for convenience"
  value = module.eks.kubeconfig
  # Note: module.eks.kubeconfig is often sensitive; use carefully.
}

output "ecr_user_repo" {
  value = aws_ecr_repository.user_service.repository_url
}

output "ecr_product_repo" {
  value = aws_ecr_repository.product_service.repository_url
}

output "ecr_order_repo" {
  value = aws_ecr_repository.order_service.repository_url
}

