# Object storage for trial source documents.

resource "aws_s3_bucket" "halix_docs" {
  bucket = "halix-trial-docs-prod"
}

# HALIX-IAC-001: bucket allows public-read ACL.
resource "aws_s3_bucket_acl" "halix_docs" {
  bucket = aws_s3_bucket.halix_docs.id
  acl    = "public-read"
}

# HALIX-IAC-002: no `aws_s3_bucket_server_side_encryption_configuration` resource at all.
# Bucket is created without server-side encryption.

resource "aws_s3_bucket_public_access_block" "halix_docs" {
  bucket                  = aws_s3_bucket.halix_docs.id
  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}
