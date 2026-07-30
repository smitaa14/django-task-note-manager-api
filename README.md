# Task & Note Manager REST API

A production-ready Django REST API for managing personal tasks and notes with token authentication, advanced filtering, and OpenAPI documentation.

## Features

- **Authentication**: Token-based auth ensuring complete user data isolation.
- **Task Management**: Full CRUD capabilities for task items with priority levels and status tracking.
- **Notes Management**: Daily note-taking attached to authenticated user accounts.
- **Filtering & Search**: Integrated `django-filter` to filter tasks by priority, status, and search query strings.
- **Interactive Documentation**: Automated Swagger UI and Redoc interactive endpoints using `drf-spectacular`.
- **Automated Testing**: Unit tests covering API security, permissions, and models.

## Tech Stack

- **Backend**: Python, Django 6, Django REST Framework (DRF)
- **Database**: SQLite
- **Documentation**: Swagger UI / Redoc via `drf-spectacular`
- **Authentication**: DRF Token Authentication

## Quick Setup

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/smitaa14/django-task-note-manager-api.git](https://github.com/smitaa14/django-task-note-manager-api.git)
   cd django-task-note-manager-api
