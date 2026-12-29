# IT Asset Helpdesk

An IT asset and helpdesk ticket system in Python, built step by step towards a full DevOps project.

**Status:** work in progress. The project structure is set up.

## Done so far

- `User` model with username, email, password, user ID, role and active status
- Login function that checks email, password and active status

## Planned features

- Separate menus for `admin` and `user`
- Password hashing (passwords are plain text for now, so test data only)
- Signup
- Asset management and assignment
- Support tickets
- PostgreSQL database
- Automated tests
- REST API with FastAPI
- Docker, CI/CD, deployment, logging and monitoring

## Project structure

```text
it-asset-helpdesk/
├── app/
│   ├── models/
│   │   └── user.py
│   └── services/
│       └── auth_service.py
├── tests/
├── .gitignore
└── README.md
```

## Setup

```bash
git clone https://github.com/subhojit07Das/it-asset-helpdesk.git
cd it-asset-helpdesk
python3 -m venv .venv
source .venv/bin/activate
```
