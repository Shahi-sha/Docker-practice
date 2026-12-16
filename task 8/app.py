import os
from flask import Flask
import psycopg2
import redis
app = Flask(__name__)
db = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
cache = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT", 6379))
)
@app.route("/")
def home():
    cur = db.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (name VARCHAR(50))")
    cur.execute("INSERT INTO users VALUES ('user1')")
    db.commit()
    cache.set("username", "user1")
    cur.close()
    return "Data added to PostgreSQL and Redis!"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
