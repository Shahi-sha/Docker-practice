FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade setuptools==83.0.0
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]