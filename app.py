from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employees.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    department = db.Column(db.String(100), nullable=False)


@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    if not data or not all(
        data.get(field) for field in ["name", "email", "department"]
    ):
        return jsonify({"error": "All fields are required"}), 400

    employee = Employee(
        name=data["name"],
        email=data["email"],
        department=data["department"]
    )

    try:
        db.session.add(employee)
        db.session.commit()
        return jsonify({"message": "Employee added successfully"}), 201
    except Exception:
        db.session.rollback()
        return jsonify({"error": "Email already exists or invalid data"}), 400


@app.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()

    return jsonify([
        {
            "id": emp.id,
            "name": emp.name,
            "email": emp.email,
            "department": emp.department
        }
        for emp in employees
    ])


@app.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    employee = db.session.get(Employee, employee_id)

    if not employee:
        return jsonify({"error": "Employee not found"}), 404

    return jsonify({
        "id": employee.id,
        "name": employee.name,
        "email": employee.email,
        "department": employee.department
    })


@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    employee = db.session.get(Employee, employee_id)

    if not employee:
        return jsonify({"error": "Employee not found"}), 404

    db.session.delete(employee)
    db.session.commit()

    return jsonify({"message": "Employee deleted successfully"})


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
  
