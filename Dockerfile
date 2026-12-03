
# 1. Python environment
FROM python:3.12-slim

# 2. Working directory inside backend container
WORKDIR /api

# 3. Copy backend requirements
COPY requirements.txt .

# 4. Install backend libraries
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy backend Python code
COPY app/ ./app/

# 6. Copy trained ML models
COPY models/ ./models/

# 7. Backend port
EXPOSE 8000

# 8. Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
