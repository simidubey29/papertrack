# 📚 PaperTrack – Institutional Document & Certificate Vault

### Secure Academic Document Management System

## 📌 Overview

PaperTrack is an institutional document and certificate management system designed to help users organize, store, track, and manage their academic documents in one centralized platform.

It provides a structured digital vault for academic records, including certificates, marksheets, registration details, and other important educational documents.

The platform aims to simplify academic document management and improve accessibility, organization, and application readiness.

## 🎯 Objectives

- Digitize academic document management.
- Maintain organized academic records.
- Track document verification status.
- Store important academic information.
- Provide a centralized document management interface.
- Improve document accessibility and organization.

## ✨ Key Features

- **Document Dashboard:** View total document records and category statistics.
- **Document Management:** Add and manage academic documents.
- **Verification Tracking:** Track pending, verified, and update-required documents.
- **Academic Information:** Maintain university, board, roll number, registration code, passing year, and score details.
- **Quick Copy Drawer:** Quickly access and copy stored academic information.
- **Demo Data:** Populate the interface with sample records.
- **Application Readiness:** View document readiness statistics.
- **User Authentication Backend:** Includes authentication-related backend modules.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend functionality |
| Tailwind CSS | UI styling |
| Font Awesome | Icons |
| Python | Backend development |
| FastAPI | REST API framework |
| MySQL | Database |
| SQLAlchemy | Database ORM |
| JWT | Authentication tokens |

## 📂 Project Structure

```text
papertrack-main/
│
├── backend/
│   ├── routes/
│   │   ├── auth_routes.py
│   │   └── document_routes.py
│   │
│   ├── auth.py
│   ├── database.py
│   ├── db_models.py
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── assets/
│   │   └── css/
│   │       └── style.css
│   │
│   ├── js/
│   │   ├── api.js
│   │   ├── app.js
│   │   └── config.js
│   │
│   └── index.html
│
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd papertrack-main
```

### 3. Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE papertrack_db;
```

Configure the backend `.env` file:

```env
DATABASE_URL=mysql+aiomysql://YOUR_USERNAME:YOUR_PASSWORD@localhost:3306/papertrack_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

Replace the username, password, and secret key with your own values.

### 4. Set Up Backend

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 5. Start Backend Server

```bash
uvicorn main:app --reload --port 8000
```

Backend URL:

```text
http://127.0.0.1:8000
```

### 6. Run Frontend

Open another terminal:

```bash
cd papertrack-main/frontend
python -m http.server 5500
```

Open the application:

```text
http://127.0.0.1:5500
```

## 🗄️ Database Design

PaperTrack uses MySQL with SQLAlchemy ORM.

### Users Table
- User ID
- Email
- Password
- Created At

### Documents Table
- Document ID
- User ID
- Title
- Category
- Sub-category
- Board / University
- Roll Number
- Registration Code
- Passing Year
- Score
- Verification Status
- File Data
- Created At
- Updated At

## 🔮 Future Enhancements

- Document upload and secure cloud storage.
- QR-based certificate verification.
- OCR-based document information extraction.
- Automated document verification.
- Email and notification integration.
- Advanced analytics and reporting.

## 👩‍💻 Project Information

**Project Name:** PaperTrack

**Domain:** Web Development | Academic Document Management

**Backend:** Python and FastAPI

**Database:** MySQL

---

⭐ If you find this project useful, consider giving the repository a star!

**PaperTrack – Your Academic Documents, Organized in One Place.**
