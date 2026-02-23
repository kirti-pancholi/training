from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
import time
import os

app = Flask(__name__)
CORS(app)

DB_HOST = os.environ.get("DB_HOST")
DB_NAME = os.environ.get("DB_DATABASE")
DB_USER = os.environ.get("DB_USER")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_PORT = os.environ.get("DB_PORT")

while True:
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
        print("Connected to database!")
        break
    except Exception as e:
        print("Waiting for database...", e)
        time.sleep(2)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    text TEXT
)
""")
conn.commit()

@app.route("/save", methods=["POST"])
def save_text():
    data = request.get_json()
    text = data.get("text")
    if not text:
        return jsonify({"error": "No text provided"}), 400

    cur.execute("INSERT INTO messages (text) VALUES (%s)", (text,))
    conn.commit()
    return jsonify({"status": "saved"})

@app.route("/messages", methods=["GET"])
def get_messages():
    cur.execute("SELECT id, text FROM messages ORDER BY id DESC")
    rows = cur.fetchall()
    messages = [{"id": row[0], "text": row[1]} for row in rows]
    return jsonify(messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
