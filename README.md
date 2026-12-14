# HIT University-Wide Feedback Management System

## 1. Project Overview

The HIT University-Wide Feedback Management System is a centralised platform designed to improve how feedback is collected, managed, monitored and analysed within Harare Institute of Technology (HIT).

The system will allow students, staff and visitors to submit feedback anonymously or with identification. Relevant university departments will be able to manage feedback, provide responses and monitor issues within their respective areas.

The system aims to improve communication, accountability, transparency and decision-making through organised feedback management.

## 2. Project Objectives

- Provide a centralised platform for collecting university-wide feedback.
- Support both anonymous and identified feedback submissions.
- Enable departments to receive and manage relevant feedback.
- Improve communication between the university and its stakeholders.
- Provide administrators with feedback monitoring and reporting capabilities.
- Support data-driven decision-making through feedback analysis.

## 3. Target Users

- Students
- Academic staff
- Non-academic staff
- Visitors
- Department administrators
- System administrators

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python / Django |
| API | Django REST Framework |
| Database | PostgreSQL |
| Data visualisation | Chart.js |
| Version control | Git and GitHub |

## 5. Project Structure

```text
HIT-FEEDBACK-SYSTEM/
│
├── backend/
│   └── README.md
│
├── frontend/
│   └── README.md
│
├── docs/
│
├── .gitignore
└── README.md
```

## 6. Development Setup

### Prerequisites

Install the following tools:

- Git
- Python
- Node.js (LTS)
- PostgreSQL
- Visual Studio Code

### Clone the repository

```bash
git clone https://github.com/Staciegee/HIT-FEEDBACK-SYSTEM.git
cd HIT-FEEDBACK-SYSTEM
```

### Backend setup

Refer to [Backend Documentation](backend/README.md).

### Frontend setup

Refer to [Frontend Documentation](frontend/README.md).

## 7. Git Collaboration Guidelines

The project uses the following branching strategy:

- `main`: Stable project version.
- `develop`: Main integration branch.
- `feature/*`: Individual feature development branches.

All completed features should be submitted through Pull Requests targeting `develop`.

## 8. Security Guidelines

- Never commit `.env` files.
- Never upload passwords or private API keys.
- Do not commit Python virtual environments.
- Do not commit `node_modules`.
- Use environment variables for sensitive configuration.

## 9. Project Team

Developed collaboratively by Software Engineering students at Harare Institute of Technology.

## 10. Repository

GitHub: https://github.com/Staciegee/HIT-FEEDBACK-SYSTEM