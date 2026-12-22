resource "aws_instance" "worker" {
  ami           = var.ami
  instance_type = "m5.2xlarge"
}

resource "aws_ebs_volume" "data" {
  availability_zone = var.zone
  size              = 500
  type              = "gp2"
}

resource "aws_ebs_volume" "old_import" {
  availability_zone = var.zone
  size              = 200
  type              = "gp2"
}

variable "ami" { type = string }
variable "zone" { type = string }
