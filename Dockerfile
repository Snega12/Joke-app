# Use a small Python image
FROM python:3.10-slim

# Create app directory
WORKDIR /app

# Copy only dependency list first (better build caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY app.py .

# Expose the app's port
EXPOSE 5000

# Start the server
CMD ["python", "app.py"]
