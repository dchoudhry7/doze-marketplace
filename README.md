# 🏋️ Doze — Fitness Coaching Platform

Doze is a full-stack web application built using Django that connects users with fitness trainers.
Users can explore and enroll in structured fitness programs, while trainers can create and manage their own offerings.

This project demonstrates real-world backend concepts like role-based access, CRUD operations, authentication, and scalable design.

---

## 🚀 Features

### 👤 Client (User)

* Browse all available programs (even without login)
* View detailed program information
* Enroll in programs
* Track enrolled programs

---

### 🧑‍🏋️ Provider (Trainer)

* Create trainer profile
* Create fitness programs
* Edit/Delete programs
* View enrolled clients

---

### 🛠️ Admin

* Manage users via Django Admin
* Approve trainers
* Monitor platform activity

---

## 🧠 Tech Stack

* **Backend:** Django
* **Frontend:** HTML, CSS, Bootstrap
* **Database:** SQLite (default)
* **Authentication:** Django built-in auth system

---

## 📸 Screenshots

> 📌 Place all screenshots inside a folder named `screenshots/`

---

### 🏠 Home Page

![Home](screenshots/home.png)

---

### 🛒 Program Listing

![Programs](screenshots/program_list.png)

---

### 📄 Program Detail Page

![Program Detail](screenshots/program_detail.png)

---

### 🔐 Signup Page

![Signup](screenshots/signup.png)

---

### 🔐 Login Page

![Login](screenshots/login.png)

---

### 👤 Client Dashboard (My Enrollments)

![Client Dashboard](screenshots/my_enrollments.png)

---

### 🧑‍🔧 Trainer Dashboard

![Trainer Dashboard](screenshots/trainer_dashboard.png)

---

### ➕ Create Program

![Create Program](screenshots/create_program.png)

---

### 📋 My Programs (Provider)

![My Programs](screenshots/my_programs.png)

---

### ✏️ Edit Program

![Edit Program](screenshots/edit_program.png)

---

### ❌ Delete Program

![Delete Program](screenshots/delete_program.png)

---

### 🧑‍🏋️ Trainer Profile Creation

![Trainer Profile](screenshots/trainer_profile.png)

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/doze.git
cd doze
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Apply migrations

```bash
python manage.py migrate
```

---

### 5. Run server

```bash
python manage.py runserver
```

---

### 6. Open in browser

```
http://127.0.0.1:8000/
```

---

## 🧩 Project Structure

```
doze/
│
├── app/
│   ├── models.py
│   ├── views.py
│   ├── templates/
│   └── urls.py
│
├── static/
│   └── styles/css/style.css
│
├── media/
├── screenshots/
├── manage.py
└── README.md
```

---

## 🔐 Authentication Flow

* Users can sign up as:

  * Client
  * Provider
* Role-based access control is implemented
* Providers must be approved before accessing certain features

---

## 🧠 Key Concepts Used

* Custom User Model (`AbstractUser`)
* Role-based authorization
* One-to-One & ForeignKey relationships
* CRUD operations (Create, Read, Update, Delete)
* Django messages framework
* Template inheritance
* Bootstrap UI integration
* Media handling (optional)

---

## 🚀 Future Improvements

This project is designed to be scalable and extensible.

### 🔥 Backend

* Django REST Framework (API development)
* JWT Authentication
* Search & filtering
* Pagination

---

### 🎨 Frontend

* React integration
* Advanced UI/UX design
* Fully responsive layout

---

### ⭐ Features

* Reviews & ratings system
* Progress tracking dashboard
* Notifications system
* Payment integration

---

## 📌 Notes

* SQLite is used for development
* Media files are not tracked in Git
* Designed for learning + portfolio showcase

---

## 👨‍💻 Author

Dhairya Choudhry
GitHub: https://github.com/dchoudhry7

---

## ⭐ Show Your Support

If you like this project:

* Star ⭐ the repository
* Fork it
* Build your own version

---

## 🧠 Summary

This project demonstrates:

* Full-stack Django development
* Role-based access control
* Clean architecture and modular design
* Scalable backend logic ready for API transition

---
