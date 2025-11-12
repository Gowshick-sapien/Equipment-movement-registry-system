# app.py
from flask import Flask, render_template, request, redirect, url_for
from database import db, Department, Person, Project, Equipment, MovementLog, DisposalLog

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///equipment_register.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    equipments = Equipment.query.all()
    return render_template('index.html', equipments=equipments)

@app.route('/add_equipment', methods=['GET', 'POST'])
def add_equipment():
    if request.method == 'POST':
        new_item = Equipment(
            name=request.form['name'],
            category=request.form['category'],
            purchase_date=request.form['purchase_date'],
            purchased_from=request.form['purchased_from'],
            purchase_cost=request.form['purchase_cost'],
            status='In Garage',
            department_id=request.form.get('department_id'),
            project_id=request.form.get('project_id')
        )
        db.session.add(new_item)
        db.session.commit()
        return redirect(url_for('index'))
    departments = Department.query.all()
    projects = Project.query.all()
    return render_template('add_equipment.html', departments=departments, projects=projects)

@app.route('/movement_log', methods=['GET', 'POST'])
def movement_log():
    if request.method == 'POST':
        new_move = MovementLog(
            equipment_id=request.form.get('equipment_id'),
            person_id=request.form.get('person_id'),
            from_location=request.form.get('from_location'),
            to_location=request.form.get('to_location'),
            reason=request.form.get('reason'),
            date_out=request.form.get('date_out'),
            expected_return=request.form.get('expected_return'),
            remarks=request.form.get('remarks')
        )
        db.session.add(new_move)
        db.session.commit()
        return redirect(url_for('view_movements'))

    equipments = Equipment.query.all()
    persons = Person.query.all()
    return render_template('movement_log.html', equipments=equipments, persons=persons)

@app.route('/view_movements')
def view_movements():
    movements = MovementLog.query.all()
    return render_template('view_movements.html', movements=movements)

@app.route('/add_person', methods=['GET', 'POST'])
def add_person():
    if request.method == 'POST':
        new_person = Person(
            name=request.form.get('name'),
            role=request.form.get('role'),
            department_id=request.form.get('department_id')
        )
        db.session.add(new_person)
        db.session.commit()
        return redirect(url_for('view_people'))
    
    departments = Department.query.all()
    return render_template('add_person.html', departments=departments)

@app.route('/view_people')
def view_people():
    people = Person.query.all()
    return render_template('view_people.html', people=people)

@app.route('/delete_person/<int:person_id>')
def delete_person(person_id):
    person = Person.query.get_or_404(person_id)
    db.session.delete(person)
    db.session.commit()
    return redirect(url_for('view_people'))


@app.route('/disposal_log', methods=['GET', 'POST'])
def disposal_log():
    if request.method == 'POST':
        new_disposal = DisposalLog(
            equipment_id=request.form.get('equipment_id'),
            disposal_date=request.form.get('disposal_date'),
            reason=request.form.get('reason'),
            approved_by=request.form.get('approved_by'),
            remarks=request.form.get('remarks')
        )
        db.session.add(new_disposal)
        db.session.commit()

        # Update equipment status
        equipment = Equipment.query.get(request.form.get('equipment_id'))
        equipment.status = "Disposed"
        db.session.commit()

        return redirect(url_for('view_disposals'))

    equipments = Equipment.query.all()
    people = Person.query.all()
    return render_template('disposal_log.html', equipments=equipments, people=people)

@app.route('/view_disposals')
def view_disposals():
    disposals = DisposalLog.query.all()
    return render_template('view_disposals.html', disposals=disposals)

@app.route('/add_department', methods=['GET', 'POST'])
def add_department():
    if request.method == 'POST':
        new_dept = Department(
            name=request.form.get('name'),
            head=request.form.get('head')
        )
        db.session.add(new_dept)
        db.session.commit()
        return redirect(url_for('view_departments'))
    return render_template('add_department.html')


@app.route('/view_departments')
def view_departments():
    departments = Department.query.all()
    return render_template('view_departments.html', departments=departments)


@app.route('/delete_department/<int:department_id>')
def delete_department(department_id):
    dept = Department.query.get_or_404(department_id)
    db.session.delete(dept)
    db.session.commit()
    return redirect(url_for('view_departments'))

if __name__ == '__main__':
    app.run(debug=True)
