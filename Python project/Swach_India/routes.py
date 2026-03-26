from flask import Blueprint, render_template, request, redirect, current_app, send_from_directory
from werkzeug.utils import secure_filename
from models import db, User, Complaint
import os
from flask import current_app

main = Blueprint("main", __name__)


@main.route("/")
def home():
    return render_template("index.html")


# REGISTER
@main.route('/register', methods=['GET','POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered! Please login."

        new_user = User(name=name, email=email, password=password)

        db.session.add(new_user)
        db.session.commit()

        return redirect('/login')

    return render_template("register.html")


# LOGIN
@main.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email,password=password).first()

        if user:
            return redirect("/dashboard")

    return render_template("login.html")


# DASHBOARD
@main.route("/dashboard")
def dashboard():

    complaints = Complaint.query.all()

    return render_template("dashboard.html", complaints=complaints)


# REPORT GARBAGE
@main.route("/report", methods=["GET","POST"])
def report():

    if request.method == "POST":

        description = request.form["description"]
        latitude = request.form["latitude"]
        longitude = request.form["longitude"]

        image = request.files["image"]
        filename = secure_filename(image.filename)

        path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)

        image.save(path)

        complaint = Complaint(
            description=description,
            latitude=latitude,
            longitude=longitude,
            image=filename,
            status="Pending"
        )

        db.session.add(complaint)
        db.session.commit()

        return redirect("/dashboard")

    return render_template("report.html")


# ADMIN
@main.route("/admin")
def admin():

    complaints = Complaint.query.all()

    return render_template("admin.html", complaints=complaints)


# UPDATE STATUS

@main.route("/update/<int:id>")
def update_status(id):
    complaint = Complaint.query.get(id)
    complaint.status = "Resolved"
    db.session.commit()
    return redirect("/dashboard")

# UPLOAD

@main.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)