Task Management Ecosystem (FastAPI, SQLite & Frontend Client)
This repository contains a modular Task Management application engineered with FastAPI and SQLite, utilizing SQLAlchemy as the Object-Relational Mapper (ORM). Designed as a production-ready portfolio piece, this project demonstrates industry practices in backend architectural patterns, asynchronous HTTP routing, relational data persistence, data validation, and server-side pagination.

The ecosystem provides three decoupled methods for system interaction:

REST API Gateway: Core backend services with an integrated OpenAPI compliance interface.

Web Client Client: A lightweight, asynchronous interface built with native HTML5, CSS3, and ECMAScript JavaScript that communicates with the API via the Fetch API.

CLI Client: A dedicated Python command-line utility for automated script-based interactions with the server endpoints.

Technical Specifications
Full CRUD Implementation: Atomic operations for creating, retrieving, updating, and deleting task resources.

Data Persistence Layer: Mapped relational schemas utilizing SQLAlchemy ORM with a localized SQLite engine.

Server-Side Pagination: Data stream optimization leveraging URL query parameters (limit and offset) to control payload sizes.

Automated Documentation: Instant OpenAPI-compliant interface powered by Swagger UI for runtime endpoint inspection.

Data Validation: Strict inbound and outbound payload compliance enforcement utilizing Pydantic schemas.

Project Architecture
Plaintext
├── app/                # Core Application Package (FastAPI Backend)
│   ├── database.py     # SQLAlchemy configuration, engine initialization, and session factories
│   ├── main.py         # Application entry point, middleware definitions, and router initialization
│   ├── models.py       # ORM entity schemas mapping to the SQLite database instance
│   └── schemas.py      # Pydantic core models for request validation and response serialization
├── frontend/           # Client-side user interface (Decoupled HTML, CSS, JS)
├── tests/              # Automated unit and integration testing suite powered by PyTest
├── cli.py              # Single-file command-line interface script
├── requirements.txt    # Defined project third-party dependencies
└── tasks.db            # Local SQLite database file (Instantiated automatically at runtime)
Installation and Environment Setup
Prerequisites
Python 3.10 or higher.

An active shell environment (Bash, PowerShell, or Command Prompt).

Step 1: Clone the Repository
Clone the project structure to your local workstation:

Bash
git clone <repository-url>
cd task-manager-fastapi
Step 2: Dependency Resolution
Install the required architectural and runtime dependencies specified in the manifest file:

Bash
pip install -r requirements.txt
Execution Guide
1. Backend Server Initialization (FastAPI)
To ensure Python preserves the global package context and resolves internal relative module imports properly, the ASGI server must be executed directly from the root directory of the repository using Python's module routing system:

Bash
python -m uvicorn app.main:app --reload
Upon successful initialization, the Uvicorn worker process will begin listening for incoming HTTP traffic at the local loopback address: http://127.0.0.1:8000.

2. Runtime API Inspection and Testing
FastAPI automatically compiles and exposes a structured Swagger UI environment. To interactively test and execute queries against the live server endpoints, open a web browser and navigate to the following URL target:

Plaintext
http://127.0.0.1:8000/docs
3. Serving the Client Interface
To access the graphical user interface layer:

Open the file system directory named frontend/.

Execute or open the index.html file using a modern web browser.

Note: The backend ASGI service must remain active concurrently in its dedicated terminal process. The frontend client executes entirely on the client side and relies on asynchronous HTTP channels to synchronize states with the SQLite database.