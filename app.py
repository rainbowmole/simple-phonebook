from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "phonebook.db"

#  DB SETUP
# this function will be used to get a database connection. It will create the database file if it doesn't exist.

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row   # lets us access columns by name
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT    NOT NULL,
                phone   TEXT    NOT NULL,
                email   TEXT
            )
        """)
        conn.commit()


@app.route("/")
def index():
    return render_template("index.html")

#  CREATE  — POST /contacts
# this endpoint will create a new contact in the database. It expects a JSON payload with "name", "phone", and optionally "email".

@app.route("/contacts", methods=["POST"])
def create_contact():
    data = request.get_json()

    name  = data.get("name", "").strip()
    phone = data.get("phone", "").strip()
    email = data.get("email", "").strip()

    if not name or not phone:
        return jsonify({"error": "Name and phone are required."}), 400

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
            (name, phone, email)
        )
        conn.commit()
        new_id = cursor.lastrowid

    return jsonify({"id": new_id, "name": name, "phone": phone, "email": email}), 201

#  READ ALL  — GET /contacts
# this endpoint will return a list of all contacts in the database. It supports an optional "search" 
# query parameter to filter contacts by name or phone.   

@app.route("/contacts", methods=["GET"])
def get_contacts():
    search = request.args.get("search", "").strip()

    with get_db() as conn:
        if search:
            rows = conn.execute(
                "SELECT * FROM contacts WHERE name LIKE ? OR phone LIKE ?",
                (f"%{search}%", f"%{search}%")
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM contacts ORDER BY name").fetchall()

    contacts = [dict(row) for row in rows]
    return jsonify(contacts), 200

#  READ ONE  — GET /contacts/<id>
# this endpoint will return a single contact by its ID. If the contact does not exist, it will return a 404 error.

@app.route("/contacts/<int:contact_id>", methods=["GET"])
def get_contact(contact_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM contacts WHERE id = ?", (contact_id,)
        ).fetchone()

    if not row:
        return jsonify({"error": "Contact not found."}), 404

    return jsonify(dict(row)), 200

#  UPDATE  — PUT /contacts/<id>
# this endpoint will update an existing contact by its ID. It expects a 
# JSON payload with "name", "phone", and optionally "email". If the contact does not exist, it will return a 404 error.   

@app.route("/contacts/<int:contact_id>", methods=["PUT"])
def update_contact(contact_id):
    data = request.get_json()

    name  = data.get("name", "").strip()
    phone = data.get("phone", "").strip()
    email = data.get("email", "").strip()

    if not name or not phone:
        return jsonify({"error": "Name and phone are required."}), 400

    with get_db() as conn:
        result = conn.execute(
            "UPDATE contacts SET name=?, phone=?, email=? WHERE id=?",
            (name, phone, email, contact_id)
        )
        conn.commit()

    if result.rowcount == 0:
        return jsonify({"error": "Contact not found."}), 404

    return jsonify({"id": contact_id, "name": name, "phone": phone, "email": email}), 200

#  DELETE  — DELETE /contacts/<id>
# this endpoint will delete a contact by its ID. If the contact does not exist, it will return a 404 error.

@app.route("/contacts/<int:contact_id>", methods=["DELETE"])
def delete_contact(contact_id):
    with get_db() as conn:
        result = conn.execute(
            "DELETE FROM contacts WHERE id = ?", (contact_id,)
        )
        conn.commit()

    if result.rowcount == 0:
        return jsonify({"error": "Contact not found."}), 404

    return jsonify({"message": f"Contact {contact_id} deleted."}), 200

#  ENTRY POINT

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
