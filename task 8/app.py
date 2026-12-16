import os
from flask import Flask, jsonify
app = Flask(__name__)
APP_NAME = os.getenv("APP_NAME", "Config Secrets App")
APP_ENV = os.getenv("APP_ENV", "development")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "testdb")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "environment": APP_ENV,
        "database_host": DB_HOST,
        "database_name": DB_NAME,
        "database_user": DB_USER,
        "message": "Configuration loaded successfully"
    })
@app.route("/health")
def health():
    return jsonify({"status": "healthy"})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
