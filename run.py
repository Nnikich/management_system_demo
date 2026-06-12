import os
import sys
import socket
from app import create_app
from app.models import db
from app.socket_events import socketio
from seed import init_database

app = create_app()

with app.app_context():
    db.create_all()
    init_database()

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            # Попытка связать сокет с портом на всех интерфейсах
            s.bind(('0.0.0.0', port))
            return False
        except OSError:
            return True

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    if is_port_in_use(port):
        print("\n" + "="*80)
        print(f"ВНИМАНИЕ: Порт {port} уже занят (вероятно, службой AirPlay в macOS).")
        print("Попытка автоматического запуска на резервном порту 5001...")
        print("="*80 + "\n")
        port = 5001
        if is_port_in_use(port):
            print(f"Критическая ошибка: Резервный порт {port} также занят.")
            sys.exit(1)
            
    socketio.run(app, host='0.0.0.0', port=port, debug=True)
else:
    # для gunicorn
    application = app