# 🚆 Railway Ticketing System

## 📌 Project Overview

Railway Ticketing System is a Python-based train ticket booking and management system.  
This project supports both Web and Desktop applications and uses JSON files as the database system.

The system allows admins to manage trains and schedules, while users can search trains, book tickets, and view ticket details.

---

# 🛠️ Technologies Used

- Programming Language: Python
- Database: JSON Format
- Application Type:
  - Web Application
  - Desktop Application

---

# ✨ Features

## 👨‍💼 Admin Features

### Add New Train
Admin can add:
- Train Name
- Train Number
- Total Seats
- Train Image

### Add New Schedule
Admin can create schedules with:
- Train Name
- From Station
- To Station
- Departure Time
- Arrival Time
- Date
- Available Seats
- Ticket Price

### Show Data
- Show All Trains
- Show All Schedules

---

## 👤 User Features

### Search Trains
Users can search trains using:
- From Station
- To Station
- Date

### Booking System
Users can:
- Select Number of Passengers
- Choose Seat Class
- Select Payment Method

### Ticket Price
Example:
- Base Price: ৳1200.0 per seat
- Estimated Total: ৳1200.0

### Ticket View
Users can view booked ticket details.

---

# 📂 Project Structure

```bash
RailwayTicketingSystem/
├── app.py
├── config.py
├── requirements.txt
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── train.py
│   ├── station.py
│   ├── schedule.py
│   ├── ticket.py
│   └── payment.py
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── train_routes.py
│   ├── booking_routes.py
│   └── admin_routes.py
├── data/
│   ├── users.json
│   ├── trains.json
│   ├── stations.json
│   ├── schedules.json
│   ├── tickets.json
│   └── payments.json
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── search.html
│   ├── booking.html
│   ├── dashboard.html
│   └── admin/
│       └── dashboard.html
└── static/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── main.js
    └── images/
        └── trains/

--------------------------------
        Railway Ticket
--------------------------------
Train: Suborno Express
From: Dhaka
To: Chattogram
Date: 10-May-2026
Passengers: 1
Seat Class: AC
Payment Method: BKash
Total Price: ৳1200
--------------------------------
