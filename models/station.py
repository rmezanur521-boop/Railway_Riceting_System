import json
import uuid
from config import Config

class Station:
    def __init__(self, id, name, code, city):
        self.id = id
        self.name = name
        self.code = code
        self.city = city

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'code': self.code, 'city': self.city}

    @staticmethod
    def load_all():
        try:
            with open(Config.STATIONS_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(stations):
        with open(Config.STATIONS_FILE, 'w') as f:
            json.dump(stations, f, indent=2)