from flask import Flask, jsonify, request, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).with_name("notes.db")


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")

    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    with get_db_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (text) VALUES (?)",
            (note_text.strip(),)
        )
        connection.commit()
        note = connection.execute(
            "SELECT id, text, created_at FROM notes WHERE id = ?",
            (cursor.lastrowid,)
        ).fetchone()

    return jsonify(dict(note)), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
