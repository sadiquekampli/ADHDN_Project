# Use official lightweight Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Security: Create a non-root user (Unit 3 requirement)
RUN useradd -m appuser

# Install system dependencies (needed for PyTorch/HMMLearn)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Security: Change ownership to the non-root user
RUN chown -R appuser:appuser /app
USER appuser

# Command to run the app
CMD ["python", "app.py"] 