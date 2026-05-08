import json
import uuid
from datetime import datetime
from config import Config

class Payment:
    def __init__(self, id, ticket_id, user_id, amount,
                 method, status='success', created_at=None):
        self.id = id
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.amount = amount
        self.method = method
        self.status = status
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            'id': self.id,
            'ticket_id': self.ticket_id,
            'user_id': self.user_id,
            'amount': self.amount,
            'method': self.method,
            'status': self.status,
            'created_at': self.created_at
        }

    @staticmethod
    def load_all():
        try:
            with open(Config.PAYMENTS_FILE, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def save_all(payments):
        with open(Config.PAYMENTS_FILE, 'w') as f:
            json.dump(payments, f, indent=2)

    @staticmethod
    def create(ticket_id, user_id, amount, method):
        payments = Payment.load_all()
        new_payment = Payment(
            id=str(uuid.uuid4()),
            ticket_id=ticket_id,
            user_id=user_id,
            amount=amount,
            method=method
        )
        payments.append(new_payment.to_dict())
        Payment.save_all(payments)
        return new_payment