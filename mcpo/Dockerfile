FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install uvx (part of uv)
RUN pip install --no-cache-dir uv && \
    uv tool install mcpo

# Copy application files
COPY config.py run.py ./

# Expose the port
EXPOSE 9768

# Run the application
CMD ["python", "run.py"]