module "ecr" {
  source = "./ecr"
}

module "iam" {
  source = "./iam"

  github_org  = var.github_org
  github_repo = var.github_repo
}

