# 📒 Phonebook — Flask + SQLite CRUD App

A simple phonebook REST API with a built-in web UI.

---

## Setup & Run

```bash
# 1. Install Flask
pip install flask

# 2. Run the app
python app.py

# 3. Open in browser
# http://127.0.0.1:5000
```

---

## API Endpoints

| Method | Endpoint           | Description          |
|--------|--------------------|----------------------|
| GET    | /contacts          | Get all contacts     |
| GET    | /contacts?search=X | Search by name/phone |
| GET    | /contacts/<id>     | Get one contact      |
| POST   | /contacts          | Create a contact     |
| PUT    | /contacts/<id>     | Update a contact     |
| DELETE | /contacts/<id>     | Delete a contact     |

---

## Request Body (POST / PUT)

```json
{
  "name":  "Juan dela Cruz",
  "phone": "09171234567",
  "email": "juan@email.com"
}
```

- `name` and `phone` are **required**
- `email` is optional

---

## Example cURL Commands

```bash
# Create
curl -X POST http://127.0.0.1:5000/contacts \
  -H "Content-Type: application/json" \
  -d '{"name": "Juan", "phone": "09171234567"}'

# Read all
curl http://127.0.0.1:5000/contacts

# Search
curl http://127.0.0.1:5000/contacts?search=Juan

# Update
curl -X PUT http://127.0.0.1:5000/contacts/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Juan Updated", "phone": "09181234567"}'

# Delete
curl -X DELETE http://127.0.0.1:5000/contacts/1
```

---

## Project Structure

```
phonebook/
├── app.py              # Flask app — all routes + DB logic
├── requirements.txt    # Dependencies (just Flask)
├── phonebook.db        # Auto-created on first run
└── templates/
    └── index.html      # Web UI
```
