from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required, current_user
from config import Config
from models.user import User
from models.ticket import Ticket
from models.schedule import Schedule
from models.train import Train
import os, json, threading, webview

app = Flask(__name__)
app.config.from_object(Config)

login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.find_by_id(user_id)

from routes.auth_routes import auth_bp
from routes.train_routes import train_bp
from routes.booking_routes import booking_bp
from routes.admin_routes import admin_bp

app.register_blueprint(auth_bp)
app.register_blueprint(train_bp)
app.register_blueprint(booking_bp)
app.register_blueprint(admin_bp)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
@login_required
def dashboard():
    tickets = Ticket.find_by_user(current_user.id)
    enriched = []
    for t in tickets:
        s = Schedule.find_by_id(t['schedule_id'])
        tr = Train.find_by_id(s['train_id']) if s else None
        enriched.append({'ticket': t, 'schedule': s, 'train': tr})
    return render_template('dashboard.html', enriched=enriched)

def init_data():
    os.makedirs(Config.DATA_DIR, exist_ok=True)
    files = {
        Config.USERS_FILE: [],
        Config.TRAINS_FILE: [],
        Config.STATIONS_FILE: [],
        Config.SCHEDULES_FILE: [],
        Config.TICKETS_FILE: [],
        Config.PAYMENTS_FILE: []
    }
    for path, default in files.items():
        if not os.path.exists(path):
            with open(path, 'w') as f:
                json.dump(default, f)

    from models.station import Station
    if not Station.load_all():
        stations = [
            {'id': '1', 'name': 'Dhaka Station', 'code': 'DHK', 'city': 'Dhaka'},
            {'id': '2', 'name': 'Chittagong Station', 'code': 'CTG', 'city': 'Chittagong'},
            {'id': '3', 'name': 'Sylhet Station', 'code': 'SYL', 'city': 'Sylhet'},
            {'id': '4', 'name': 'Rajshahi Station', 'code': 'RJH', 'city': 'Rajshahi'},
            {'id': '5', 'name': 'Khulna Station', 'code': 'KHN', 'city': 'Khulna'},
        ]
        Station.save_all(stations)

    from werkzeug.security import generate_password_hash
    users = User.load_all()
    if not any(u['role'] == 'admin' for u in users):
        admin = {
            'id': 'admin-001',
            'name': 'Admin',
            'email': 'admin@railway.com',
            'password_hash': generate_password_hash('admin123'),
            'role': 'admin',
            'created_at': '2024-01-01T00:00:00'
        }
        users.append(admin)
        User.save_all(users)

    from models.train import Train
    if not Train.load_all():
        trains = [
            {'id': 'tr-001', 'name': 'Sonar Bangla Express', 'train_number': 'SB-001',
             'total_seats': 300, 'seat_classes': ['Economy', 'Business', 'First Class'],
             'image': 'train1.jpg'},
            {'id': 'tr-002', 'name': 'Subarna Express', 'train_number': 'SE-002',
             'total_seats': 250, 'seat_classes': ['Economy', 'Business'],
             'image': 'train2.jpg'},
            {'id': 'tr-003', 'name': 'Turna Nishitha', 'train_number': 'TN-003',
             'total_seats': 200, 'seat_classes': ['Economy', 'Business', 'First Class'],
             'image': 'train3.jpg'},
        ]
        Train.save_all(trains)

def run_flask():
    app.run(port=5000, debug=False, use_reloader=False)

if __name__ == '__main__':
    init_data()

    # Flask কে background thread এ চালাও
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()

    # Desktop window খোলো
    webview.create_window(
        title='RailExpress — Railway Ticketing System',
        url='http://127.0.0.1:5000',
        width=1200,
        height=750,
        resizable=True,
        min_size=(900, 600)
    )
    webview.start()
# ```
#
# ---
#
# ### STEP 3 — Run করো
# ```
# python app.py
# ```
#
# এখন browser এর বদলে **একটা native desktop window** খুলবে! ✅
#
# ---
#
# ### STEP 4 — .exe বানাতে চাইলে (Optional)
# ```
# pip install pyinstaller
# ```
# ```
# pyinstaller --onefile --windowed --name RailExpress app.py