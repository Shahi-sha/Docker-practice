
import os
import time
import psycopg2
import redis

from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# PostgreSQL configuration
DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "monitoring_db")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin123")

# Redis configuration
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

# Prometheus request counter
REQUEST_COUNT = Counter(
    "app_http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

# PostgreSQL connection
def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

# Redis connection
cache = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

# Initialize PostgreSQL table
def initialize_database():
    for attempt in range(30):
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS visits (
                    id SERIAL PRIMARY KEY,
                    message VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.commit()
            cursor.close()
            connection.close()

            print("PostgreSQL connected successfully")
            return

        except psycopg2.OperationalError:
            print(f"Waiting for PostgreSQL... Attempt {attempt + 1}")
            time.sleep(2)

    raise Exception("Could not connect to PostgreSQL")

# Track HTTP requests
@app.after_request
def count_requests(response):
    if not app.request_class:
        return response

    if response.status_code:
        REQUEST_COUNT.labels(
            method=request_method(),
            endpoint=request_endpoint(),
            status=str(response.status_code)
        ).inc()

    return response


def request_method():
    from flask import request
    return request.method


def request_endpoint():
    from flask import request
    return request.endpoint or "unknown"


# Home endpoint
@app.route("/")
def home():
    visits = cache.incr("total_visits")

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO visits (message) VALUES (%s)",
        ("Home page visited",)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return jsonify({
        "message": "Flask Monitoring Application",
        "status": "running",
        "total_visits": visits,
        "database": "PostgreSQL",
        "cache": "Redis"
    })


# Health check
@app.route("/health")
def health():
    try:
        connection = get_db_connection()
        connection.close()

        cache.ping()

        return jsonify({
            "status": "healthy",
            "postgresql": "connected",
            "redis": "connected"
        }), 200

    except Exception as error:
        return jsonify({
            "status": "unhealthy",
            "error": str(error)
        }), 503


# Prometheus metrics endpoint
@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


# Database records
@app.route("/visits")
def visits():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM visits")
    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return jsonify({
        "database_total_visits": total
    })


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
else:
    initialize_database()
