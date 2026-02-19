# Use official Python 3.12 image as parent
FROM python:3.12-slim

# Set working directory to /app
WORKDIR /app

# Install system dependencies required for asyncpg
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose port
EXPOSE 8001

# Command to run the application
# Using uvicorn to run the FastAPI app in accounts_service/app/main.py
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
