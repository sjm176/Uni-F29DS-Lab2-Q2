from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# Database connection
conn = psycopg2.connect(
    host=os.environ.get("POSTGRES_HOST", "db"),
    database=os.environ.get("POSTGRES_DB", "answersdb"),
    user=os.environ.get("POSTGRES_USER", "postgres"),
    password=os.environ.get("POSTGRES_PASSWORD", "postgres")
)
cur = conn.cursor()

# Create table if not exists
cur.execute("""
CREATE TABLE IF NOT EXISTS answers (
    id SERIAL PRIMARY KEY,
    answer TEXT
)
""")
conn.commit()

@app.route("/add", methods=["POST"])
def add_answer():
    data = request.json
    answer = data.get("answer")
    cur.execute("INSERT INTO answers (answer) VALUES (%s)", (answer,))
    conn.commit()
    return jsonify({"status": "success"}), 201

@app.route("/list", methods=["GET"])
def list_answers():
    cur.execute("SELECT * FROM answers")
    rows = cur.fetchall()
    return jsonify([{"id": r[0], "answer": r[1]} for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)