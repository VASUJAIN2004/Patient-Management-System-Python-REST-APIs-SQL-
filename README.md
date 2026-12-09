# Patient Management System API

A RESTful Patient Management System built using **Python, FastAPI, and Pydantic**. The application provides APIs to manage patient records, validate patient information, calculate Body Mass Index (BMI), classify BMI categories, and sort patient records.

## Project Overview

This project demonstrates backend development using FastAPI and REST API architecture. It supports complete CRUD operations (Create, Read, Update, Delete) with JSON-based data persistence.

It also uses Pydantic models for data validation and computed fields to automatically calculate patient BMI and its corresponding category.

## Tech Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **Data Validation:** Pydantic
- **Data Storage:** JSON
- **API Server:** Uvicorn
- **API Documentation:** Swagger UI

## Features

- **Patient Registration:** Create new patient records with validated information.
- **View All Patients:** Retrieve all registered patient records.
- **View Individual Patient:** Fetch patient details using a unique patient ID.
- **Update Patient:** Modify existing patient information.
- **Delete Patient:** Remove patient records.
- **BMI Calculation:** Automatically calculate BMI using height and weight.
- **BMI Classification:** Categorize BMI as Underweight, Normal, Overweight, or Obese.
- **Patient Sorting:** Sort patient records by height, weight, or BMI in ascending or descending order.
- **Input Validation:** Validate patient age, gender, height, weight, and other fields using Pydantic.
- **Error Handling:** Handle invalid requests and missing patient records using HTTP exceptions.

## Project Structure

```text
Patient-Management-System/
│
├── main.py
├── patients.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/VASUJAIN2004/Patient-Management-System-Python-REST-APIs-SQL-.git
```

### 2. Navigate to the Project Directory

```bash
cd Patient-Management-System-Python-REST-APIs-SQL-
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install fastapi uvicorn
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

The application will run at:

http://127.0.0.1:8000

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/about` | Project information |
| GET | `/view` | Retrieve all patients |
| GET | `/patient/{patient_id}` | Retrieve a specific patient |
| GET | `/sort` | Sort patients by height, weight, or BMI |
| POST | `/create` | Create a new patient |
| PUT | `/edit/{patient_id}` | Update patient information |
| DELETE | `/delete/{patient_id}` | Delete a patient |

## API Usage Examples

### Create Patient

**POST** `/create`

Example JSON request:

```json
{
    "id": "P001",
    "name": "Rahul Sharma",
    "city": "Delhi",
    "age": 25,
    "gender": "male",
    "height": 1.75,
    "weight": 70
}
```

The API validates the submitted information and automatically calculates BMI and its category.

### Sort Patients

**GET** `/sort?sort_by=bmi&order=asc`

Supported sorting fields:
- height
- weight
- bmi

Sorting order:
- asc
- desc

## BMI Calculation

The application calculates BMI using:

```text
BMI = Weight (kg) / Height (m)²
```

BMI Categories:

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal |
| 25 – 29.9 | Overweight |
| 30 and above | Obese |

## Interactive API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can test all available API endpoints directly through Swagger UI.

## Concepts Demonstrated

- RESTful API development
- FastAPI routing and HTTP methods
- Pydantic data models and validation
- Computed fields
- Python type hints and annotations
- CRUD operations
- JSON file handling
- Exception handling
- Query and path parameters

## Future Enhancements

- Integrate MySQL or PostgreSQL for relational database storage.
- Implement authentication and authorization.
- Add automated API testing using Pytest.
- Containerize the application using Docker.
- Deploy the application to a cloud platform.

## Author

**Vasu Jain**

B.Tech Computer Science Engineering (AI & ML)

- GitHub: https://github.com/VASUJAIN2004
- LinkedIn: https://linkedin.com/in/vasu-jain-539a772b/

---

If you find this project useful, consider giving the repository a star!
