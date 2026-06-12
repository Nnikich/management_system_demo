from flask_socketio import SocketIO, emit
from app.models import Task

socketio = SocketIO(cors_allowed_origins="*")

@socketio.on('connect')
def handle_connect():
    # При подключении отправляем текущие pending-задачи
    pending_tasks = Task.query.filter_by(status='pending').all()
    tasks_data = [{
        'id': t.id,
        'pallet_id': t.pallet.code,
        'from_location': t.from_location.code,
        'to_location': t.to_location.code
    } for t in pending_tasks]
    emit('initial_tasks', tasks_data)

@socketio.on('disconnect')
def handle_disconnect():
    pass
