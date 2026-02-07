from flask_sqlalchemy import SQLAlchemy
from flask import Flask, request, jsonify

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"

db = SQLAlchemy(app)

class EmployeeModel(db.Model):
    __tablename__ = "Employee"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20))
    age = db.Column(db.Integer)
    salary = db.Column(db.Float)

@app.route("/post_data", methods=["POST"])
def post_data():
    data = request.get_json()

    emp_data = EmployeeModel(**data)
    db.session.add(emp_data)
    db.session.commit()

    return jsonify({"message": "Employee added!", "id": emp_data.id})

if __name__=="__main__":
    app.run(debug=True)
