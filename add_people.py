from app import app, db, Person

with app.app_context():
    p1 = Person(name="Sai Sravan", role="Avionics Lead", department_id=1)
    p2 = Person(name="Gowshick", role="Payload Engineer", department_id=2)
    p3 = Person(name="Himanshu", role="Airframe Tech", department_id=3)
    db.session.add_all([p1, p2, p3])
    db.session.commit()
    print("✅ Sample persons added successfully!")
