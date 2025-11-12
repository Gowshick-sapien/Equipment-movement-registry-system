# database.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Department(db.Model):
    department_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    head = db.Column(db.String(100))

class Person(db.Model):
    person_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('department.department_id'), nullable=False)

class Project(db.Model):
    project_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.String(20))
    end_date = db.Column(db.String(20))
    status = db.Column(db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('department.department_id'), nullable=False)

class Equipment(db.Model):
    equipment_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50))
    purchase_date = db.Column(db.String(20))
    purchased_from = db.Column(db.String(100))
    purchase_cost = db.Column(db.Float)
    status = db.Column(db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('department.department_id'), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey('project.project_id'))

class MovementLog(db.Model):
    movement_id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.equipment_id'), nullable=False)
    person_id = db.Column(db.Integer, db.ForeignKey('person.person_id'), nullable=False)
    from_location = db.Column(db.String(100))
    to_location = db.Column(db.String(100))
    reason = db.Column(db.String(255))
    date_out = db.Column(db.String(20))
    expected_return = db.Column(db.String(20))
    date_returned = db.Column(db.String(20))
    remarks = db.Column(db.String(255))

class DisposalLog(db.Model):
    disposal_id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.equipment_id'), nullable=False)
    disposal_date = db.Column(db.String(20))
    reason = db.Column(db.String(255))
    approved_by = db.Column(db.Integer, db.ForeignKey('person.person_id'))
    remarks = db.Column(db.String(255))
