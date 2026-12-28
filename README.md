# IT Asset Helpdesk

An IT asset and helpdesk ticket system in Python, built step by step towards a full DevOps project.

**Status:** work in progress. The project structure is set up.

## Planned features

- Signup and login with `admin` and `user` roles
- Password hashing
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
│   ├── models/      # data classes, such as User
│   └── services/    # business rules, such as login
├── tests/
├── .gitignore
└── README.md
```