# Clean Output Format Guide

## What Changed

The output has been redesigned to be **clean, focused, and professional** with only essential information displayed.

## New Output Structure

### 1. Clean Header
- Simple, professional banner
- No excessive borders or decorations

### 2. User Request
- Single line display
- Clear and concise

### 3. Essential Results Only
The output now shows **only the final, important results**:

#### Patient Information
- Patient Name
- Patient ID
- Date of Birth (if available)

#### Insurance Eligibility
- Insurance Provider
- Policy Number
- Eligibility Status (Eligible/Not Eligible)
- Copay Amount

#### Available Slots Summary
- Number of slots found (summary only, not full list)

#### Appointment Confirmation
- Appointment ID
- Patient Name
- Provider Name
- Department
- Date & Time
- Location
- Status

### 4. Agent Summary
- Brief summary text (truncated if too long)
- Key information only

### 5. JSON Output
- Complete JSON structure for API integration
- All function calls and results
- Ready for programmatic use

## Example Output

```
🏥 Clinical Workflow Automation Agent
AI-Powered Healthcare Operations Orchestrator

📋 Request: Schedule an psychiatry appointment for patient vigneh next week and book appointment

┌─ Patient Information ─────────────────────────┐
│ 👤 Patient Name    Vigneh                     │
│ 🆔 Patient ID      patient-004                │
└───────────────────────────────────────────────┘

┌─ Insurance Eligibility ────────────────────────┐
│ 🏥 Insurance Provider    Blue Cross Blue Shield│
│ 📄 Policy Number         BCBS-123456          │
│ ✅ Eligibility           Eligible              │
│ 💰 Copay                $25.00                │
└───────────────────────────────────────────────┘

┌───────────────────────────────────────────────┐
│ ✅ Found 10 available appointment slots     │
└───────────────────────────────────────────────┘

┌─ ✅ Appointment Confirmed ────────────────────┐
│ 🆔 Appointment ID    apt-001                 │
│ 👤 Patient           Vigneh                  │
│ 👨‍⚕️ Provider          Dr. White              │
│ 🏥 Department        Psychiatry              │
│ 📅 Date & Time       December 19, 2024 at 09:00 AM│
│ 📍 Location          Main Hospital, Floor 3  │
│ 📋 Status            Scheduled                │
└───────────────────────────────────────────────┘

┌─ Summary ─────────────────────────────────────┐
│ [Brief agent response summary]                │
└───────────────────────────────────────────────┘

┌─ 📄 JSON Output (For API Integration) ───────┐
│ {                                             │
│   "success": true,                            │
│   "results": {                                │
│     "patient": {...},                         │
│     "insurance": {...},                       │
│     "appointment": {...}                      │
│   }                                           │
│ }                                             │
└───────────────────────────────────────────────┘
```

## Key Improvements

✅ **Less Congested** - Removed verbose intermediate steps
✅ **Essential Info Only** - Shows only final results
✅ **Clean Tables** - Professional, easy-to-read format
✅ **Both Formats** - Clean text + Complete JSON
✅ **Better Spacing** - Proper padding and separation
✅ **Focused Display** - No unnecessary details

## Usage

```bash
# Clean output with both text and JSON
python query.py --query "your request here"

# JSON only
python query.py --query "your request here" --json-only
```

## What's Removed

- Verbose function execution pipeline table
- Detailed intermediate steps
- Excessive metadata
- Redundant information
- Long response text (truncated to 200 chars)

## What's Kept

- Essential patient information
- Insurance eligibility details
- Appointment confirmation
- Complete JSON output
- Session tracking
- Audit log reference

The output is now **clean, professional, and focused** on what matters most!

