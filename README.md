# AIngle

AIngle is a full‑stack experimental platform designed to explore **AI‑assisted image analysis workflows** with a modern, scalable architecture. The project combines a **FastAPI backend**, a **React Native (Expo) mobile client**, and a clean development setup focused on clarity, extensibility, and real‑world engineering practices.

This repository is structured to support rapid prototyping, local development, and future production deployment while maintaining professional standards in code organization, dependency management, and security.

---

## 🚀 Project Overview

AIngle provides an API‑driven backend capable of handling image ingestion, analysis, and metadata storage, alongside a mobile client that consumes these APIs. The system is intentionally modular, allowing individual components (backend, mobile, analysis logic) to evolve independently.

### Core Goals
- Clean, modular backend architecture (FastAPI + SQLAlchemy)
- Image analysis support using Python imaging and numerical tools
- Mobile‑first client built with Expo / React Native
- Secure dependency management with audit tooling
- Clear separation between development and production concerns

---

## 🧱 Architecture

```
Aingle-main/
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── main.py         # Application entrypoint
│   │   ├── db.py           # Database models & session management
│   │   ├── routers/        # API route modules
│   │   │   └── analysis.py # Image / analysis endpoints
│   │   └── __init__.py
│   ├── requirements.txt    # Python dependencies
│   └── ...
│
├── mobile/                 # Mobile client
│   └── AIngleMobile/
│       ├── package.json
│       ├── package-lock.json
│       ├── app/            # Expo / React Native app source
│       └── ...
│
└── README.md               # Project documentation
```

---

## ⚙️ Backend

### Technology Stack
- **FastAPI** – High‑performance Python web framework
- **Uvicorn** – ASGI server
- **SQLAlchemy** – ORM & database abstraction
- **Pydantic** – Data validation & schemas
- **Pillow (PIL)** – Image processing
- **NumPy** – Numerical operations

### Backend Responsibilities
- Serve RESTful API endpoints
- Handle image uploads and processing
- Manage database persistence
- Provide health and diagnostics endpoints

### Health Check
The backend exposes a health endpoint for monitoring:

```
GET /health
```

Example response:
```json
{ "status": "healthy" }
```

---

## ▶️ Running the Backend (Local Development)

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 3. Start the development server

```bash
uvicorn backend.app.main:app --reload
```

The API will be available at:
```
http://127.0.0.1:8000
```

Interactive API documentation:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

---

## 📱 Mobile Application

### Technology Stack
- **Expo**
- **React Native**
- **Node.js / npm**

The mobile app is designed to interface directly with the FastAPI backend and is structured for future expansion (authentication, uploads, visualization, etc.).

### Running the Mobile App

```bash
cd mobile/AIngleMobile
npm install
npx expo start
```

You can then run the app on:
- iOS Simulator
- Android Emulator
- Physical device using Expo Go

---

## 🔒 Security & Dependency Management

This project actively monitors dependency security using:
- **GitHub Dependabot**
- **npm audit** (frontend)
- Controlled Python dependency versions

Recent security fixes include:
- Patching `qs` to `>=6.14.1`
- Patching `js-yaml` to `>=4.1.1`

All known vulnerabilities are currently resolved.

---

## 🧪 Development Notes

- The backend must be run via **Uvicorn**. Running `python main.py` directly will not start a server.
- Relative imports are handled via proper module execution.
- Temporary files (e.g. conflict backups) should not be committed.
- Virtual environments (`.venv`) and `node_modules` must be ignored in Git.

---

## 🗺️ Roadmap (Planned)

- Authentication & user management
- Persistent image storage (cloud‑ready)
- Expanded analysis pipelines
- Background task processing
- Production deployment configuration
- CI/CD integration

---

## 🤝 Contributing

This project currently targets internal development and experimentation. If contributions are added in the future, guidelines will be defined here.

---

## 📄 License

License information can be added here when the project moves toward public or production release.

---

## ✨ Status

**Current state:**
- Backend running and healthy
- Mobile app dependencies secured
- GitHub repository clean and synchronized

AIngle is now ready for active development and iteration.

