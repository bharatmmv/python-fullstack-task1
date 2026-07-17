# User Management Web Application

## Project Overview

This project is a simple User Management Web Application developed using Python Flask, HTML, CSS, and SQLite.

The application allows users to:

- Add user details
- Store user information in SQLite database
- View all users in a table

---

## Project Flow

1. User opens the application.
2. User enters Name and Email.
3. User clicks the "Add User" button.
4. Flask receives the data using POST request.
5. Flask stores the data in SQLite database.
6. The application fetches all user records.
7. All users are displayed in a table.

---

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- SQLite
- VS Code

---

## Project Structure

```
python-fullstack-task1/
│
├── app.py
├── database.db
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

---

## How to Run

1. Install Flask

```
pip install flask
```

2. Run the application

```
python app.py
```

3. Open browser

```
http://127.0.0.1:5000
```

---

## Output

The application allows users to:

- Add new users
- Store user details permanently
- Display all users in a table