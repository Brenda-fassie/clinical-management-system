from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

# Uncomment the line below to create tables automatically if needed
# Base.metadata.create_all(bind=engine)

app = FastAPI(title='Clinic Booking API')

@app.get("/")
def read_root():
    return {"message": "Welcome to Clinic Booking API"}

# Patients endpoints
@app.post('/patients', response_model=schemas.PatientOut)
def create_patient_endpoint(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)

@app.get('/patients', response_model=list[schemas.PatientOut])
def list_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_patients(db, skip, limit)

@app.get('/patients/{patient_id}', response_model=schemas.PatientOut)
def get_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):
    p = crud.get_patient(db, patient_id)
    if not p:
        raise HTTPException(status_code=404, detail='Patient not found')
    return p

@app.put('/patients/{patient_id}', response_model=schemas.PatientOut)
def update_patient_endpoint(patient_id: int, updates: schemas.PatientUpdate, db: Session = Depends(get_db)):
    p = crud.update_patient(db, patient_id, updates)
    if not p:
        raise HTTPException(status_code=404, detail='Patient not found')
    return p

@app.delete('/patients/{patient_id}', response_model=schemas.PatientOut)
def delete_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):
    p = crud.delete_patient(db, patient_id)
    if not p:
        raise HTTPException(status_code=404, detail='Patient not found')
    return p

# Appointments endpoints
@app.post('/appointments', response_model=schemas.AppointmentOut)
def create_appointment_endpoint(appt: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    if not crud.get_patient(db, appt.patient_id):
        raise HTTPException(status_code=400, detail='Patient does not exist')
    return crud.create_appointment(db, appt)

@app.get('/appointments', response_model=list[schemas.AppointmentOut])
def list_appointments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_appointments(db, skip, limit)

@app.get('/appointments/{appointment_id}', response_model=schemas.AppointmentOut)
def get_appointment_endpoint(appointment_id: int, db: Session = Depends(get_db)):
    a = crud.get_appointment(db, appointment_id)
    if not a:
        raise HTTPException(status_code=404, detail='Appointment not found')
    return a

@app.put('/appointments/{appointment_id}', response_model=schemas.AppointmentOut)
def update_appointment_endpoint(appointment_id: int, updates: schemas.AppointmentUpdate, db: Session = Depends(get_db)):
    a = crud.update_appointment(db, appointment_id, updates)
    if not a:
        raise HTTPException(status_code=404, detail='Appointment not found')
    return a

@app.delete('/appointments/{appointment_id}', response_model=schemas.AppointmentOut)
def delete_appointment_endpoint(appointment_id: int, db: Session = Depends(get_db)):
    a = crud.delete_appointment(db, appointment_id)
    if not a:
        raise HTTPException(status_code=404, detail='Appointment not found')
    return a