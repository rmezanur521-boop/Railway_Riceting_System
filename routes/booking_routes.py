from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.schedule import Schedule
from models.train import Train
from models.ticket import Ticket
from models.payment import Payment

booking_bp = Blueprint('booking', __name__)

@booking_bp.route('/book/<schedule_id>', methods=['GET', 'POST'])
@login_required
def book(schedule_id):
    schedule = Schedule.find_by_id(schedule_id)
    if not schedule:
        flash('Schedule not found.', 'danger')
        return redirect(url_for('train.search'))
    train = Train.find_by_id(schedule['train_id'])
    if request.method == 'POST':
        passengers = int(request.form.get('passengers', 1))
        seat_class = request.form.get('seat_class', 'Economy')
        payment_method = request.form.get('payment_method', 'Card')
        multiplier = {'Economy': 1.0, 'Business': 1.5, 'First Class': 2.0}
        total_price = schedule['price'] * passengers * multiplier.get(seat_class, 1.0)
        if passengers > schedule['available_seats']:
            flash('Not enough seats available.', 'danger')
            return redirect(url_for('booking.book', schedule_id=schedule_id))
        ticket = Ticket.create(current_user.id, schedule_id, passengers, seat_class, total_price)
        Payment.create(ticket.id, current_user.id, total_price, payment_method)
        Schedule.update_seats(schedule_id, passengers)
        flash('Booking confirmed!', 'success')
        return redirect(url_for('booking.confirmation', ticket_id=ticket.id))
    return render_template('booking.html', schedule=schedule, train=train)

@booking_bp.route('/confirmation/<ticket_id>')
@login_required
def confirmation(ticket_id):
    ticket = Ticket.find_by_id(ticket_id)
    schedule = Schedule.find_by_id(ticket['schedule_id'])
    train = Train.find_by_id(schedule['train_id'])
    return render_template('dashboard.html',
                           ticket=ticket, schedule=schedule, train=train,
                           confirmation=True)

@booking_bp.route('/cancel/<ticket_id>')
@login_required
def cancel(ticket_id):
    Ticket.cancel(ticket_id)
    flash('Ticket cancelled successfully.', 'info')
    return redirect(url_for('dashboard'))