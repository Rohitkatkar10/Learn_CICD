# Use an official lightweight Python base image
FROM python:3.15-slim

# Set environment variables to prevent Python from writing .pyc files
# and ensure logs are sent straight to the terminal without buffering
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy and install dependencies first (caches layer if requirements don't change)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Create a non-root user for security (best practice for CodeQL/SonarQube/Trivy)
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Document that the container listens on port 5000
EXPOSE 5000

# Run the Flask app (bind to 0.0.0.0 so it's accessible outside the container)
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=5000"]
