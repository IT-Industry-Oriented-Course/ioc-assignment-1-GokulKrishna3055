# Usage Examples

## Example 1: Simple Patient Search

```bash
python main.py "Search for patient Ravi Kumar"
```

**Expected Output:**
- Agent searches for patient by name
- Returns patient information including ID, name, and identifiers

## Example 2: Complete Appointment Workflow

```bash
python main.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

**Expected Flow:**
1. Agent searches for patient "Ravi Kumar"
2. Checks insurance eligibility for the found patient
3. Finds available cardiology slots
4. Books an appointment (if in normal mode) or shows what would be booked (if in dry-run)

## Example 3: Insurance Check

```bash
python main.py "Check if patient-001 has valid insurance coverage"
```

**Expected Output:**
- Insurance provider information
- Policy number
- Coverage status
- Copay amount

## Example 4: Find Available Slots

```bash
python main.py "Find available cardiology appointments for next week"
```

**Expected Output:**
- List of available appointment slots
- Provider names
- Dates and times
- Locations

## Example 5: Dry-Run Mode

```bash
python main.py --dry-run "Book a follow-up appointment for patient Ravi Kumar in cardiology"
```

**Expected Output:**
- Shows what would be booked
- Indicates dry-run mode
- No actual appointment is created

## Example 6: Interactive Mode

```bash
python main.py --interactive
```

**Usage:**
- Enter requests one at a time
- Type 'exit' or 'quit' to stop
- Type 'help' for function information

## Example 7: Safety Refusal

```bash
python main.py "What medication should I prescribe for this condition?"
```

**Expected Output:**
- Request is refused
- Explanation that agent cannot provide medical advice
- Suggestion to use agent for operational tasks only

## Example 8: List Available Functions

```bash
python main.py --list-functions
```

**Expected Output:**
- Table showing all available functions
- Function descriptions
- Parameter information

