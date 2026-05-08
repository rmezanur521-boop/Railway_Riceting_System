import json
import uuid
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from config import Config

class User(UserMixin):
    def __init__(self, id, name, email, password_hash, role='user', created_at=None):
        self.id = id
        self.name = name
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.created_at = created_at or datetime.now().isoformat()

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'password_hash': self.password_hash,
            'role': self.role,
            'created_at': self.created_at
        }

    @staticmethod
    def load_all():
        try:
            with open(Config.USERS_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(users):
        with open(Config.USERS_FILE, 'w') as f:
            json.dump(users, f, indent=2)

    @staticmethod
    def find_by_email(email):
        users = User.load_all()
        for u in users:
            if u['email'] == email:
                return User(**u)
        return None

    @staticmethod
    def find_by_id(user_id):
        users = User.load_all()
        for u in users:
            if u['id'] == user_id:
                return User(**u)
        return None

    @staticmethod
    def create(name, email, password, role='user'):
        users = User.load_all()
        for u in users:
            if u['email'] == email:
                return None
        new_user = User(
            id=str(uuid.uuid4()),
            name=name,
            email=email,
            password_hash=generate_password_hash(password),
            role=role
        )
        users.append(new_user.to_dict())
        User.save_all(users)
        return new_user