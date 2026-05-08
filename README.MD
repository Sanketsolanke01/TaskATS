# ATS - Applicant Tracking System

A Django REST API application for managing job postings, candidate applications, and notifications in an Applicant Tracking System (ATS).

## Features

- **Job Management**: Create and manage job postings with required skills
- **Candidate Management**: Store candidate information including name, email, and skills
- **Application Processing**: Handle job applications with automatic skill matching scoring
- **Notifications**: Track application notifications
- **REST API**: Built with Django REST Framework for easy integration

## Models

### Job
- `title`: Job title
- `skills_required`: Text field for required skills

### Candidate
- `name`: Candidate's name
- `email`: Candidate's email address
- `skills`: Candidate's skills

### Application
- `job`: Foreign key to Job
- `candidate`: Foreign key to Candidate
- `score`: Matching score (calculated automatically)
- `created_at`: Timestamp

### Notification
- `message`: Notification message
- `is_read`: Boolean flag for read status
- `created_at`: Timestamp

## API Endpoints

The application provides REST API endpoints for:

- `POST /create-job/`: Create a new job posting
- `POST /apply-job/`: Submit a job application (creates candidate and application)
- Additional endpoints for retrieving jobs, candidates, applications, and notifications

## Installation

1. Clone or navigate to the project directory:
   ```
   cd ats
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```
   python manage.py migrate
   ```

5. Start the development server:
   ```
   python manage.py runserver
   ```

6. Access the API at `http://127.0.0.1:8000/`

## Usage

### Creating a Job
Send a POST request to `/create-job/` with:
```json
{
  "title": "Software Engineer",
  "skills_required": "Python, Django, REST API"
}
```

### Applying for a Job
Send a POST request to `/apply-job/` with:
```json
{
  "job_id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "skills": "Python, Django, JavaScript"
}
```

The system will automatically calculate a matching score based on required vs. candidate skills.

## Technologies Used

- **Django**: Web framework
- **Django REST Framework**: API development
- **SQLite**: Database (default, can be changed in settings)
- **Python**: Programming language

## Configuration

- Database settings can be modified in `ats/settings.py`
- DEBUG mode is set to False by default
- Allowed hosts is set to ['*'] for development

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Use at your own discretion.
