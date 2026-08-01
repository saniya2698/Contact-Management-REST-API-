from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# SQLite Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# -----------------------------
# Database Model
# -----------------------------
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

# Create Database
with app.app_context():
    db.create_all()

# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Contact Management REST API",
        "database": "SQLite + SQLAlchemy"
    })

# -----------------------------
# GET All Contacts
# -----------------------------
@app.route("/contacts", methods=["GET"])
def get_contacts():
    contacts = Contact.query.all()
    return jsonify([contact.to_dict() for contact in contacts])

# -----------------------------
# GET Contact by ID
# -----------------------------
@app.route("/contacts/<int:id>", methods=["GET"])
def get_contact(id):
    contact = Contact.query.get(id)

    if contact:
        return jsonify(contact.to_dict())

    return jsonify({"message": "Contact not found"}), 404

# -----------------------------
# POST Add Contact
# -----------------------------
@app.route("/contacts", methods=["POST"])
def add_contact():

    data = request.get_json()

    new_contact = Contact(
        name=data["name"],
        phone=data["phone"],
        email=data["email"]
    )

    db.session.add(new_contact)
    db.session.commit()

    return jsonify({
        "message": "Contact added successfully",
        "contact": new_contact.to_dict()
    }), 201

# -----------------------------
# PUT Update Contact
# -----------------------------
@app.route("/contacts/<int:id>", methods=["PUT"])
def update_contact(id):

    contact = Contact.query.get(id)

    if not contact:
        return jsonify({"message": "Contact not found"}), 404

    data = request.get_json()

    contact.name = data.get("name", contact.name)
    contact.phone = data.get("phone", contact.phone)
    contact.email = data.get("email", contact.email)

    db.session.commit()

    return jsonify({
        "message": "Contact updated successfully",
        "contact": contact.to_dict()
    })

# -----------------------------
# DELETE Contact
# -----------------------------
@app.route("/contacts/<int:id>", methods=["DELETE"])
def delete_contact(id):

    contact = Contact.query.get(id)

    if not contact:
        return jsonify({"message": "Contact not found"}), 404

    db.session.delete(contact)
    db.session.commit()

    return jsonify({"message": "Contact deleted successfully"})

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)