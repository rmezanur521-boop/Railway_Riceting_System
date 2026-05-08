// Set minimum date to today for date pickers
document.addEventListener('DOMContentLoaded', function () {
    const dateInputs = document.querySelectorAll('input[type="date"]');
    const today = new Date().toISOString().split('T')[0];
    dateInputs.forEach(input => {
        if (!input.value) {
            input.setAttribute('min', today);
        }
    });
});
```

---

### STEP 28 — How to Run in PyCharm
```
1. Open PyCharm → File → Open → Select RailwayTicketingSystem folder

2. Create virtual environment:
   PyCharm → Settings → Project → Python Interpreter → Add → Virtualenv

3. Install dependencies — open Terminal in PyCharm:
   pip install -r requirements.txt

4. Run the app:
   Right-click app.py → Run 'app'
   OR in Terminal:
   python app.py

5. Open browser:
   http://127.0.0.1:5000

6. Admin login:
   Email:    admin@railway.com
   Password: admin123
```

---

### STEP 29 — How to Add Train Schedules (First Use)
```
1. Login as admin at http://127.0.0.1:5000/login
2. Go to Admin Dashboard
3. Trains are pre-seeded — add a Schedule:
   From: Dhaka  →  To: Chittagong
   Date: (pick any future date)
   Departure: 08:00  Arrival: 14:00
   Seats: 200   Price: 450
4. Click Add → then Search Trains as a regular user
```

---

### STEP 30 — Quick Feature Summary
```
✅ User Register / Login / Logout
✅ Search trains by route and date
✅ Train images shown during booking
✅ Book tickets with seat class selection
✅ Live price calculator on booking page
✅ Payment method selection (Card, bKash, Nagad, Cash)
✅ Ticket confirmation page
✅ Cancel tickets from dashboard
✅ Admin: add trains + schedules
✅ JSON file storage (no database required)
✅ Responsive Bootstrap 5 UI
✅ Pre-seeded admin, stations, and trains on first run