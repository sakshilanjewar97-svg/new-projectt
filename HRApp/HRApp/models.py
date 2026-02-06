from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class Employee(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(200))
    department = db.Column(db.String(50))
    designation = db.Column(db.String(50))
    salary = db.Column(db.Integer)
    role = db.Column(db.String(20))  # admin / employee

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    date = db.Column(db.String(20))
    status = db.Column(db.String(20))

class Leave(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emp_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    from_date = db.Column(db.String(20))
    to_date = db.Column(db.String(20))
    reason = db.Column(db.String(200))
    status = db.Column(db.String(20))
