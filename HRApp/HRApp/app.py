from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# ---------------- DATABASE CONFIG ----------------
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root@localhost:3306/HRApp"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ---------------- LOGIN MANAGER ----------------
login_manager = LoginManager(app)
login_manager.login_view = "login"

# ---------------- MODELS ----------------
class Employee(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    department = db.Column(db.String(100))
    designation = db.Column(db.String(100))
    salary = db.Column(db.Float)
    role = db.Column(db.String(50))
    password = db.Column(db.String(200))

@login_manager.user_loader
def load_user(user_id):
    return Employee.query.get(int(user_id))

# ---------------- INITIALIZE DB ----------------
with app.app_context():
    db.create_all()

# ---------------- ROUTES ----------------

# ------ LOGIN ------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = Employee.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials!", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")

# ------ DASHBOARD ------
@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=current_user)

# ------ EMPLOYEES ------
@app.route("/employees")
@login_required
def employees():
    emps = Employee.query.all()
    return render_template("employees.html", employees=emps)

@app.route("/add_employee", methods=["GET", "POST"])
@login_required
def add_employee():
    if request.method == "POST":
        try:
            emp = Employee(
                name=request.form["name"],
                email=request.form["email"],
                department=request.form["department"],
                designation=request.form["designation"],
                salary=float(request.form["salary"]),
                role=request.form["role"],
                password=generate_password_hash(request.form["password"])
            )
            db.session.add(emp)
            db.session.commit()
            flash("Employee added successfully!", "success")
            return redirect(url_for("employees"))
        except Exception as e:
            db.session.rollback()
            flash(f"Error: {str(e)}", "danger")
            return redirect(url_for("add_employee"))

    return render_template("add_employee.html")

# ------ LOGOUT ------
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
