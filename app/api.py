from flask import Blueprint, request, jsonify
from app.models import db, Task, Pallet, Location
from app.socket_events import socketio

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/tasks', methods=['GET'])
def get_tasks():
    status = request.args.get('status')
    query = Task.query
    if status:
        query = query.filter_by(status=status)
    tasks = query.order_by(Task.created_at.desc()).all()
    return jsonify([{
        'id': t.id,
        'pallet_id': t.pallet.code,
        'from_location': t.from_location.code,
        'to_location': t.to_location.code,
        'status': t.status,
        'created_at': t.created_at.isoformat()
    } for t in tasks])

@api_bp.route('/tasks', methods=['POST'])
def create_task():
    data = request.json
    pallet = Pallet.query.filter_by(code=data['pallet_id']).first()
    from_loc = Location.query.filter_by(code=data['from_location']).first()
    to_loc = Location.query.filter_by(code=data['to_location']).first()
    
    if not pallet or not from_loc or not to_loc:
        return jsonify({'error': 'Invalid pallet or locations'}), 400
    
    task = Task(
        pallet_id=pallet.id,
        from_location_id=from_loc.id,
        to_location_id=to_loc.id,
        status='pending'
    )
    db.session.add(task)
    db.session.commit()
    
    # Уведомить всех клиентов через WebSocket
    socketio.emit('tasks_updated')
    return jsonify({'message': 'Task created', 'task_id': task.id}), 201

@api_bp.route('/tasks/<int:task_id>/complete', methods=['POST'])
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.status != 'pending':
        return jsonify({'error': 'Task already completed'}), 400
    
    # Перемещаем паллету
    pallet = task.pallet
    pallet.location_id = task.to_location_id
    
    task.status = 'done'
    db.session.commit()
    
    socketio.emit('tasks_updated')
    return jsonify({'message': 'Task completed and pallet moved'})

@api_bp.route('/pallets', methods=['GET'])
def get_pallets():
    pallets = Pallet.query.all()
    return jsonify([{'id': p.id, 'code': p.code, 'product_name': p.product_name, 'location_id': p.location_id} for p in pallets])

@api_bp.route('/locations', methods=['GET'])
def get_locations():
    locations = Location.query.all()
    return jsonify([{'id': l.id, 'code': l.code, 'description': l.description} for l in locations])