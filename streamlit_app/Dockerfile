# 1. Python environment
FROM python:3.12-slim

# 2. Working directory
WORKDIR /streamlit

# 3. Copy requirements
COPY requirements.txt .

# 4. Install libraries
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy frontend files
COPY . .

# 6. Streamlit port
EXPOSE 8501

# 7. Start Streamlit
CMD ["streamlit", "run", "Home.py", "--server.address=0.0.0.0", "--server.port=8501"] 