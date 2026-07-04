# 🚀 StudentOS AI

<div align="center">

### AI-Powered Career Operating System for Students & Fresh Graduates

Helping students discover opportunities, optimize resumes, prepare for interviews, and manage their placement journey with AI.


---

## 🌐 Live Demo
https://drive.google.com/file/d/1FiDy7_vQc0Z1Bu2100LyjHMJhJuY4loQ/view?usp=sharing

### 🚀 Frontend
**Live Website:** https://studentos-ai-platform-gules.vercel.app

### ⚡ Backend API
**API Base URL:** https://studentos-ai-platform-z729.onrender.com

### 📚 API Documentation (Swagger)
**API Docs:** https://studentos-ai-platform-z729.onrender.com/docs

---

![React](https://img.shields.io/badge/React-18-blue?logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10-yellow?logo=python)
![MongoDB](https://img.shields.io/badge/MongoDB-Database-green?logo=mongodb)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-blue?logo=google)
![License](https://img.shields.io/badge/License-MIT-success)

</div>

---

# 📖 Overview

Finding internships, jobs, hackathons, and career opportunities has become increasingly difficult for students. Information is scattered across multiple platforms, eligibility is often unclear, and many students struggle to identify the right opportunities or prepare effectively.

**StudentOS AI** solves this problem by bringing everything into a single AI-powered platform.

From resume analysis to interview preparation, opportunity discovery, application tracking, and AI career guidance, StudentOS AI acts as a complete career companion for students.

---

# 🎯 Problem Statement

Students today often face challenges such as:

- Spending hours searching across multiple job platforms
- Applying without knowing eligibility
- Missing important opportunities
- Weak resume optimization
- Lack of interview preparation
- Difficulty tracking multiple applications
- Not knowing which skills to improve

StudentOS AI addresses these challenges using Artificial Intelligence and automation.

---

# ✨ Key Features

## 🔐 Secure Authentication

- JWT Authentication
- Secure Login & Registration
- Protected API Routes

---

## 📄 AI Resume Intelligence

Upload your resume and let AI automatically extract:

- Skills
- Education
- Projects
- Experience
- Certifications
- Graduation Year
- CGPA
- Target Roles

Powered by **Google Gemini AI**.

---

## 💼 Live Opportunity Discovery

Fetches real internship and job opportunities using **JSearch API**.

Supports opportunities including:

- Software Engineer
- Backend Developer
- Python Developer
- AI Engineer
- Machine Learning Engineer
- Data Science
- Freshers Hiring

---

## 🎯 AI Opportunity Match Score

StudentOS AI compares your resume with each opportunity and generates:

- Match Score
- Skill Match Analysis
- Missing Skills
- Improvement Suggestions
- AI Recommendation

---

## 📑 ATS Resume Analyzer

Analyze any Job Description and receive:

- ATS Resume Score
- Missing Keywords
- Missing Skills
- Resume Improvement Suggestions
- Strong Resume Sections

---

## 🎤 AI Interview Preparation

Automatically generates personalized:

- Technical Questions
- HR Questions
- Resume Questions
- Project-based Questions

---

## 🤖 Career Copilot

An AI-powered career assistant capable of helping students with:

- Resume Guidance
- Career Advice
- Placement Preparation
- Interview Queries
- Learning Recommendations

---

## 📌 Application Tracker

Track every application using a Kanban-style board.

Stages include:

- Saved
- Applied
- Assessment
- Interview
- Shortlisted
- Offer

---

## 📊 Personalized Dashboard

Visualize your career progress with:

- Profile Completion
- Top Recommended Opportunities
- Skill Gap Analysis
- Daily AI Priorities
- Application Statistics

---

# 🏗️ System Architecture

```
                React Frontend
                      │
              REST API Requests
                      │
               FastAPI Backend
        ┌─────────────┼─────────────┐
        │             │             │
   Gemini AI      MongoDB      JSearch API
        │             │             │
 Resume Parsing   User Data    Live Opportunities
 Match Score      Applications
 Interview Prep   Chat History
```

---

# 🛠 Tech Stack

## Frontend

- React.js
- Tailwind CSS
- Axios
- React Router

## Backend

- FastAPI
- Python
- JWT Authentication
- Motor
- Bcrypt

## Database

- MongoDB

## AI

- Google Gemini API

## External APIs

- JSearch API

---

# 📂 Project Structure

```
StudentOS-AI
│
├── backend
│   ├── server.py
│   ├── ai_service.py
│   ├── job_service.py
│   ├── requirements.txt
│   └── tests
│
├── frontend
│   ├── src
│   ├── components
│   ├── pages
│   ├── hooks
│   └── package.json
│
├── memory
├── tests
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Chanchal2004/studentos-ai-platform.git

cd studentos-ai-platform
```

---

## Backend Setup

```bash
cd backend

pip install -r requirements.txt

uvicorn server:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm start
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend directory.

```env
MONGO_URL=

DB_NAME=

JWT_SECRET=

GOOGLE_API_KEY=

JSEARCH_API_KEY=

JSEARCH_HOST=
```

---

# 📸 Screenshots

| Dashboard | Opportunities |
|------------|---------------|
| Add Screenshot | Add Screenshot |

| Resume Parser | JD Analyzer |
|---------------|-------------|
| Add Screenshot | Add Screenshot |

| Copilot | Tracker |
|----------|----------|
| Add Screenshot | Add Screenshot |

---

# 🚀 Future Scope

- AI Resume Builder
- Voice-based Mock Interviews
- LinkedIn Profile Analysis
- AI Learning Roadmaps
- Scholarship Discovery
- Hackathon Recommendation Engine
- Email Notifications
- Personalized Placement Planner

---

# 🌟 Why StudentOS AI?

StudentOS AI is designed to simplify the placement journey for students by combining AI-powered resume analysis, career guidance, opportunity discovery, interview preparation, and application management into one unified platform.

Instead of switching between multiple websites and tools, students can manage their entire career journey from a single intelligent dashboard.

---

# 👨‍💻 Author

**Chanchal Chaudhary**

B.Tech – Computer Science & Engineering

GitHub:
> https://github.com/Chanchal2004

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

Your support motivates future improvements and helps more students discover the project.

---

# 📄 License

This project is licensed under the MIT License.

---

<div align="center">

### 🚀 StudentOS AI

**Your AI-Powered Career Companion for Smarter Placements**

Made with ❤️ by **Chanchal Chaudhary**

</div>
