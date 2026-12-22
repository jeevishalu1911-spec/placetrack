# PlaceTrack

Live demo: https://jeevishalu.pythonanywhere.com/

## Screenshots

### Login
![Login](screenshots/login.img)

### Applications list
![List](screenshots/list.img)

### Dashboard
![Dashboard](screenshots/dashboard.img)

A Django web app to track placement and internship applications in one place.

## Features
- User registration, login and logout
- Add, edit, delete applications (company, role, status, dates, deadline, notes)
- Per-user data: each user sees only their own applications
- Search by company or role, and filter by status
- Dashboard with status chart, summary cards and upcoming deadlines

## Tech Stack
- Python, Django
- SQLite
- Bootstrap 5, Chart.js

## Run Locally
1. Clone the repo:
   `git clone https://github.com/jeevishalu1911-spec/placetrack.git`
2. Go to the folder and create a virtual environment:
   `py -m venv venv`
3. Activate it:
   `venv\Scripts\activate`
4. Install packages:
   `pip install -r requirements.txt`
5. Create the database:
   `py manage.py migrate`
6. Start the server:
   `py manage.py runserver`
7. Open `http://127.0.0.1:8000/`

## Screenshots
(Add screenshots here)

## Author
JEEVITHA.K - 3rd year IT student