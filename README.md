# 🏥 FastAPI Patient Management System

A simple REST API built using **FastAPI** and **Pydantic** to manage patient records. The project stores patient information in a JSON file and supports basic CRUD operations.

## 👩‍💻 Author

**Arpita Shukla**

---

## 📌 Features

- Get all patients
- Get patient by ID
- Add a new patient
- JSON file-based storage
- FastAPI Swagger documentation
- Pydantic data validation

---

## 🛠️ Technologies Used

- Python 3.x
- FastAPI
- Pydantic
- Uvicorn
- JSON

---

## 📁 Project Structure

```
Patient-Management-System/
│
├── main.py
├── patients.json
├── README.md
└── requirements.txt
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Patient-Management-System.git
```

### 2. Open the project folder

```bash
cd Patient-Management-System
```

### 3. Create a virtual environment (Optional)

```bash
python -m venv myenv
```

### 4. Activate the virtual environment

**Windows**

```bash
myenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install fastapi uvicorn
```

---

## ▶️ Run the Project

```bash
python -m uvicorn main:app --reload
```

If everything is working correctly, you will see:

```
INFO: Uvicorn running on http://127.0.0.1:8000
```

---

## 📖 API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 📡 API Endpoints

### Home

**GET /**

Response

```json
{
    "message": "Hello FastAPI"
}
```

---

### Get All Patients

**GET /patients**

Returns all patient records.

---

### Get Patient By ID

**GET /patients/{patient_id}**

Example

```
GET /patients/1
```

---

### Add Patient

**POST /patients**

Sample Request

```json
{
    "id": 4,
    "name": "Arpita",
    "age": 21
}
```

Sample Response

```json
{
    "message": "Patient Added Successfully",
    "patient": {
        "id": 4,
        "name": "Arpita",
        "age": 21
    }
}
```

---

## 📂 Sample patients.json

```json
[
    {
        "id": 1,
        "name": "Amit",
        "age": 25
    },
    {
        "id": 2,
        "name": "Rahul",
        "age": 30
    }
]
```

---

## 🔄 Future Improvements

- Update Patient (PUT)
- Delete Patient (DELETE)
- MySQL Database Integration
- SQLAlchemy ORM
- JWT Authentication
- Search & Filter
- Pagination
- Docker Support
- React Frontend
- Deployment on Render/Railway

---

## 📜 License

This project is created for learning and educational purposes.
MIT Licence
---

## ⭐ Support

If you like this project, don't forget to give it a ⭐ on GitHub.

---

## 📧 Author

**Arpita Shukla**

B.Tech (Computer Science & Engineering)

Interested in Python, FastAPI, AI/MLhttps://www.linkedin.com/in/arpita-shukla-621584394/?lipi=urn%3Ali%3Apage%3Ad_flagship3_feed%3BAcP3VAN5SPOee7aQFv8NGA%3D%3D, Data Science, and Generative AI.
# Github : https://github.com/account
# Linkedin : https://www.linkedin.com/in/arpita-shukla-621584394/
