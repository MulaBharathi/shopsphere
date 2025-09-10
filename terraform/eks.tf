module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "19.0.0"

  cluster_name    = "${var.project_name}-eks"
  cluster_version = var.eks_version
  subnets         = module.vpc.private_subnets
  vpc_id          = module.vpc.vpc_id

  node_groups = {
    shopsphere_nodes = {
      desired_capacity = var.node_desired_capacity
      max_capacity     = var.node_desired_capacity + 1
      min_capacity     = 1

      instance_type = var.node_instance_type

      additional_tags = {
        "k8s.io/cluster-autoscaler/enabled" = "true"
      }
    }
  }

  manage_aws_auth = true

  tags = {
    Project = var.project_name
  }
}

# Data sources to connect kubernetes provider
data "aws_eks_cluster" "cluster" {
  name = module.eks.cluster_id
  depends_on = [module.eks]
}

data "aws_eks_cluster_auth" "cluster" {
  name = module.eks.cluster_id
  depends_on = [module.eks]
}

