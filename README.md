# CareerNest – Job Portal

## Project Overview

CareerNest is a web-based job portal developed using Python and Django. It connects job seekers with recruiters through a simple and user-friendly platform.

Job seekers can create profiles, upload resumes, search for jobs, and apply for available positions. Recruiters can post job openings, manage their job listings, and review applications.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Version Control:** Git and GitHub
- **Development Tool:** PyCharm

## Features

### Job Seeker
- User registration and login
- Job seeker dashboard
- Create and edit user profiles
- Upload PDF resumes
- Search available jobs
- Filter jobs by location, company, and salary
- Apply for jobs
- Prevent duplicate job applications
- Track application status

### Recruiter
- Recruiter registration and login
- Recruiter dashboard
- Post new job openings
- View posted jobs
- Edit and delete job postings
- View received applications
- Accept or reject applications

### Security
- User authentication
- Role-based access control
- Recruiter ownership validation
- Login-required pages
- Protected environment variables

## Project Structure

```text
CareerNest/
│
├── .gitignore
├── README.md
│
└── backend/
    ├── accounts/
    ├── config/
    ├── jobs/
    ├── manage.py
    ├── requirements.txt
    └── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ramyayarraballi-droid/CareerNest.git
```

### 2. Open the Project

```bash
cd CareerNest/backend
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file inside the `backend` folder.

Add your own configuration:

```env
DJANGO_SECRET_KEY=your_django_secret_key
DJANGO_DEBUG=True
DB_NAME=careernest_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Do not upload your `.env` file to GitHub.

### 7. Create the PostgreSQL Database

Create a PostgreSQL database named:

```text
careernest_db
```

Make sure your database credentials match your `.env` configuration.

### 8. Apply Migrations

```bash
python manage.py migrate
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming
- Django web development
- Database integration using PostgreSQL
- Django models, views, forms, and templates
- User authentication and authorization
- CRUD operations
- Git and GitHub

## Author

Developed as a B.Tech project to demonstrate practical skills in Python, Django, frontend development, and database management.