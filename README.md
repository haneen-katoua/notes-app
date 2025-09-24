# Notes App

This project contains a simple Django REST API for managing notes and a Flutter app to consume it.

## Backend (Django)
### How to run

cd backend
python manage.py migrate
python manage.py runserver

API Endpoints:
GET /api/notes/ → List all notes
POST /api/notes/ → Add a new note
GET /api/notes/<id>/ → Retrieve a note by ID
PUT /api/notes/<id>/ → Update a note completely
DELETE /api/notes/<id>/ → Delete a note


## Frontend (Flutter)

Features:
Fetch notes from API
Add a new note
Edit an existing note
Delete a note

### How to run

cd frontend
flutter pub get
flutter run -d chrome



Notes:
Make sure the API URL in ApiService matches your Django backend URL (default:http://127.0.0.1:8000/api/notes/).
The Flutter app automatically refreshes the notes list after any add, edit, or delete operation.
Requires Flutter 3+ for proper compatibility.

Requirements:
Python 3.10+, Django 4+
Flutter 3+
SQLite



