from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ---------------------------------------------
# DATABASE CONFIG (Monolithic - inside app.py)
# ---------------------------------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------------------------------------
# MODEL (User Table)
# ---------------------------------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    age = db.Column(db.Integer)

    def __repr__(self):
        return f"<User {self.name}>"


# ---------------------------------------------
# CREATE DB TABLES
# ---------------------------------------------
@app.before_first_request
def create_tables():
    db.create_all()


# ---------------------------------------------
# POST API (Insert User into DB)
# ---------------------------------------------
# @app.route("/user", methods=["POST"])
# def add_user():
#     data = request.get_json()

#     name = data.get("name")
#     email = data.get("email")
#     age = data.get("age")

#     # Basic validation
#     if not name or not email:
#         return jsonify({"error": "name and email are required!"}), 400

#     # Create record
#     new_user = User(name=name, email=email, age=age)

#     db.session.add(new_user)
#     db.session.commit()

#     return jsonify({
#         "message": "User created successfully",
#         "user": {
#             "id": new_user.id,
#             "name": new_user.name,
#             "email": new_user.email,
#             "age": new_user.age
#         }
#     }), 201

# POST API using app.post and **data unpacking
@app.post("/user")
def create_user():
    data = request.get_json()   # Example: {"name": "Shobana", "email": "...", "age": 28}

    # Basic validation
    if "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email required"}), 400

    # Unpack dictionary into model
    new_user = User(**data)  
    # Same as: User(name=data["name"], email=data["email"], age=data.get("age"))

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "User created",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email,
            
            "age": new_user.age
        }
    }), 201



# ---------------------------------------------
# MAIN
# ---------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
