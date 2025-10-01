# CRUD operations (see canvas)
# crud.py
from sqlalchemy.orm import Session
import models
import schemas
from typing import List

# Patients CRUD
def create_patient(db: Session, patient: schemas.PatientCreate):
    db_patient = models.Patient(
        first_name=patient.first_name,
        last_name=patient.last_name,
        dob=patient.dob,
        gender=patient.gender,
        email=patient.email,
        phone=patient.phone
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def get_patient(db: Session, patient_id: int):
    return db.query(models.Patient).filter(models.Patient.patient_id == patient_id).first()

def get_patients(db: Session, skip: int = 0, limit: int = 100) -> List[models.Patient]:
    return db.query(models.Patient).offset(skip).limit(limit).all()

def update_patient(db: Session, patient_id: int, updates: schemas.PatientUpdate):
    db_patient = get_patient(db, patient_id)
    if not db_patient:
        return None
    for field, value in updates.dict(exclude_unset=True).items():
        setattr(db_patient, field, value)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def delete_patient(db: Session, patient_id: int):
    db_patient = get_patient(db, patient_id)
    if not db_patient:
        return None
    db.delete(db_patient)
    db.commit()
    return db_patient

# Appointments CRUD
def create_appointment(db: Session, appt: schemas.AppointmentCreate):
    db_appt = models.Appointment(
        patient_id=appt.patient_id,
        doctor_id=appt.doctor_id,
        appointment_datetime=appt.appointment_datetime,
        reason=appt.reason,
        status=appt.status,
        room=appt.room
    )
    db.add(db_appt)
    db.commit()
    db.refresh(db_appt)
    return db_appt

def get_appointment(db: Session, appointment_id: int):
    return db.query(models.Appointment).filter(models.Appointment.appointment_id == appointment_id).first()

def get_appointments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Appointment).offset(skip).limit(limit).all()

def update_appointment(db: Session, appointment_id: int, updates: schemas.AppointmentUpdate):
    db_appt = get_appointment(db, appointment_id)
    if not db_appt:
        return None
    for field, value in updates.dict(exclude_unset=True).items():
        setattr(db_appt, field, value)
    db.commit()
    db.refresh(db_appt)
    return db_appt

def delete_appointment(db: Session, appointment_id: int):
    db_appt = get_appointment(db, appointment_id)
    if not db_appt:
        return None
    db.delete(db_appt)
    db.commit()
    return db_appt
