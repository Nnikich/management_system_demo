from app.models import db, Location, Pallet, Task

def init_database():
    # Создаём ячейки
    if Location.query.count() == 0:
        locations = [
            Location(code='A1', description='Стеллаж А, полка 1'),
            Location(code='A2', description='Стеллаж А, полка 2'),
            Location(code='B1', description='Стеллаж Б, полка 1'),
            Location(code='B2', description='Стеллаж Б, полка 2')
        ]
        db.session.add_all(locations)
        db.session.commit()
    
    if Pallet.query.count() == 0:
        pallets = [
            Pallet(code='PALLET_001', product_name='Товар X', location_id=1),
            Pallet(code='PALLET_002', product_name='Товар Y', location_id=2),
            Pallet(code='PALLET_003', product_name='Товар Z', location_id=3)
        ]
        db.session.add_all(pallets)
        db.session.commit()
    
    if Task.query.count() == 0:
        db_pallets = Pallet.query.all()
        db_locations = Location.query.all()
        
        if len(db_pallets) >= 3 and len(db_locations) >= 4:
            tasks = [
                Task(pallet_id=db_pallets[0].id, from_location_id=db_locations[0].id, to_location_id=db_locations[3].id, status='pending'),
                Task(pallet_id=db_pallets[1].id, from_location_id=db_locations[1].id, to_location_id=db_locations[2].id, status='pending'),
                Task(pallet_id=db_pallets[2].id, from_location_id=db_locations[2].id, to_location_id=db_locations[0].id, status='pending')
            ]
            db.session.add_all(tasks)
            db.session.commit()