# 🚀 Smart Staffing CRM Project Documentation

## 🎯 Overview

This project implements a small-scale, decoupled Customer Relationship Management (CRM) system designed to track leads, contacts, correspondence, and historical changes (Audit Trail) for a staffing agency.

The application adheres to modern decoupled architecture principles by separating the API and the UI, relying on **Docker Compose** for environment orchestration.

## 🌟 Technical Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Backend / API** | **Django REST Framework (DRF)** (Python) | Core business logic, data validation, permissions, and serving all data via REST API (JSON). |
| **Frontend / UI** | **Vue.js 3 + Vite** (JavaScript) | Dynamic user interface, consumes the API, handles routing and presentation. |
| **Asynchronous Queue**| **Celery + Redis** | Schedules **Reminders** and handles long-running background tasks. |
| **Authentication** | **JWT (Simple JWT)** | Stateless, token-based authentication with **Manager** and **Agent** roles. |
| **Containerization**| **Docker Compose** | Manages multi-service development environment (5 containers). |

---

## ⚙️ Prerequisites

To run this application, you only need **Docker Desktop** installed, as it handles the operating system environment, Python/Node dependencies, and service orchestration.

## ⬇️ Setup and Running the Project

The entire environment is managed by the `docker-compose.yml` file located in the repository root.

### Step 1: Clone the Repository and Navigate

```bash
git clone https:github.com/Cnnb01/Smart-Staffing-CRM-Project.git
cd Smart-Staffing-CRM-Project
```

### Step 2: Build and Launch Services
```bash
docker compose up --build
```

## 💻 Local Development Environment Setup (For IDEs and Linters)

Your main runtime environment is Docker, but for local code editing, linting, and static analysis (like Pyright), you need a local Python environment with dependencies installed.

### 1. Create and Activate Virtual Environment (If not present)

While Docker runs the final code, creating a local environment (`venv`) is necessary for IDEs like VS Code to resolve imports and provide smart autocompletion.

```bash
# Create the environment (if not already done)
python3 -m venv venv

# Activate the environment
source venv/bin/activate
```
### Step 3: Initial Database Setup
#### Run Migrations (Create all tables):
##### # Note: Use your actual backend container name if different from 'backend-1'
```bash
docker exec -it smart-staffing-crm-project-backend-1 python manage.py migrate
```

#### Create Superuser (Admin Account):
```bash
docker exec -it smartstaffingassessment-backend-1 python manage.py createsuperuser
```

### Step 4: Configure Roles and Permissions (Django Admin)
Your custom permissions rely on the exact group names "Manager" and "Agent" being present in the database.

Access Admin Dashboard: Navigate to http://localhost:8000/admin/ in your browser and log in using the superuser account created in Step 3.

Create Groups:

Navigate to Groups and create a new group named Manager. Grant this group all available permissions.

Create a second group named Agent. Grant this group only add and change permissions on Leads/Contacts/Notes, but no delete permissions.

Assign Users:

Navigate to Users. Create a new user (e.g., agent1). Assign them only to the Agent group.

Assign your superuser (e.g., admin) to the Manager group.

#### Access the Application
```bash
Frontend UI: http://localhost:5173/
Backend API:   http://localhost:8000/api/
```

## 🔑 Key Features Implemented
The project successfully delivers on all core assessment requirements:

JWT Authentication & Permissions: Manager (Full Access) and Agent (Restricted Access) roles are enforced.

Filtering & Search: The /api/leads/ endpoint supports complex filtering by status, owner (ID), and custom search functionality.

Celery Reminders: The application uses Celery for scheduling asynchronous Reminders, demonstrating decoupled processing.

Audit Trail: Creation and update events on Leads and Contacts are automatically logged via Django Signals, exposed at the /api/audit-logs/ endpoint.

## Maintenance and Troubleshooting

##### docker compose stop - Stops all running containers without deleting data.

##### docker compose downStops and removes containers and network, preserving the local db.sqlite3 file.

##### docker compose logs -fStreams the combined logs from all running services (essential for debugging).

##### docker exec -it <name> bashGives you a command line shell inside a container (e.g., to run migrations or pip install).
