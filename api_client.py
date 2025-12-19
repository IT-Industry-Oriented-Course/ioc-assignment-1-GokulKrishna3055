"""Mock API client for healthcare services."""
import requests
from typing import List, Optional, Dict, Any
from datetime import datetime, date, timedelta
import random
import string
from schemas import (
    Patient, InsuranceEligibility, AppointmentSlot, Appointment,
    SearchPatientRequest, CheckInsuranceRequest, FindSlotsRequest, BookAppointmentRequest
)
from config import API_BASE_URL, API_TIMEOUT


class MockHealthcareAPI:
    """Mock healthcare API client for demonstration purposes."""
    
    def __init__(self, base_url: str = None):
        self.base_url = base_url or API_BASE_URL
        self._patients_db = self._initialize_patients_db()
        self._appointments_db = []
        self._slots_db = self._initialize_slots_db()
    
    def _initialize_patients_db(self) -> Dict[str, Patient]:
        """Initialize mock patient database."""
        patients = {
            "patient-001": Patient(
                id="patient-001",
                name="Ravi Kumar",
                date_of_birth=date(1985, 5, 15),
                gender="male",
                identifiers=[{"system": "MRN", "value": "MRN-12345"}]
            ),
            "patient-002": Patient(
                id="patient-002",
                name="Priya Sharma",
                date_of_birth=date(1990, 8, 22),
                gender="female",
                identifiers=[{"system": "MRN", "value": "MRN-12346"}]
            ),
            "patient-003": Patient(
                id="patient-003",
                name="Amit Patel",
                date_of_birth=date(1978, 3, 10),
                gender="male",
                identifiers=[{"system": "MRN", "value": "MRN-12347"}]
            ),
        }
        return patients
    
    def _initialize_slots_db(self) -> List[AppointmentSlot]:
        """Initialize mock appointment slots."""
        slots = []
        base_date = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
        
        departments = ["Cardiology", "General Medicine", "Orthopedics", "Neurology", "Psychiatry", "Dentistry"]
        providers = ["Dr. Smith", "Dr. Johnson", "Dr. Williams", "Dr. Brown", "Dr. White", "Dr. Martinez"]
        
        for day_offset in range(1, 15):  # Next 14 days
            for hour in [9, 10, 11, 14, 15, 16]:  # Available hours
                slot_date = base_date + timedelta(days=day_offset, hours=hour - 9)
                dept = departments[day_offset % len(departments)]
                provider = providers[hour % len(providers)]
                
                slots.append(AppointmentSlot(
                    slot_id=f"slot-{len(slots) + 1:03d}",
                    provider_name=provider,
                    department=dept,
                    start_time=slot_date,
                    end_time=slot_date + timedelta(minutes=30),
                    location=f"Main Clinic, Room {200 + (day_offset % 10)}",
                    available=True
                ))
        
        return slots
    
    def search_patient(self, request: SearchPatientRequest) -> List[Patient]:
        """Search for patients by name."""
        results = []
        search_name_lower = request.name.lower()
        
        for patient in self._patients_db.values():
            if search_name_lower in patient.name.lower():
                results.append(patient)
        
        # If no results found and name looks valid, create a new patient (for demo purposes)
        if not results and len(request.name.strip()) > 0:
            # Generate a new patient ID
            new_id = f"patient-{len(self._patients_db) + 1:03d}"
            new_patient = Patient(
                id=new_id,
                name=request.name,
                date_of_birth=None,
                gender=None,
                identifiers=[{"system": "MRN", "value": f"MRN-{random.randint(100000, 999999)}"}]
            )
            self._patients_db[new_id] = new_patient
            results.append(new_patient)
        
        return results
    
    def check_insurance_eligibility(self, request: CheckInsuranceRequest) -> InsuranceEligibility:
        """Check patient insurance eligibility."""
        if request.patient_id not in self._patients_db:
            raise ValueError(f"Patient {request.patient_id} not found")
        
        # Mock insurance data
        providers = ["Blue Cross Blue Shield", "Aetna", "Cigna", "UnitedHealthcare"]
        provider = providers[hash(request.patient_id) % len(providers)]
        
        return InsuranceEligibility(
            patient_id=request.patient_id,
            insurance_provider=provider,
            policy_number=f"{provider[:4].upper()}-{random.randint(100000, 999999)}",
            is_eligible=True,
            coverage_type="Primary",
            effective_date=date(2024, 1, 1),
            expiration_date=date(2024, 12, 31),
            copay_amount=25.00
        )
    
    def find_available_slots(self, request: FindSlotsRequest) -> List[AppointmentSlot]:
        """Find available appointment slots."""
        results = []
        dept_lower = request.department.lower()
        
        # If department doesn't exist in slots, create some for demo
        dept_exists = any(dept_lower in slot.department.lower() for slot in self._slots_db)
        
        if not dept_exists:
            # Create slots for this department
            base_date = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
            providers = ["Dr. White", "Dr. Lee", "Dr. Martinez", "Dr. Chen"]
            
            for day_offset in range(1, 8):  # Next 7 days
                for hour in [9, 10, 11, 14, 15, 16]:
                    slot_date = base_date + timedelta(days=day_offset, hours=hour - 9)
                    provider = providers[day_offset % len(providers)]
                    
                    new_slot = AppointmentSlot(
                        slot_id=f"slot-{len(self._slots_db) + 1:03d}",
                        provider_name=provider,
                        department=request.department,
                        start_time=slot_date,
                        end_time=slot_date + timedelta(minutes=30),
                        location=f"Main Hospital, Floor {3 + (day_offset % 3)}",
                        available=True
                    )
                    self._slots_db.append(new_slot)
        
        for slot in self._slots_db:
            if slot.available and dept_lower in slot.department.lower():
                # Filter by date range if provided
                if request.start_date:
                    if slot.start_time.date() < request.start_date:
                        continue
                if request.end_date:
                    if slot.start_time.date() > request.end_date:
                        continue
                
                results.append(slot)
        
        return results[:10]  # Return top 10 results
    
    def book_appointment(self, request: BookAppointmentRequest, dry_run: bool = False) -> Appointment:
        """Book an appointment."""
        if request.patient_id not in self._patients_db:
            raise ValueError(f"Patient {request.patient_id} not found")
        
        # Find the slot
        slot = None
        for s in self._slots_db:
            if s.slot_id == request.slot_id:
                slot = s
                break
        
        if not slot:
            raise ValueError(f"Slot {request.slot_id} not found")
        
        if not slot.available:
            raise ValueError(f"Slot {request.slot_id} is not available")
        
        patient = self._patients_db[request.patient_id]
        
        appointment = Appointment(
            appointment_id=f"apt-{len(self._appointments_db) + 1:03d}",
            patient_id=request.patient_id,
            patient_name=patient.name,
            provider_name=slot.provider_name,
            department=slot.department,
            appointment_date=slot.start_time,
            location=slot.location,
            status="scheduled" if not dry_run else "dry-run",
            appointment_type=request.appointment_type,
            notes=request.notes
        )
        
        if not dry_run:
            # Mark slot as unavailable
            slot.available = False
            self._appointments_db.append(appointment)
        
        return appointment


# Global API client instance
api_client = MockHealthcareAPI()

