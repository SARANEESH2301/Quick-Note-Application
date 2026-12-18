# Quick Note Application

A simple one-page note-taking app built with Flask, SQLite, HTML, CSS, and JavaScript Fetch API.

## Features

- Create and save notes without reloading the page.
- Store notes persistently in a local SQLite database.
- Load notes as JSON, newest first.
- Reject empty notes on the server.
- Display saved notes and their creation time.

## Project structure

```text
quick-note-app/
├── app.py
├── notes.db              # Created automatically when the app starts
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── script.js
    └── style.css
```

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

### 1. Open the project folder

```bash
cd quick-note-app
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Flask

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

The SQLite database and `notes` table are created automatically on startup.

### 5. Open the app

Visit:

```text
http://127.0.0.1:5000
```

## API endpoints

### `GET /notes`

Returns all notes as JSON, newest first.

Example response:

```json
[
  {
    "id": 2,
    "text": "Second note",
    "created_at": "2026-12-17 12:00:00"
  }
]
```

### `POST /notes`

Creates a note. Send JSON with a `text` property.

Example request body:

```json
{
  "text": "Remember to finish my project."
}
```

A successful request returns the saved note with HTTP status `201`. An empty or whitespace-only note returns HTTP status `400`:

```json
{
  "error": "Note cannot be empty."
}
```

## Database

SQLite stores notes in `notes.db` with this schema:

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Notes

- Keep the terminal running while using the app.
- Press `Ctrl + C` in the terminal to stop the server.
- `notes.db` is created in the project directory and keeps notes between runs.
- Flask debug mode is enabled for local development. Turn it off before deploying publicly.
