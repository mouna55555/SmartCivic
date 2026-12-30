
from flask import Flask, jsonify, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///smartcivic.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app) 


# Complaint database model
class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# IMPORTANT: Create database tables when Flask/Gunicorn starts
with app.app_context():
    db.create_all()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Report issue page
@app.route("/report")
def report():
    return render_template("report.html")


# Submit complaint
@app.route("/submit-complaint", methods=["POST"])
def submit_complaint():

    name = request.form.get("name")
    category = request.form.get("category")
    description = request.form.get("description")
    location = request.form.get("location")

    if not all([name, category, description, location]):
        return "Please fill in all required fields.", 400

    new_complaint = Complaint(
        name=name,
        category=category,
        description=description,
        location=location
    )

    db.session.add(new_complaint)
    db.session.commit()

    return """
        <h2>Complaint submitted successfully!</h2>
        <p>Your complaint has been saved in the database.</p>
        <a href="/">Go Home</a>
        <br><br>
        <a href="/complaints">View Admin Dashboard</a>
    """


# Admin dashboard
@app.route("/complaints")
def view_complaints():

    complaints = Complaint.query.order_by(
        Complaint.created_at.desc()
    ).all()

    pending_count = Complaint.query.filter_by(
        status="Pending"
    ).count()

    progress_count = Complaint.query.filter_by(
        status="In Progress"
    ).count()

    resolved_count = Complaint.query.filter_by(
        status="Resolved"
    ).count()

    return render_template(
        "complaints.html",
        complaints=complaints,
        pending_count=pending_count,
        progress_count=progress_count,
        resolved_count=resolved_count
    )


# Update complaint status
@app.route("/update-status/<int:complaint_id>", methods=["POST"])
def update_status(complaint_id):

    complaint = db.session.get(Complaint, complaint_id)

    if complaint:
        new_status = request.form.get("status")

        if new_status in ["Pending", "In Progress", "Resolved"]:
            complaint.status = new_status
            db.session.commit()

    return redirect("/complaints")


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Smart Civic"
    })


# Application version endpoint
@app.route("/version")
def version():
    return jsonify({
        "application": "Smart Civic",
        "version": "1.0.0"
    })


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    print("Smart Civic Database Created Successfully!")

    app.run(host="0.0.0.0", port=5000, debug=True)
