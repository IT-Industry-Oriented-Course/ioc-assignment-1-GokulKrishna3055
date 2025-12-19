"""FHIR-style data schemas for clinical workflow automation."""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime, date
from enum import Enum


class PatientIdentifier(BaseModel):
    """Patient identifier following FHIR Patient resource."""
    system: str = Field(..., description="Identifier system (e.g., 'MRN', 'SSN')")
    value: str = Field(..., description="Identifier value")
    
    class Config:
        json_schema_extra = {
            "example": {
                "system": "MRN",
                "value": "MRN-12345"
            }
        }


class Patient(BaseModel):
    """Patient resource following FHIR Patient structure."""
    id: Optional[str] = Field(None, description="Patient ID")
    name: str = Field(..., description="Patient full name")
    date_of_birth: Optional[date] = Field(None, description="Date of birth")
    gender: Optional[str] = Field(None, description="Gender (male, female, other)")
    identifiers: List[PatientIdentifier] = Field(default_factory=list, description="Patient identifiers")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "patient-001",
                "name": "Ravi Kumar",
                "date_of_birth": "1985-05-15",
                "gender": "male",
                "identifiers": [
                    {"system": "MRN", "value": "MRN-12345"}
                ]
            }
        }


class InsuranceEligibility(BaseModel):
    """Insurance eligibility information."""
    patient_id: str = Field(..., description="Patient ID")
    insurance_provider: str = Field(..., description="Insurance provider name")
    policy_number: str = Field(..., description="Policy number")
    is_eligible: bool = Field(..., description="Eligibility status")
    coverage_type: str = Field(..., description="Type of coverage (e.g., 'Primary', 'Secondary')")
    effective_date: Optional[date] = Field(None, description="Coverage effective date")
    expiration_date: Optional[date] = Field(None, description="Coverage expiration date")
    copay_amount: Optional[float] = Field(None, description="Copay amount")
    
    class Config:
        json_schema_extra = {
            "example": {
                "patient_id": "patient-001",
                "insurance_provider": "Blue Cross Blue Shield",
                "policy_number": "BCBS-123456",
                "is_eligible": True,
                "coverage_type": "Primary",
                "effective_date": "2024-01-01",
                "expiration_date": "2024-12-31",
                "copay_amount": 25.00
            }
        }


class AppointmentSlot(BaseModel):
    """Available appointment slot."""
    slot_id: str = Field(..., description="Unique slot identifier")
    provider_name: str = Field(..., description="Healthcare provider name")
    department: str = Field(..., description="Department (e.g., 'Cardiology', 'General')")
    start_time: datetime = Field(..., description="Appointment start time")
    end_time: datetime = Field(..., description="Appointment end time")
    location: str = Field(..., description="Appointment location")
    available: bool = Field(True, description="Slot availability")
    
    class Config:
        json_schema_extra = {
            "example": {
                "slot_id": "slot-001",
                "provider_name": "Dr. Smith",
                "department": "Cardiology",
                "start_time": "2024-12-20T10:00:00",
                "end_time": "2024-12-20T10:30:00",
                "location": "Main Clinic, Room 205",
                "available": True
            }
        }


class Appointment(BaseModel):
    """Appointment resource following FHIR Appointment structure."""
    appointment_id: str = Field(..., description="Unique appointment identifier")
    patient_id: str = Field(..., description="Patient ID")
    patient_name: str = Field(..., description="Patient name")
    provider_name: str = Field(..., description="Healthcare provider name")
    department: str = Field(..., description="Department")
    appointment_date: datetime = Field(..., description="Appointment date and time")
    location: str = Field(..., description="Appointment location")
    status: str = Field(..., description="Appointment status (scheduled, confirmed, cancelled)")
    appointment_type: str = Field(..., description="Type of appointment (follow-up, consultation, etc.)")
    notes: Optional[str] = Field(None, description="Additional notes")
    
    class Config:
        json_schema_extra = {
            "example": {
                "appointment_id": "apt-001",
                "patient_id": "patient-001",
                "patient_name": "Ravi Kumar",
                "provider_name": "Dr. Smith",
                "department": "Cardiology",
                "appointment_date": "2024-12-20T10:00:00",
                "location": "Main Clinic, Room 205",
                "status": "scheduled",
                "appointment_type": "follow-up",
                "notes": "Cardiology follow-up appointment"
            }
        }


class SearchPatientRequest(BaseModel):
    """Request schema for patient search."""
    name: str = Field(..., description="Patient name to search for")
    date_of_birth: Optional[date] = Field(None, description="Optional date of birth for verification")


class CheckInsuranceRequest(BaseModel):
    """Request schema for insurance eligibility check."""
    patient_id: str = Field(..., description="Patient ID")


class FindSlotsRequest(BaseModel):
    """Request schema for finding available slots."""
    department: str = Field(..., description="Department name (e.g., 'Cardiology', 'General')")
    start_date: Optional[date] = Field(None, description="Earliest appointment date")
    end_date: Optional[date] = Field(None, description="Latest appointment date")


class BookAppointmentRequest(BaseModel):
    """Request schema for booking appointment."""
    patient_id: str = Field(..., description="Patient ID")
    slot_id: str = Field(..., description="Appointment slot ID")
    appointment_type: str = Field(..., description="Type of appointment")
    notes: Optional[str] = Field(None, description="Additional notes")

