
# 1. Get Python environment
FROM python:3.12-slim

# 2. Create working directory
WORKDIR /app

# 3. Copy requirements file
COPY requirements.txt .

# 4. Install Python libraries
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy remaining project files
COPY . .

# 6. Tell Docker that API uses port 8000
EXPOSE 8000

# 7. Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
