# Pydantic schemas (see canvas)
# schemas.py
from pydantic import BaseModel
from typing import Optional
import datetime

class PatientBase(BaseModel):
    first_name: str
    last_name: str
    dob: Optional[datetime.date]
    gender: Optional[str]
    email: Optional[str]
    phone: Optional[str]

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    dob: Optional[datetime.date]
    gender: Optional[str]
    email: Optional[str]
    phone: Optional[str]

class PatientOut(PatientBase):
    patient_id: int
    created_at: Optional[datetime.datetime]
    class Config:
        orm_mode = True

class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: Optional[int]
    appointment_datetime: datetime.datetime
    reason: Optional[str]
    status: str = 'scheduled'
    room: Optional[str]


class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    appointment_datetime: Optional[datetime.datetime]
    reason: Optional[str]
    status: Optional[str]
    room: Optional[str]

class AppointmentOut(AppointmentBase):
    appointment_id: int
    created_at: Optional[datetime.datetime]
    class Config:
        orm_mode = True
