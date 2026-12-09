from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()


# ---------------- PATIENT MODEL ----------------

class Patient(BaseModel):

    id: Annotated[str, Field(..., description="ID of patient", examples=["P001"])]
    name: Annotated[str, Field(..., description="Name of patient")]
    city: Annotated[str, Field(..., description="City of patient")]
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of patient")]
    gender: Annotated[Literal["male", "female", "others"], Field(...,description="Gender of patient")]
    height: Annotated[float, Field(..., gt=0, description="Height in meters")]
    weight: Annotated[float, Field(..., gt=0, description="Weight in kg")]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5:
            return "Underweight"

        elif self.bmi < 25:
            return "Normal"

        elif self.bmi < 30:
            return "Overweight"

        else:
            return "Obese"


# ---------------- UPDATE MODEL ----------------

class PatientUpdate(BaseModel):

    name: Optional[str] = None
    city: Optional[str] = None
    age: Optional[int] = Field(default=None, gt=0, lt=120)
    gender: Optional[Literal["male", "female", "others"]] = None
    height: Optional[float] = Field(default=None, gt=0)
    weight: Optional[float] = Field(default=None, gt=0)


# ---------------- JSON FUNCTIONS ----------------

def load_data():

    with open("patients.json", "r") as f:
        data = json.load(f)

    return data


def save_data(data):

    with open("patients.json", "w") as f:
        json.dump(data, f, indent=4)


# ---------------- HOME ----------------

@app.get("/")
def hello():

    return {"message": "Patient Management System API"}


@app.get("/about")
def about():

    return {
        "message": "A fully functional API to manage your patient records"
    }


# ---------------- VIEW ALL PATIENTS ----------------

@app.get("/view")
def view():

    data = load_data()

    return data


# ---------------- VIEW SINGLE PATIENT ----------------

@app.get("/patient/{patient_id}")
def view_patient(
    patient_id: str = Path(..., description="ID of patient", examples=["P001"])
):

    data = load_data()

    if patient_id in data:
        return data[patient_id]

    raise HTTPException(status_code=404, detail="Patient not found")


# ---------------- SORT PATIENTS ----------------

@app.get("/sort")
def sort_patients(
    sort_by: str = Query(..., description="Sort by height, weight or bmi"),
    order: str = Query("asc", description="asc or desc")
):

    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid field. Select from {valid_fields}"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order. Select asc or desc"
        )

    data = load_data()

    sort_order = True if order == "desc" else False

    sorted_data = sorted(
        data.values(),
        key=lambda x: x.get(sort_by, 0),
        reverse=sort_order
    )

    return sorted_data


# ---------------- CREATE PATIENT ----------------

@app.post("/create")
def create_patient(patient: Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(
            status_code=400,
            detail="Patient already exists"
        )

    data[patient.id] = patient.model_dump(exclude={"id"})

    save_data(data)

    return JSONResponse(
        status_code=201,
        content={"message": "Patient created successfully"}
    )


# ---------------- UPDATE PATIENT ----------------

@app.put("/edit/{patient_id}")
def update_patient(
    patient_id: str,
    patient_update: PatientUpdate
):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(
        exclude_unset=True
    )

    for key, value in updated_patient_info.items():

        if value is not None:
            existing_patient_info[key] = value

    existing_patient_info["id"] = patient_id

    patient_pydantic_obj = Patient(**existing_patient_info)

    existing_patient_info = patient_pydantic_obj.model_dump(
        exclude={"id"}
    )

    data[patient_id] = existing_patient_info

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={"message": "Patient updated successfully"}
    )


# ---------------- DELETE PATIENT ----------------

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    del data[patient_id]

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={"message": "Patient deleted successfully"}
    )
