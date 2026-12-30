FROM python:3.12-slim

WORKDIR /app

# Update Debian security packages
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

# Copy dependencies
COPY requirements.txt . 

# Upgrade pip to a secure version 
RUN python -m pip install --no-cache-dir --upgrade pip
RUN python -m pip install --no-cache-dir --upgrade "setuptools>=78.1.1"

# Install project dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create required folders
RUN mkdir -p /app/instance /app/uploads

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
