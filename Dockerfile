# Use Amazon Linux 2023 as base image
FROM public.ecr.aws/amazonlinux/amazonlinux:2023

# Update system and install Python 3
RUN dnf update -y && \
    dnf install -y python3 python3-pip python3-devel && \
    dnf clean all

# Create appuser for security
RUN dnf install -y shadow-utils && \
    groupadd -r appuser && useradd -r -g appuser appuser

# Set working directory
WORKDIR /app

# Copy application files with proper ownership
COPY --chown=appuser:appuser vocabulary_game.py .
COPY --chown=appuser:appuser README.md .
COPY --chown=appuser:appuser LICENSE .

# Create directory for data files with proper permissions and set working directory permissions
RUN mkdir -p /app/data && chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Expose no ports (console application)
# No EXPOSE directive needed for console applications

# Set the default command to run the vocabulary game
CMD ["python3", "vocabulary_game.py"]