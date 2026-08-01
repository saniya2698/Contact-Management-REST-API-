# 📇 Contact Management REST API

A professional RESTful API built with **Flask**, **Flask-SQLAlchemy**, and **SQLite** that performs complete **CRUD (Create, Read, Update, Delete)** operations for managing contacts. The project demonstrates backend development concepts, REST API design, and database integration using SQLAlchemy ORM.

---

## 🚀 Features

- ✅ Create a new contact
- ✅ View all contacts
- ✅ View a contact by ID
- ✅ Update existing contact details
- ✅ Delete a contact
- ✅ SQLite database integration
- ✅ SQLAlchemy ORM support
- ✅ JSON request and response format
- ✅ RESTful API architecture
- ✅ Thunder Client / Postman compatible

---

## 🛠️ Tech Stack

- **Python 3**
- **Flask**
- **Flask-SQLAlchemy**
- **SQLite**
- **JSON**
- **Thunder Client / Postman**
- **Visual Studio Code**

---

## 📁 Project Structure

```text
Contact-Management-REST-API/
│
├── app.py                  # Main Flask application
├── contacts.db             # SQLite database (auto-generated)
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── screenshots/            # API testing screenshots
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Contact-Management-REST-API.git
```

### 2. Navigate to the Project

```bash
cd Contact-Management-REST-API
```

### 3. Create a Virtual Environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

The server will start at:

```text
http://127.0.0.1:5000
```

---

# 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/contacts` | Get all contacts |
| GET | `/contacts/<id>` | Get contact by ID |
| POST | `/contacts` | Add a new contact |
| PUT | `/contacts/<id>` | Update contact |
| DELETE | `/contacts/<id>` | Delete contact |

---

## 📤 Sample Request (POST)

```json
{
    "name": "Saniya",
    "phone": "9876543210",
    "email": "saniya@gmail.com"
}
```

---

## 📥 Sample Response

```json
{
    "message": "Contact added successfully",
    "contact": {
        "id": 1,
        "name": "Saniya",
        "phone": "9876543210",
        "email": "saniya@gmail.com"
    }
}
```

---

## 🗄️ Database

The project uses **SQLite** as the database and **Flask-SQLAlchemy** as the ORM.

### Contact Table

| Column | Type |
|---------|------|
| id | Integer (Primary Key) |
| name | String |
| phone | String |
| email | String |

The database file (`contacts.db`) is created automatically when the application is run for the first time.

---

## 🧪 API Testing

The API was tested using **Thunder Client** and **Postman**.

### Tested Operations

- ✅ GET All Contacts
- ✅ GET Contact by ID
- ✅ POST New Contact
- ✅ PUT Update Contact
- ✅ DELETE Contact

---

## 📸 Screenshots

Add your project screenshots inside the `screenshots` folder.

Example:

```
screenshots/
│
├── home.png
├── get_contacts.png
├── add_contact.png
├── update_contact.png
└── delete_contact.png
```

---

## 📚 Learning Outcomes

Through this project, I learned:

- Building RESTful APIs using Flask
- Implementing CRUD operations
- Using SQLAlchemy ORM
- Integrating SQLite database
- Handling JSON requests and responses
- Working with HTTP methods (GET, POST, PUT, DELETE)
- Testing APIs using Thunder Client/Postman
- Organizing a Python backend project

---

## 🔮 Future Improvements

- User Authentication (JWT)
- Search Contacts
- Pagination
- Input Validation
- Email Verification
- Contact Categories
- MySQL/PostgreSQL Support
- Docker Deployment
- Frontend Integration (React/Angular)

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📄 License

This project is developed for educational and learning purposes.

---

## 👩‍💻 Author

**Saniya Shaikh**

- GitHub: https://github.com/your-username

---

⭐ If you found this project helpful, consider giving it a **Star** on GitHub!
