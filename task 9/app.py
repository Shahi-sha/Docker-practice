
import os
from flask import Flask
import psycopg2
import redis

app = Flask(__name__)

# Redis connection
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

@app.route("/")
def home():
    # Connect to PostgreSQL
    db = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    try:
        cur = db.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                name VARCHAR(50) PRIMARY KEY
            )
        """)

        cur.execute("""
            INSERT INTO users (name)
            VALUES ('user1')
            ON CONFLICT (name) DO NOTHING
        """)

        db.commit()

        # Store data in Redis
        cache.set("username", "user1")

        cur.close()

        return "Data added to PostgreSQL and Redis!"

    finally:
        db.close()


@app.route("/health")
def health():
    return {"status": "healthy"}


# Memory limit testing endpoint
@app.route("/memory-test")
def memory_test():
    memory = []

    while True:
        memory.append(bytearray(10 * 1024 * 1024))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
