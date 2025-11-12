from app import app, db, Department, Project

with app.app_context():
    # Clear old data (optional)
    db.drop_all()
    db.create_all()

    # Add Departments
    d1 = Department(name="Avionics", head="Rahul")
    d2 = Department(name="Payload", head="Gowshick")
    d3 = Department(name="Airframe", head="Akhil")
    db.session.add_all([d1, d2, d3])
    db.session.commit()

    # Add Projects
    p1 = Project(name="IgniteX", start_date="2025-03-01", end_date=None, status="Ongoing", department_id=1)
    p2 = Project(name="Tropospheric Sensor Payload", start_date="2025-05-01", end_date=None, status="Ongoing", department_id=2)
    db.session.add_all([p1, p2])
    db.session.commit()

    print("✅ Sample departments and projects added successfully!")
