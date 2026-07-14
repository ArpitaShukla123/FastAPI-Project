from pydantic import BaseModel
from fastapi import FastAPI
import json

app = FastAPI()

class Patients(BaseModel):
    id:int
    name:str
    age:int

def data():
    with open("patients.json", "r") as f:
        return json.load(f)

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/patients")
def patients():
    return data()
@app.get("/patients/{patients_id}")
def get_patient(patient_id:int):
    patients = data()

    for patient in patients:
            if patient["id"] == patient_id:
                return patient
    
            return {"message": "Patient not found"}
    



@app.post("/patients")
def add_patient(patient: Patients):

    patients = data()
    for p in patients:
        if p["id"] == patient.id:
            return {"message": "Patient ID already exists"}

    patients.append(patient.model_dump())

    with open("patients.json", "w") as f:
        json.dump(patients, f, indent=4)

    return {
        "message": "Patient Added Successfully",
        "patient": patient
    }    
    
    