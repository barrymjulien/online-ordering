# Dockerfile for Django Backend

# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies (if any, e.g., for psycopg2 if not using psycopg2-binary)
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     postgresql-client \
#     && rm -rf /var/lib/apt/lists/*
# psycopg2-binary includes its own compiled libraries, so the above might not be strictly necessary
# unless other system dependencies arise.

# Install Python dependencies
# Copy only requirements first to leverage Docker cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Note: We don't have a requirements.txt yet. This Dockerfile assumes one will be created.
# For now, this step will fail if requirements.txt is missing.
# A common practice is to generate it via `pip freeze > requirements.txt`

# Copy the rest of the application code
COPY . .

# Expose port 8000 for the Django app
EXPOSE 8000

# Command to run the application using Gunicorn (for production)
# For local development with docker-compose, the command might be overridden to use `manage.py runserver`
# CMD ["gunicorn", "online_ordering.wsgi:application", "--bind", "0.0.0.0:8000"]
# For now, let's set a default command that can run the dev server,
# assuming this Dockerfile might also be used for simpler local Docker runs without compose.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
