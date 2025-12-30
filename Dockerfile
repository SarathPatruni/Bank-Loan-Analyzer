# 1. Use Python 3.12 slim image (matches your local environment)
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy requirements file first (optimizes build cache)
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --upgrade pip && \
    pip install --no-cache-dir --default-timeout=1000 -r requirements.txt

# 5. Copy the rest of your application code
COPY . .

RUN python rag_setup.py
# 6. Expose the port FastAPI runs on
EXPOSE 8000

# 7. Command to run the application
# Note: Host must be 0.0.0.0 inside Docker to be accessible from outside
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]