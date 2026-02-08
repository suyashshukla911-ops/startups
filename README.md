🚀 StartupOps – Full Stack Startup Management Platform

StartupOps is a full-stack web application designed to help founders and teams manage startups, users, and tasks in a structured and secure way.
It features authentication, protected routes, startup creation, and task management using modern web technologies.

🧩 Tech Stack
Frontend

Next.js (App Router)

TypeScript

Tailwind CSS

Fetch API

Protected Routes (Auth Guard)

Backend

FastAPI

SQLAlchemy

SQLite

JWT-based Authentication

CORS enabled for frontend-backend communication

✨ Features

🔐 User Authentication (Signup & Login)

🛡️ Protected Routes using JWT

🏢 Startup Creation & Management

✅ Task Creation linked to Startups

📊 Dashboard View

🚪 Secure Logout

⚡ FastAPI auto-generated API docs

📂 Project Structure
startupops/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   │   ├── users.py
│   │   ├── startup.py
│   │   └── tasks.py
│
├── startupops-frontend/
│   ├── app/
│   │   ├── login/
│   │   ├── signup/
│   │   ├── dashboard/
│   │   ├── startup/
│   │   └── tasks/
│   ├── components/
│   ├── lib/
│   ├── .env.local
│
└── README.md

⚙️ Environment Setup
Frontend .env.local
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000

▶️ How to Run the Project
1️⃣ Backend Setup
cd startupops
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt


Run the backend:

python -m uvicorn backend.main:app --reload


Backend runs on:

http://127.0.0.1:8000


API Docs:

http://127.0.0.1:8000/docs

2️⃣ Frontend Setup
cd startupops-frontend
npm install
npm run dev


Frontend runs on:

http://localhost:3000

🧪 Test Credentials (Example)
Signup
{
  "email": "founder@test.com",
  "password": "1234"
}

Login
{
  "email": "founder@test.com",
  "password": "1234"
}

🔒 Authentication Flow

User signs up / logs in

Backend returns JWT token

Token stored securely in frontend

Protected routes validate token

Unauthorized users are redirected to login

🛠️ Database Notes

SQLite is used for simplicity

Tables are auto-created on backend startup using:

Base.metadata.create_all(bind=engine)


No manual migrations required for development

🚀 Future Enhancements

Role-based access control (Admin / Founder / Member)

Alembic migrations

Refresh tokens

Notifications

Docker support

Cloud database integration

👨‍💻 Author

Suyash Shukla
Electronics & Computer Science
Full-Stack Developer | Automation & Systems Enthusiast

⭐ Final Note

This project demonstrates:

Real-world authentication

Clean backend architecture

Secure frontend-backend integration

Scalable design principles

If you like it, feel free to ⭐ the repo and connect!
