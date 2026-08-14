FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "publisher.py", "--scenario", "db_connection_pool_exhaustion", "--scenario-delay-sec", "300"]
