
from flask import Flask
import os
import psycopg2
import redis

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "mydb")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin123")

REDIS_HOST = os.getenv("REDIS_HOST", "redis")

def get_db():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=3
    )

def get_redis():
    return redis.Redis(
        host=REDIS_HOST,
        port=6379,
        socket_connect_timeout=3,
        decode_responses=True
    )

@app.route("/")
def home():
    return """
    <h1>Kubernetes Task 15</h1>
    <p>Flask application is running!</p>
    <p><a href="/add">Add User</a></p>
    <p><a href="/data">View Users</a></p>
    <p><a href="/health">Health Check</a></p>
    """

@app.route("/add")
def add_user():
    try:
        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100)
            )
        """)

        cur.execute(
            "INSERT INTO users (name) VALUES (%s)",
            ("Shahira",)
        )

        conn.commit()
        cur.close()
        conn.close()

        cache = get_redis()
        cache.set("last_user", "Shahira")

        return "Data added successfully!"

    except Exception as e:
        return f"Error: {str(e)}", 500

@app.route("/data")
def get_data():
    try:
        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100)
            )
        """)

        cur.execute("SELECT * FROM users ORDER BY id")
        users = cur.fetchall()

        cur.close()
        conn.close()

        return {"users": users}

    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/health")
def health():
    try:
        conn = get_db()
        conn.close()

        cache = get_redis()
        cache.ping()

        return {"status": "healthy"}, 200

    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}, 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
