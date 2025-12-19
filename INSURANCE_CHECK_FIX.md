# Insurance Check Fix

## Problem
The agent was not automatically checking insurance eligibility when booking appointments, even though this is a critical step in healthcare workflows.

## Solution Implemented

### 1. Automatic Insurance Check
The agent now **automatically checks insurance eligibility** when:
- User requests to book an appointment
- User requests to schedule an appointment
- User explicitly mentions "insurance" or "eligibility"

### 2. Improved Workflow Logic
The agent now follows this intelligent workflow:
1. **Search Patient** - Finds or creates patient record
2. **Check Insurance** - Automatically verifies eligibility (when booking)
3. **Find Available Slots** - Searches for appointment slots
4. **Book Appointment** - Schedules using patient_id and slot_id from previous steps

### 3. Smart Result Chaining
- Patient ID from search results is automatically used for insurance check
- Slot ID from available slots is automatically used for booking
- No need to manually specify IDs

### 4. Enhanced Patient Search
- Better name extraction (handles "Vigneh", "Ravi Kumar", etc.)
- Creates new patient records if not found (for demo purposes)
- Supports regex-based name extraction

### 5. Department Support
- Added Psychiatry department
- Auto-creates slots for departments that don't exist yet
- Better department name matching

## Example

**Before:**
```bash
Query: "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
Result: ❌ Insurance check skipped
```

**After:**
```bash
Query: "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
Result: ✅ 
  1. Search patient: Vigneh
  2. Check insurance eligibility (automatic!)
  3. Find available slots: Psychiatry
  4. Book appointment
```

## Code Changes

### `agent_simple.py`
- Updated `_extract_tool_calls()` to automatically include insurance check when booking
- Added `_extract_patient_name()` for better name extraction
- Added `_extract_department()` for department detection
- Improved `process_request()` to chain results between tool calls

### `api_client.py`
- Added Psychiatry to departments
- Enhanced `search_patient()` to create new patients if not found
- Enhanced `find_available_slots()` to create slots for new departments

## Testing

Test with:
```bash
python query.py --query "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
```

You should now see:
- ✅ Patient search
- ✅ Insurance eligibility check (automatic!)
- ✅ Available slots found
- ✅ Appointment booked

## Key Improvement

**Insurance check is now automatic when booking appointments** - this is the standard workflow in healthcare systems and ensures compliance and proper billing.

