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

### 🏠 Home Page

![Home](assets/Screenshot%20(871).png)
![Home](assets/Screenshot%20(872).png)
![Home](assets/Screenshot%20(883).png)

---

### 🛒 Program Listing

![Programs](assets/Screenshot%20(873).png)

---

### 📄 Program Detail Page

![Program Detail](assets/Screenshot%20(880).png)

---

### 🔐 Signup Page

![Signup](assets/Screenshot%20(882).png)

---

### 🔐 Login Page

![Login](assets/Screenshot%20(881).png)

---

### 👤 Client Dashboard (My Enrollments)

![Client Dashboard](assets/Screenshot%20(879).png)

---

### 🧑‍🔧 Trainer Dashboard

![Trainer Dashboard](assets/Screenshot%20(874).png)

---

### ➕ Create Program

![Create Program](assets/Screenshot%20(876).png)

---

### 📋 My Programs (Provider)

![My Programs](assets/Screenshot%20(875).png)

---

### ✏️ Edit Program

![Edit Program](assets/Screenshot%20(877).png)

---

### ❌ Delete Program

![Delete Program](assets/Screenshot%20(878).png)

---

### 🧑‍🏋️ Trainer Profile Creation

![Trainer Profile](assets/Screenshot%20(885).png)

---

### ⚙️ Admin Panel

![Admin Panel](assets/Screenshot%20(884).png)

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
