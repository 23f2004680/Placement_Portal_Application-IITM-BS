# 🎓 Placement Portal App

A full-stack Placement Portal Management System built using **Flask**, **Vue.js**, **SQLite**, and **SQLAlchemy**. The application streamlines the placement process by providing separate dashboards for **Admin**, **Companies**, and **Students**.

---

## Features

### 👨‍💼 Admin
- Admin Login
- View dashboard statistics
- Approve/Reject company registrations
- Approve/Reject placement drives
- Block/Restore students and companies
- Search students and companies
- View placement reports
- Monitor applications

### 🏢 Company
- Company Registration & Login
- Create and manage placement drives
- View applicants
- Schedule interviews
- Update application status
- Mark drives as completed
- Company dashboard with drive statistics

### 👨‍🎓 Student
- Student Registration & Login
- Update profile
- Upload resume link
- Browse active placement drives
- Search & filter drives
- Apply for placement drives
- View application history
- Student dashboard

---

# 🛠 Tech Stack

### Frontend
- Vue.js 3
- Vue Router
- Vite
- Bootstrap Icons
- Font Awesome

### Backend
- Flask
- Flask RESTful
- Flask JWT Extended
- Flask SQLAlchemy
- Flask CORS

### Database
- SQLite

### Other Tools
- Redis
- Celery (Background Tasks)
- MailHog (Email Testing)

---

# 📂 Project Structure

```
Placement-Portal-App
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── admin_api.py
│   ├── company_api.py
│   ├── student_api.py
│   ├── application_api.py
│   ├── placementdrive_api.py
│   └── login_api.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── instance/
│   └── database.db
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/Placement-Portal-App.git
cd Placement-Portal-App
```

---

## 2. Backend Setup

Navigate to backend

```bash
cd backend
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r ../requirements.txt
```

Run backend

```bash
python main.py
```

Backend runs at

```
http://127.0.0.1:5000
```

---

## 3. Frontend Setup

Open another terminal

```bash
cd frontend
```

Install packages

```bash
npm install
```

Start development server

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# 🗄 Database

The project uses **SQLite**.

Database file is automatically created inside:

```
instance/database.db
```

---

# 🔐 Default Admin Login

```
Email:
admin@gmail.com

Password:
admin123
```

> Update the credentials in `backend/main.py` if required.

---

# 🔄 API Modules

- Login APIs
- Student APIs
- Company APIs
- Admin APIs
- Placement Drive APIs
- Application APIs

All APIs are built using **Flask RESTful** and secured using **JWT Authentication**.

---

# 👩‍💻 Author

**Pragya Verma**

IIT Madras BS Degree Program

---

# 📄 License

This project is developed for educational purposes.
