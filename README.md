# 📇 Contacts Management System (React + Django)

A full-stack CRUD application built using **React** for the frontend and **Django** for the backend with **SQLite** as the database.  
The project allows users to **Create, Read, Update, and Delete contacts**.

---

## 🛠 Tech Stack

### Frontend
- React.js
- JavaScript (ES6)
- Axios
- HTML & CSS

### Backend
- Django (Pure Django, No DRF)
- SQLite (Default Django DB)

---

## 📁 Project Structure

# 📇 Contacts Management System (React + Django)

A full-stack CRUD application built using **React** for the frontend and **Django** for the backend with **SQLite** as the database.  
The project allows users to **Create, Read, Update, and Delete contacts**.

---

## 🛠 Tech Stack

### Frontend
- React.js
- JavaScript (ES6)
- Axios
- HTML & CSS

### Backend
- Django (Pure Django, No DRF)
- SQLite (Default Django DB)

---

## 📁 Project Structure
assignment/
├── contacts-frontend/ # React Frontend
│ ├── src/
│ ├── public/
│ ├── package.json
│ └── ...
│
└── backend/ # Django Backend
├── manage.py
├── backend/
├── contacts/
└── db.sqlite3

---

## 🚀 Features

- Add new contacts
- View all contacts
- Update existing contacts
- Delete contacts
- React frontend connected to Django backend using JSON APIs
- SQLite database for data persistence

---

## ⚙️ Backend Setup (Django)

### 1️⃣ Navigate to backend folder
```bash
cd backend


2️⃣ Install Django (if not installed)
pip install django

3️⃣ Run migrations
python3 manage.py makemigrations
python3 manage.py migrate

4️⃣ Start the Django server
python3 manage.py runserver 

The backend server will be running at `http://127.0.0.1:8000`
---
## ⚙️ Frontend Setup (React)
### 1️⃣ Navigate to contacts-frontend folder
```bash
cd contacts-frontend
### 2️⃣ Install dependencies
```bash
npm install
### 3️⃣ Start the React development server
```bash
npm start
The frontend server will be running at `http://localhost:3000`
---
## 📝 Usage
- Open your browser and go to `http://localhost:3000`
- Use the interface to add, view, edit, and delete contacts.
- The frontend communicates with the backend API to perform CRUD operations.
- Ensure both the React frontend and Django backend servers are running simultaneously.


🔗 React ↔ Django Connection

React communicates with Django using Axios.

Example API file:
import axios from "axios";

const API = "http://127.0.0.1:8000/api/contacts/";

export const fetchContacts = () => axios.get(API);
export const createContact = (data) => axios.post(API, data);
export const updateContact = (id, data) =>
  axios.put(`${API}${id}/`, data);
export const deleteContact = (id) =>
  axios.delete(`${API}${id}/`);

🧪 How to Test

Start Django backend

Start React frontend

Open browser → http://localhost:3000

Perform CRUD operations (Add / Edit / Delete contacts)

🎯 Learning Outcomes

Understanding full-stack architecture

React state management and API integration

Django models and JSON-based views

SQLite database usage

Git & project structuring

Author

Rahul Maurya
B.Tech (AIML) Student

