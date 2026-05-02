terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}

provider "aws" {
  region = "eu-west-2"
}

resource "aws_vpc" "halix" {
  cidr_block = "10.40.0.0/16"
  tags = { Name = "halix-vpc" }
}

resource "aws_subnet" "halix_app" {
  vpc_id            = aws_vpc.halix.id
  cidr_block        = "10.40.1.0/24"
  availability_zone = "eu-west-2a"
}

# HALIX-IAC-005: Postgres exposed to the open internet via security group.
resource "aws_security_group" "halix_db" {
  name        = "halix-db-sg"
  description = "Halix Postgres SG"
  vpc_id      = aws_vpc.halix.id

  ingress {
    description = "Postgres from anywhere — should be restricted."
    from_port   = 5432
    to_port     = 5432
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
