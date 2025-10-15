# Docker Instructions for Vocabulary Game

## Overview
This document provides instructions for building and running the Vocabulary Game application in a Docker container.

## Prerequisites
- Docker installed on your system
- Basic familiarity with Docker commands

## Building the Docker Image

To build the Docker image from the Dockerfile:

```bash
docker build -t vocabulary-game .
```

## Running the Container

### Interactive Mode (Recommended)
To run the vocabulary game interactively:

```bash
docker run -it --rm vocabulary-game
```

### With Data Persistence
To persist game data between container runs, mount a volume:

```bash
# Create a local directory for data persistence
mkdir -p ./game-data

# Run with volume mount
docker run -it --rm -v ./game-data:/app vocabulary-game
```

This will save your vocabulary progress and statistics in the `./game-data` directory on your host machine.

## Application Features

The containerized Vocabulary Game includes:

1. **Start Regular Practice** - Practice with all vocabulary words
2. **Practice Missed Words** - Focus only on words you got wrong  
3. **Add New Word** - Add your own vocabulary words to the system
4. **View Statistics** - See your progress and accuracy
5. **Exit** - Quit the game

## Data Files

The application creates two JSON files for data persistence:
- `vocabulary_data.json` - Stores vocabulary words and missed words
- `vocabulary_stats.json` - Stores user statistics

## Security Features

- Runs as non-root user (`appuser`) for enhanced security
- Uses Amazon Linux 2023 as the base image
- Minimal attack surface with only necessary dependencies

## Troubleshooting

### Permission Issues
If you encounter permission issues, ensure the mounted volume has proper permissions:

```bash
# Set proper permissions for the data directory
chmod 755 ./game-data
```

### Container Won't Start
If the container fails to start, check the logs:

```bash
docker logs <container-id>
```

## Technical Details

- **Base Image**: Amazon Linux 2023
- **Python Version**: 3.9.23
- **User**: appuser (non-root)
- **Working Directory**: /app
- **Dependencies**: Python standard library only

## Example Session

```bash
$ docker run -it --rm vocabulary-game

===== VOCABULARY PRACTICE GAME =====

1. Start Regular Practice
2. Practice Missed Words
3. Add New Word
4. View Statistics
5. Exit

Enter your choice (1-5): 1
```

The application will then present vocabulary questions in a multiple-choice format, track your progress, and help you improve your vocabulary skills.

## AWS ECS Deployment

### CloudFormation Deployment

Deploy the application to AWS ECS using CloudFormation:

```bash
# Deploy with parameter overrides
aws cloudformation deploy \
  --template-file cloudformation-templates/vocabulary-game-ecs-infrastructure.json \
  --stack-name vocabulary-game-ecs \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides \
  ImageUri=499305886841.dkr.ecr.us-east-1.amazonaws.com/mdhavalikar \
  ImageTag=aws_transform_2e2bb \
  VpcId=vpc-12345678 \
  SubnetIds=subnet-123,subnet-456 \
  TaskCpu=256 \
  TaskMemory=512
```

### Parameter Selection Guide

- **ImageUri**: Your ECR repository URI (replace with your actual ECR repository)
- **ImageTag**: Docker image tag (use `aws_transform_2e2bb` or your custom tag)
- **VpcId**: Your AWS VPC ID (find in AWS Console > VPC)
- **SubnetIds**: Comma-separated list of subnet IDs (use private subnets for security)
- **TaskCpu**: CPU units (256 = 0.25 vCPU, 512 = 0.5 vCPU, 1024 = 1 vCPU)
- **TaskMemory**: Memory in MB (512 MB recommended for this lightweight application)

### Optimal Resource Settings

For the Vocabulary Game application:
- **TaskCpu**: 256 (0.25 vCPU) - Sufficient for this lightweight Python console app
- **TaskMemory**: 512 MB - Adequate memory for the application and data files

### Terraform Deployment

Alternatively, use Terraform for infrastructure as code:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

**Note**: This console application is designed for interactive use. When deployed to ECS, it will run as a service but won't be accessible for interactive input unless you use ECS Exec or similar tools for container access.