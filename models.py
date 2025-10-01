# SQLAlchemy models (see canvas)# models.py
from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Patient(Base):
    __tablename__ = 'patients'
    patient_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    dob = Column(Date)
    gender = Column(String(10), default='other')
    email = Column(String(255), unique=True)
    phone = Column(String(20), unique=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    appointments = relationship('Appointment', back_populates='patient', cascade='all, delete')
    insurance = relationship('PatientInsurance', uselist=False, back_populates='patient', cascade='all, delete')

class PatientInsurance(Base):
    __tablename__ = 'patient_insurance'
    insurance_id = Column(Integer, primary_key=True)
    patient_id = Column(Integer, ForeignKey('patients.patient_id', ondelete='CASCADE'), unique=True, nullable=False)
    provider = Column(String(255), nullable=False)
    policy_number = Column(String(100), unique=True, nullable=False)
    coverage_start = Column(Date)
    coverage_end = Column(Date)

    patient = relationship('Patient', back_populates='insurance')

class Doctor(Base):
    __tablename__ = 'doctors'
    doctor_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True)
    phone = Column(String(20), unique=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    appointments = relationship('Appointment', back_populates='doctor')

class Appointment(Base):
    __tablename__ = 'appointments'
    appointment_id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey('patients.patient_id', ondelete='CASCADE'), nullable=False)
    doctor_id = Column(Integer, ForeignKey('doctors.doctor_id', ondelete='SET NULL'))
    appointment_datetime = Column(DateTime, nullable=False)
    reason = Column(String(255))
    status = Column(String(20), default='scheduled')
    room = Column(String(50))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    patient = relationship('Patient', back_populates='appointments')
    doctor = relationship('Doctor', back_populates='appointments')
