from flask import Blueprint, render_template, request
from models.schedule import Schedule
from models.train import Train
from models.station import Station

train_bp = Blueprint('train', __name__)

@train_bp.route('/search', methods=['GET', 'POST'])
def search():
    stations = Station.load_all()
    results = []
    query = {}
    if request.method == 'POST':
        from_station = request.form.get('from_station')
        to_station = request.form.get('to_station')
        date = request.form.get('date')
        query = {'from_station': from_station, 'to_station': to_station, 'date': date}
        schedules = Schedule.search(from_station, to_station, date)
        for s in schedules:
            train = Train.find_by_id(s['train_id'])
            results.append({'schedule': s, 'train': train})
    return render_template('search.html', stations=stations, results=results, query=query)