# Quick Reference - JSON Output Mode

## 🎯 For Your Use Case: User Input → JSON Output

### Simple Command
```bash
python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

### What You Get
- Pure JSON output
- All function calls with inputs and outputs
- Structured data ready for parsing
- Session ID for tracking
- Success/error status

## Example Output Structure

```json
{
  "success": true,
  "refused": false,
  "dry_run": false,
  "user_input": "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility",
  "response": "I've successfully scheduled...",
  "session_id": "20241220_143022",
  "function_calls": [
    {
      "function_name": "search_patient",
      "input": {"name": "Ravi Kumar"},
      "output": [{"id": "patient-001", "name": "Ravi Kumar", ...}]
    },
    {
      "function_name": "check_insurance_eligibility",
      "input": {"patient_id": "patient-001"},
      "output": {"is_eligible": true, "insurance_provider": "...", ...}
    },
    {
      "function_name": "find_available_slots",
      "input": {"department": "Cardiology"},
      "output": [{"slot_id": "slot-001", "provider_name": "...", ...}]
    },
    {
      "function_name": "book_appointment",
      "input": {"patient_id": "patient-001", "slot_id": "slot-001", ...},
      "output": {"appointment_id": "apt-001", "status": "scheduled", ...}
    }
  ]
}
```

## Alternative Methods

### Method 1: Using main.py with --json flag
```bash
python main.py --json "your request here"
```

### Method 2: Interactive JSON Mode
```bash
python run_interactive_json.py
```
Then type your requests and get JSON for each.

### Method 3: Dry-Run Mode
```bash
python run_with_input.py "your request" --dry-run
```

## Testing

Test the JSON output:
```bash
python test_json_output.py
```

## Files Created

- `run_with_input.py` - Main script for user input → JSON output
- `run_interactive_json.py` - Interactive mode with JSON
- `main.py` - Updated with `--json` flag
- `README_JSON.md` - Detailed JSON documentation
- `test_json_output.py` - Test script

## Quick Examples

```bash
# Example 1: Patient Search
python run_with_input.py "Search for patient Ravi Kumar"

# Example 2: Insurance Check
python run_with_input.py "Check insurance eligibility for patient-001"

# Example 3: Find Appointments
python run_with_input.py "Find available cardiology appointments"

# Example 4: Complete Workflow (Your Example)
python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

