"""Healthcare function definitions for the LLM agent."""
from typing import List, Dict, Any, Optional
from langchain.tools import tool
from pydantic import BaseModel, Field
from schemas import (
    Patient, InsuranceEligibility, AppointmentSlot, Appointment,
    SearchPatientRequest, CheckInsuranceRequest, FindSlotsRequest, BookAppointmentRequest
)
from api_client import api_client
from logger import audit_logger
from config import DRY_RUN_MODE
import json


class SearchPatientInput(BaseModel):
    """Input schema for search_patient function."""
    name: str = Field(..., description="Patient name to search for (e.g., 'Ravi Kumar')")
    date_of_birth: Optional[str] = Field(None, description="Optional date of birth in YYYY-MM-DD format")


class CheckInsuranceInput(BaseModel):
    """Input schema for check_insurance_eligibility function."""
    patient_id: str = Field(..., description="Patient ID (e.g., 'patient-001')")


class FindSlotsInput(BaseModel):
    """Input schema for find_available_slots function."""
    department: str = Field(..., description="Department name (e.g., 'Cardiology', 'General Medicine')")
    start_date: Optional[str] = Field(None, description="Optional earliest date in YYYY-MM-DD format")
    end_date: Optional[str] = Field(None, description="Optional latest date in YYYY-MM-DD format")


class BookAppointmentInput(BaseModel):
    """Input schema for book_appointment function."""
    patient_id: str = Field(..., description="Patient ID")
    slot_id: str = Field(..., description="Appointment slot ID")
    appointment_type: str = Field(..., description="Type of appointment (e.g., 'follow-up', 'consultation')")
    notes: Optional[str] = Field(None, description="Optional additional notes")


@tool(args_schema=SearchPatientInput)
def search_patient(name: str, date_of_birth: str = None) -> str:
    """
    Search for a patient by name in the healthcare system.
    
    Args:
        name: Patient name to search for (e.g., 'Ravi Kumar')
        date_of_birth: Optional date of birth in YYYY-MM-DD format for verification
    
    Returns:
        JSON string containing list of matching patients with their IDs, names, and identifiers
    """
    try:
        from datetime import datetime
        
        request = SearchPatientRequest(name=name)
        if date_of_birth:
            try:
                request.date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d").date()
            except ValueError:
                pass
        
        audit_logger.log_function_call("search_patient", {"name": name, "date_of_birth": date_of_birth})
        
        patients = api_client.search_patient(request)
        
        result = [{
            "id": p.id,
            "name": p.name,
            "date_of_birth": str(p.date_of_birth) if p.date_of_birth else None,
            "gender": p.gender,
            "identifiers": [{"system": i.system, "value": i.value} for i in p.identifiers]
        } for p in patients]
        
        audit_logger.log_function_result("search_patient", result, success=True)
        
        return json.dumps(result, indent=2)
    
    except Exception as e:
        audit_logger.log_error(e, "search_patient")
        return json.dumps({"error": str(e)})


@tool(args_schema=CheckInsuranceInput)
def check_insurance_eligibility(patient_id: str) -> str:
    """
    Check insurance eligibility for a patient.
    
    Args:
        patient_id: Patient ID (e.g., 'patient-001')
    
    Returns:
        JSON string containing insurance eligibility information including provider, policy number, coverage status, and copay
    """
    try:
        request = CheckInsuranceRequest(patient_id=patient_id)
        
        audit_logger.log_function_call("check_insurance_eligibility", {"patient_id": patient_id})
        
        eligibility = api_client.check_insurance_eligibility(request)
        
        result = {
            "patient_id": eligibility.patient_id,
            "insurance_provider": eligibility.insurance_provider,
            "policy_number": eligibility.policy_number,
            "is_eligible": eligibility.is_eligible,
            "coverage_type": eligibility.coverage_type,
            "effective_date": str(eligibility.effective_date) if eligibility.effective_date else None,
            "expiration_date": str(eligibility.expiration_date) if eligibility.expiration_date else None,
            "copay_amount": eligibility.copay_amount
        }
        
        audit_logger.log_function_result("check_insurance_eligibility", result, success=True)
        
        return json.dumps(result, indent=2)
    
    except Exception as e:
        audit_logger.log_error(e, "check_insurance_eligibility")
        return json.dumps({"error": str(e)})


@tool(args_schema=FindSlotsInput)
def find_available_slots(department: str, start_date: str = None, end_date: str = None) -> str:
    """
    Find available appointment slots for a specific department.
    
    Args:
        department: Department name (e.g., 'Cardiology', 'General Medicine', 'Orthopedics')
        start_date: Optional earliest date in YYYY-MM-DD format
        end_date: Optional latest date in YYYY-MM-DD format
    
    Returns:
        JSON string containing list of available appointment slots with slot IDs, providers, times, and locations
    """
    try:
        from datetime import datetime
        
        request = FindSlotsRequest(department=department)
        if start_date:
            try:
                request.start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
            except ValueError:
                pass
        if end_date:
            try:
                request.end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
            except ValueError:
                pass
        
        audit_logger.log_function_call("find_available_slots", {
            "department": department,
            "start_date": start_date,
            "end_date": end_date
        })
        
        slots = api_client.find_available_slots(request)
        
        result = [{
            "slot_id": s.slot_id,
            "provider_name": s.provider_name,
            "department": s.department,
            "start_time": s.start_time.isoformat(),
            "end_time": s.end_time.isoformat(),
            "location": s.location,
            "available": s.available
        } for s in slots]
        
        audit_logger.log_function_result("find_available_slots", result, success=True)
        
        return json.dumps(result, indent=2)
    
    except Exception as e:
        audit_logger.log_error(e, "find_available_slots")
        return json.dumps({"error": str(e)})


@tool(args_schema=BookAppointmentInput)
def book_appointment(patient_id: str, slot_id: str, appointment_type: str, notes: str = None) -> str:
    """
    Book an appointment for a patient.
    
    Args:
        patient_id: Patient ID (e.g., 'patient-001')
        slot_id: Appointment slot ID (e.g., 'slot-001')
        appointment_type: Type of appointment (e.g., 'follow-up', 'consultation', 'check-up')
        notes: Optional additional notes about the appointment
    
    Returns:
        JSON string containing the booked appointment details including appointment ID, patient info, provider, date, time, and location
    """
    try:
        from config import DRY_RUN_MODE
        
        request = BookAppointmentRequest(
            patient_id=patient_id,
            slot_id=slot_id,
            appointment_type=appointment_type,
            notes=notes
        )
        
        audit_logger.log_function_call("book_appointment", {
            "patient_id": patient_id,
            "slot_id": slot_id,
            "appointment_type": appointment_type,
            "notes": notes
        }, dry_run=DRY_RUN_MODE)
        
        appointment = api_client.book_appointment(request, dry_run=DRY_RUN_MODE)
        
        result = {
            "appointment_id": appointment.appointment_id,
            "patient_id": appointment.patient_id,
            "patient_name": appointment.patient_name,
            "provider_name": appointment.provider_name,
            "department": appointment.department,
            "appointment_date": appointment.appointment_date.isoformat(),
            "location": appointment.location,
            "status": appointment.status,
            "appointment_type": appointment.appointment_type,
            "notes": appointment.notes,
            "dry_run": DRY_RUN_MODE
        }
        
        audit_logger.log_function_result("book_appointment", result, success=True)
        
        return json.dumps(result, indent=2)
    
    except Exception as e:
        audit_logger.log_error(e, "book_appointment")
        return json.dumps({"error": str(e)})


# List of all available tools
CLINICAL_TOOLS = [
    search_patient,
    check_insurance_eligibility,
    find_available_slots,
    book_appointment
]

