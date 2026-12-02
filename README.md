# Zecpath Backend

A Django-based backend project developed as part of the Zecpath internship. This project demonstrates Django fundamentals, database models, REST API development, project structure, and automated testing.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman
- Git and GitHub

## Project Structure

```text
core/
    migrations/
    admin.py
    models.py
    serializers.py
    services.py
    utils.py
    tests.py
    urls.py
    views.py

day3/
    settings.py
    urls.py
    wsgi.py

.env
.env.example
.gitignore
manage.py
requirements.txt
README.md
```

## Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/antonyshalwin-alt/zecpath-backend.git
   ```

2. Navigate to the project directory:

   ```bash
   cd zecpath-backend
   ```

3. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file using `.env.example` as a reference.

6. Apply migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the server:

   ```bash
   python manage.py runserver
   ```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home API |
| GET | `/api/jobs/` | Retrieve all jobs |
| POST | `/api/jobs/create/` | Create a new job |
| GET | `/api/users/` | Retrieve users |

## Example: Create a Job

**POST** `/api/jobs/create/`

```json
{
    "title": "Django Developer",
    "description": "Develop REST APIs using Django"
}
```

## Testing

Run automated tests:

```bash
python manage.py test core
```

The tests cover job creation and job-title formatting.

## Git Branch

Development work is maintained on the `dev` branch.