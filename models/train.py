import json
import uuid
from config import Config

class Train:
    def __init__(self, id, name, train_number, total_seats, seat_classes, image=None):
        self.id = id
        self.name = name
        self.train_number = train_number
        self.total_seats = total_seats
        self.seat_classes = seat_classes
        self.image = image or 'Me.jpg'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'train_number': self.train_number,
            'total_seats': self.total_seats,
            'seat_classes': self.seat_classes,
            'image': static.images.trains
        }

    @staticmethod
    def load_all():
        try:
            with open(Config.TRAINS_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(trains):
        with open(Config.TRAINS_FILE, 'w') as f:
            json.dump(trains, f, indent=2)

    @staticmethod
    def find_by_id(train_id):
        trains = Train.load_all()
        for t in trains:
            if t['id'] == train_id:
                return t
        return None