# Use an official Python runtime as a parent image
FROM python:3.11-slim-bookworm

# Install Chromium, Chromium-Driver, and essential build tools
RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Set environment variables for Selenium to find Chromium in this container
ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER_PATH=/usr/bin/chromedriver

# Streamlit runs on port 8501 by default
EXPOSE 8501

# Command to run the dashboard
CMD ["streamlit", "run", "app1.py", "--server.port", "8501", "--server.address", "0.0.0.0"]