from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models.train import Train
from models.schedule import Schedule
from models.ticket import Ticket
from models.station import Station
import uuid, os
from werkzeug.utils import secure_filename

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated

def allowed_file(filename):
    allowed = current_app.config['ALLOWED_EXTENSIONS']
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    trains = Train.load_all()
    schedules = Schedule.load_all()
    tickets = Ticket.load_all()
    stations = Station.load_all()
    return render_template('admin/dashboard.html',
                           trains=trains, schedules=schedules,
                           tickets=tickets, stations=stations)

@admin_bp.route('/add_train', methods=['POST'])
@login_required
@admin_required
def add_train():
    if 'image' not in request.files:
        flash('Please select an image.', 'danger')
        return redirect(url_for('admin.dashboard'))

    file = request.files['image']

    if file.filename == '':
        flash('No image selected.', 'danger')
        return redirect(url_for('admin.dashboard'))

    if not allowed_file(file.filename):
        flash('Only .jpg, .jpeg, .png, .gif files are allowed.', 'danger')
        return redirect(url_for('admin.dashboard'))

    filename = secure_filename(file.filename)
    unique_filename = str(uuid.uuid4())[:8] + '_' + filename
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    file.save(os.path.join(upload_folder, unique_filename))

    trains = Train.load_all()
    new_train = {
        'id': str(uuid.uuid4()),
        'name': request.form.get('name'),
        'train_number': request.form.get('train_number'),
        'total_seats': int(request.form.get('total_seats', 100)),
        'seat_classes': ['Economy', 'Business', 'First Class'],
        'image': unique_filename
    }
    trains.append(new_train)
    Train.save_all(trains)
    flash('Train added successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/add_schedule', methods=['POST'])
@login_required
@admin_required
def add_schedule():
    schedules = Schedule.load_all()
    new_schedule = {
        'id': str(uuid.uuid4()),
        'train_id': request.form.get('train_id'),
        'from_station': request.form.get('from_station'),
        'to_station': request.form.get('to_station'),
        'departure_time': request.form.get('departure_time'),
        'arrival_time': request.form.get('arrival_time'),
        'date': request.form.get('date'),
        'available_seats': int(request.form.get('available_seats', 100)),
        'price': float(request.form.get('price', 500))
    }
    schedules.append(new_schedule)
    Schedule.save_all(schedules)
    flash('Schedule added successfully!', 'success')
    return redirect(url_for('admin.dashboard'))