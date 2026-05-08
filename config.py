import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'railway-secret-key-2024'
    DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    USERS_FILE = os.path.join(DATA_DIR, 'users.json')
    TRAINS_FILE = os.path.join(DATA_DIR, 'trains.json')
    STATIONS_FILE = os.path.join(DATA_DIR, 'stations.json')
    SCHEDULES_FILE = os.path.join(DATA_DIR, 'schedules.json')
    TICKETS_FILE = os.path.join(DATA_DIR, 'tickets.json')
    PAYMENTS_FILE = os.path.join(DATA_DIR, 'payments.json')

    # Image Upload Settings
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'images', 'trains')
    ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB max