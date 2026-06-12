from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from app.models import db, Task, Pallet, Location

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/create-task', methods=['GET', 'POST'])
def create_task_form():
    if request.method == 'POST':
        pallet_code = request.form['pallet_code']
        from_code = request.form['from_location']
        to_code = request.form['to_location']
        
        # Для простоты – редирект с вызовом через API (или дублируем логику)
        # Здесь сделаем прямой вызов:
        pallet = Pallet.query.filter_by(code=pallet_code).first()
        from_loc = Location.query.filter_by(code=from_code).first()
        to_loc = Location.query.filter_by(code=to_code).first()
        if pallet and from_loc and to_loc:
            task = Task(
                pallet_id=pallet.id,
                from_location_id=from_loc.id,
                to_location_id=to_loc.id,
                status='pending'
            )
            db.session.add(task)
            db.session.commit()
            from app.socket_events import socketio
            socketio.emit('tasks_updated')
        return redirect(url_for('admin.create_task_form'))
    
    pallets = Pallet.query.all()
    locations = Location.query.all()
    return render_template('admin_create_task.html', pallets=pallets, locations=locations)

@admin_bp.route('/tasks')
def view_all_tasks():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('admin_tasks.html', tasks=tasks)