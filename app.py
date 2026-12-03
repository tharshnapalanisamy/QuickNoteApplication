from flask import Flask, request, jsonify, send_from_directory
import sqlite3

app = Flask(__name__)


# Create database and table
def create_table():

    conn = sqlite3.connect("notes.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Open the website
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# Load CSS file
@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")


# Load JavaScript file
@app.route("/script.js")
def js():
    return send_from_directory(".", "script.js")


# Save note into database
@app.route("/save", methods=["POST"])
def save_note():

    data = request.get_json()
    note = data.get("note", "").strip()

    if not note:
        return jsonify({"error": "Empty note"}), 400

    conn = sqlite3.connect("notes.db")

    conn.execute(
        "INSERT INTO notes (note) VALUES (?)",
        (note,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully"})


# Display saved notes
@app.route("/notes")
def get_notes():

    conn = sqlite3.connect("notes.db")

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify(notes)


# Run application
if __name__ == "__main__":

    create_table()

    app.run(debug=True)