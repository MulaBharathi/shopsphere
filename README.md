## Step 1: Create S3 Bucket for Terraform State
```
aws s3api create-bucket \
  --bucket shopsphere-terraform-state \
  --region us-east-1 \
  --create-bucket-configuration LocationConstraint=us-east-1
```
# Enable versioning (for rollback & history)
```
aws s3api put-bucket-versioning \
  --bucket shopsphere-terraform-state \
  --versioning-configuration Status=Enabled
```

## Step 2: Create DynamoDB Table for State Locking
aws dynamodb create-table \
  --table-name terraform-locks \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST

## Clone the repo

```
git clone https://github.com/MulaBharathi/shopsphere
```
```
cd shopsphere/terraform
```

## Run Terraform commands

```
terraform init
terraform plan
terraform apply
```

