# Django Todo List Application

A simple web application for task management built with Django.

## Features

- ✅ Create, edit, and delete tasks  
- 🏷️ Tagging system for better task organization  
- ⏰ Set deadlines for tasks  
- ✔️ Mark tasks as completed/incomplete  
- 📱 Responsive design  

## Technologies

- **Backend**: Django 5.2  
- **Frontend**: HTML, CSS, Bootstrap  
- **Database**: SQLite (default)  
- **Python**: 3.8+  

## Installation

1. Clone the repository:
```
git clone https://github.com/yourusername/py-todo-list.git
cd py-todo-list
```
   
2. Create a virtual environment:
```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
    pip install -r requirements.txt
```

4. Create environment file:
```
# Create .env file in project root
echo "SECRET_KEY=your-secret-key-here" > .env

Or generate a SECRET_KEY:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

5. Run migrations:
```bash
    python manage.py migrate
```

6. Start the server:
```bash
    python manage.py runserver
```

7. Open your browser and go to:
```
http://127.0.0.1:8000/
```

## Project Structure
```
py-todo-list/
├── todo_app/           # Main app
│   ├── models.py       # Task and Tag models
│   ├── views.py        # Views
│   └── urls.py         # URL routes
├── templates/          # HTML templates
├── static/             # Static files (CSS, JS)
└── requirements.txt    # Python dependencies
```

## Usage:

Home Page: View all tasks

Add Task: Create a new task with description, deadline, and tags

Manage Tags: Create and edit tags for task organization

Mark Tasks: Quickly mark tasks as completed / incomplete
