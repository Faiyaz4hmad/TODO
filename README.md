# Task Manager App (Django & Raw SQL)

This is a clean, practical Todo List application built with Django. It was developed to demonstrate a solid understanding of web fundamentals, RESTful APIs, and direct database management without relying too heavily on high-level abstractions like an ORM.

## Why this project?

The main goal here was to build something robust and maintainable while sticking to the basics. instead of using the standard Django ORM, I chose to work with **raw SQL queries**. This approach shows how data flows through the system and ensures the application stays lightweight.

### Key Highlights:
- **Full CRUD Support**: Manage tasks seamlessly via the web UI or our REST API.
- **Direct DB Control**: All database operations are handled using `db_utils.py` and raw SQL.
- **Clean UI**: A responsive, modern interface built with CSS Grid and Flexbox.
- **Error Resilient**: Comprehensive logging and error handling to catch issues before they reach the user.
- **Fully Tested**: A complete test suite covering the API and core logic.

---

## Getting Started

Follow these steps to get the project running on your local machine.

### 1. Grab the code
```bash
git clone <repository-url>
cd Todo/TODO
```

### 2. Set up your environment
It's always best to use a virtual environment to keep things clean.
```bash
# Create the environment
python3 -m venv venv

# Activate it
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. Install what's needed
You can install all dependencies at once using the requirements file:
```bash
pip install -r requirements.txt
```
Alternatively, you can install Django manually:
```bash
pip install django
```

### 4. Initialize everything
First, make sure there's a place for logs:
```bash
mkdir -p logs
```
The database will set itself up automatically the first time you run the server, but it's a good habit to run migrations for Django's internal needs:
```bash
python manage.py migrate
```

### 5. Launch
```bash
python manage.py runserver
```
You can now access the app at `http://127.0.0.1:8000/`.

---

## How it's built

- **Backend**: Python/Django.
- **Frontend**: Vanilla JavaScript and custom CSS (no heavy frameworks).
- **Database**: SQLite (managed via raw SQL).
- **Organization**:
  - `tasks/db_utils.py`: This is where the SQL magic happens.
  - `tasks/views.py`: Logic for both page rendering and the API.
  - `tasks/static/`: Houses all our styling and frontend scripts.

---

## API Quick Start

If you want to interact with the tasks programmatically, the API is available at `/api/tasks/`.

**Check all tasks:**
```bash
curl http://localhost:8000/api/tasks/
```

**Add a new task:**
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Review the code",
    "description": "Go through the new README",
    "due_date": "2024-12-31",
    "status": "pending"
  }'
```

For more details, check out [API_DOCS.md](API_DOCS.md).

---

## Running Tests

I've included a suite of tests to make sure everything works as expected. To run them:
```bash
python manage.py test tasks
```

---

## Final Thoughts

This project was a great way to dive deeper into how Django handles requests and how to manage data directly at the SQL level. It's built to be simple, efficient, and easy to extend.

**Author**: [Your Name/Contact]

