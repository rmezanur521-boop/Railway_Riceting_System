import json
import uuid
from config import Config

class Schedule:
    def __init__(self, id, train_id, from_station, to_station,
                 departure_time, arrival_time, date, available_seats, price):
        self.id = id
        self.train_id = train_id
        self.from_station = from_station
        self.to_station = to_station
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.date = date
        self.available_seats = available_seats
        self.price = price

    def to_dict(self):
        return {
            'id': self.id,
            'train_id': self.train_id,
            'from_station': self.from_station,
            'to_station': self.to_station,
            'departure_time': self.departure_time,
            'arrival_time': self.arrival_time,
            'date': self.date,
            'available_seats': self.available_seats,
            'price': self.price
        }

    @staticmethod
    def load_all():
        try:
            with open(Config.SCHEDULES_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(schedules):
        with open(Config.SCHEDULES_FILE, 'w') as f:
            json.dump(schedules, f, indent=2)

    @staticmethod
    def search(from_station, to_station, date):
        schedules = Schedule.load_all()
        results = []
        for s in schedules:
            if (s['from_station'].lower() == from_station.lower() and
                    s['to_station'].lower() == to_station.lower() and
                    s['date'] == date and
                    s['available_seats'] > 0):
                results.append(s)
        return results

    @staticmethod
    def find_by_id(schedule_id):
        schedules = Schedule.load_all()
        for s in schedules:
            if s['id'] == schedule_id:
                return s
        return None

    @staticmethod
    def update_seats(schedule_id, count):
        schedules = Schedule.load_all()
        for s in schedules:
            if s['id'] == schedule_id:
                s['available_seats'] -= count
        Schedule.save_all(schedules)