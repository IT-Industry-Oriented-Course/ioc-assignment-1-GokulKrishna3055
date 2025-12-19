# JSON Output Mode - User Input Guide

## Quick Start

The agent now supports JSON output format for easy integration and structured responses.

## Method 1: Simple Script (Recommended)

```bash
python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

**Output:** Pure JSON format, ready for parsing

## Method 2: Using Main Script with JSON Flag

```bash
python main.py --json "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

## Method 3: Interactive JSON Mode

```bash
python run_interactive_json.py
```

Then enter your requests one at a time, and get JSON output for each.

## JSON Output Structure

```json
{
  "success": true,
  "refused": false,
  "dry_run": false,
  "user_input": "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility",
  "response": "Agent's natural language response...",
  "session_id": "20241220_143022",
  "function_calls": [
    {
      "function_name": "search_patient",
      "input": {"name": "Ravi Kumar"},
      "output": [
        {
          "id": "patient-001",
          "name": "Ravi Kumar",
          "date_of_birth": "1985-05-15",
          "gender": "male",
          "identifiers": [{"system": "MRN", "value": "MRN-12345"}]
        }
      ]
    },
    {
      "function_name": "check_insurance_eligibility",
      "input": {"patient_id": "patient-001"},
      "output": {
        "patient_id": "patient-001",
        "insurance_provider": "Blue Cross Blue Shield",
        "policy_number": "BCBS-123456",
        "is_eligible": true,
        "coverage_type": "Primary",
        "copay_amount": 25.0
      }
    },
    {
      "function_name": "find_available_slots",
      "input": {"department": "Cardiology"},
      "output": [
        {
          "slot_id": "slot-001",
          "provider_name": "Dr. Smith",
          "department": "Cardiology",
          "start_time": "2024-12-20T10:00:00",
          "location": "Main Clinic, Room 205"
        }
      ]
    },
    {
      "function_name": "book_appointment",
      "input": {
        "patient_id": "patient-001",
        "slot_id": "slot-001",
        "appointment_type": "follow-up"
      },
      "output": {
        "appointment_id": "apt-001",
        "patient_id": "patient-001",
        "patient_name": "Ravi Kumar",
        "provider_name": "Dr. Smith",
        "department": "Cardiology",
        "appointment_date": "2024-12-20T10:00:00",
        "status": "scheduled"
      }
    }
  ]
}
```

## Example Usage

### Example 1: Patient Search
```bash
python run_with_input.py "Search for patient Ravi Kumar"
```

### Example 2: Insurance Check
```bash
python run_with_input.py "Check insurance eligibility for patient-001"
```

### Example 3: Complete Workflow
```bash
python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

### Example 4: Dry-Run Mode
```bash
python run_with_input.py "Book an appointment for patient-001" --dry-run
```

## Integration

The JSON output can be easily:
- Parsed by other applications
- Stored in databases
- Sent via APIs
- Processed by frontend applications
- Used for testing and validation

## Error Handling

If an error occurs, the JSON will include:
```json
{
  "success": false,
  "error": "Error message here",
  "user_input": "your input"
}
```

## Safety Refusals

If the agent refuses a request (e.g., medical advice), the JSON will include:
```json
{
  "success": false,
  "refused": true,
  "refusal_reason": "Request appears to ask for medical advice...",
  "response": "I cannot fulfill this request..."
}
```

