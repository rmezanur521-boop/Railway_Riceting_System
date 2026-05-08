import json
import uuid
from datetime import datetime
from config import Config

class Ticket:
    def __init__(self, id, user_id, schedule_id, passengers,
                 seat_class, total_price, status='confirmed', created_at=None):
        self.id = id
        self.user_id = user_id
        self.schedule_id = schedule_id
        self.passengers = passengers
        self.seat_class = seat_class
        self.total_price = total_price
        self.status = status
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'schedule_id': self.schedule_id,
            'passengers': self.passengers,
            'seat_class': self.seat_class,
            'total_price': self.total_price,
            'status': self.status,
            'created_at': self.created_at
        }

    @staticmethod
    def load_all():
        try:
            with open(Config.TICKETS_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(tickets):
        with open(Config.TICKETS_FILE, 'w') as f:
            json.dump(tickets, f, indent=2)

    @staticmethod
    def create(user_id, schedule_id, passengers, seat_class, total_price):
        tickets = Ticket.load_all()
        new_ticket = Ticket(
            id=str(uuid.uuid4()),
            user_id=user_id,
            schedule_id=schedule_id,
            passengers=passengers,
            seat_class=seat_class,
            total_price=total_price
        )
        tickets.append(new_ticket.to_dict())
        Ticket.save_all(tickets)
        return new_ticket

    @staticmethod
    def find_by_user(user_id):
        tickets = Ticket.load_all()
        return [t for t in tickets if t['user_id'] == user_id]

    @staticmethod
    def find_by_id(ticket_id):
        tickets = Ticket.load_all()
        for t in tickets:
            if t['id'] == ticket_id:
                return t
        return None

    @staticmethod
    def cancel(ticket_id):
        tickets = Ticket.load_all()
        for t in tickets:
            if t['id'] == ticket_id:
                t['status'] = 'cancelled'
        Ticket.save_all(tickets)