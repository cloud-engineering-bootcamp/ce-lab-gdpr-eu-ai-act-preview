# Terraform - EU-only resources
provider "aws" {
  region = "eu-west-1"  # Ireland
}
 
# Service Control Policy to prevent non-EU resources
resource "aws_organizations_policy" "eu_only" {
  name = "eu-data-residency"
  
  content = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Deny"
      Action = "*"
      Resource = "*"
      Condition = {
        StringNotEquals = {
          "aws:RequestedRegion" = [
            "eu-west-1", "eu-west-2", "eu-west-3",
            "eu-central-1", "eu-north-1"
          ]
        }
      }
    }]
  })
}