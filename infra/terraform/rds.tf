resource "aws_db_subnet_group" "halix" {
  name       = "halix-db-subnets"
  subnet_ids = [aws_subnet.halix_app.id]
}

resource "aws_db_instance" "halix" {
  identifier             = "halix-prod"
  engine                 = "postgres"
  engine_version         = "15.4"
  instance_class         = "db.t3.medium"
  allocated_storage      = 50
  username               = "halix"
  password               = "RotateMe!2024"
  db_subnet_group_name   = aws_db_subnet_group.halix.name
  vpc_security_group_ids = [aws_security_group.halix_db.id]

  # HALIX-IAC-003: publicly accessible Postgres.
  publicly_accessible = true

  # HALIX-IAC-004: storage not encrypted at rest.
  storage_encrypted = false

  skip_final_snapshot = true
}
