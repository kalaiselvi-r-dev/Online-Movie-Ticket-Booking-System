# 🎬 Online Movie Ticket Booking System

## 📌 Project Overview

The Online Movie Ticket Booking System is a web-based application developed using Python Flask and MongoDB. It allows users to log in, select a movie, view available seats, and book movie tickets through an interactive cinema-style seat selection interface.

The system also provides an Admin Dashboard to view all booking details stored in the MongoDB database.

## 🎯 Objectives

- To develop an easy-to-use online movie ticket booking application.
- To provide a user login system.
- To display available and booked seats.
- To allow users to select seats using an interactive seat layout.
- To store booking information in MongoDB.
- To provide an admin dashboard to view booking records.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML | Frontend structure |
| CSS | User interface design |
| JavaScript | Interactive seat selection |
| Python | Backend programming |
| Flask | Web framework |
| MongoDB | Database |
| PyMongo | MongoDB connectivity |
| VS Code | Development environment |

## ✨ Features

1. **User Login:** Allows users to log in using username and password.
2. **Movie Selection:** Users can enter their preferred movie or show name.
3. **Seat Availability:** Displays available and already-booked seats.
4. **Interactive Seat Selection:** Provides small clickable seat buttons in cinema-style rows (A1–E10).
5. **Booking Confirmation:** Confirms the selected seat bookings.
6. **Database Storage:** Stores user, movie, and seat details in MongoDB.
7. **Admin Dashboard:** Displays all booking records.
8. **Logout:** Allows users to securely end their session.

## 📁 Project Structure

```text
ticketApp/
│
├── app.py
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    ├── login.html
    ├── index.html
    ├── seats.html
    └── admin.html
```

## ⚙️ Installation and Setup

### Step 1: Install Python

Download and install Python from:

https://www.python.org/

### Step 2: Install Required Packages

Open the terminal and execute:

```bash
pip install flask pymongo
```

### Step 3: Start MongoDB

Make sure MongoDB Server is installed and running on your computer.

### Step 4: Run the Application

Navigate to the project folder and execute:

```bash
python app.py
```

### Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 🔐 Demo Login Credentials

**Admin Login**
- Username: admin
- Password: 123

**User Login**
- Username: user
- Password: 123

## 🗄️ Database Details

- Database Name: `ticketApp`
- Collection Name: `bookings`

The booking collection stores:
- Username
- Movie / Show Name
- Selected Seat Number

## 🔄 Application Workflow

1. Open the application.
2. Enter login credentials.
3. Navigate to the home page.
4. Enter the movie or show name.
5. Click Select Seats.
6. View the cinema seat layout.
7. Select available seats.
8. Click Book to confirm the booking.
9. Booking information is stored in MongoDB.
10. Click View Bookings to see all stored records.

## 🚀 Future Enhancements

- Real-time online payment integration.
- PDF ticket generation.
- QR code ticket verification.
- Email booking confirmation.
- Multiple theatre and show management.
- User registration and profile management.

## 🏁 Conclusion

The Online Movie Ticket Booking System provides a simple and efficient way to book movie tickets online. By integrating Flask, HTML, CSS, JavaScript, and MongoDB, the application demonstrates frontend and backend connectivity, database operations, user authentication, and interactive seat booking.

---

**Project Name:** Online Movie Ticket Booking System  
**Backend:** Python Flask  
**Database:** MongoDB  
**Frontend:** HTML, CSS, JavaScript
