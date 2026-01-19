FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create necessary directories
RUN mkdir -p agents logs

# Expose port
EXPOSE 8000

# Run the server
CMD ["python3", "run_server.py"]
