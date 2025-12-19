# 🎯 Impressive Demo Guide for Evaluators

## Quick Start - Impressive Output

Use the `query.py` script for the most impressive, professional output:

```bash
python query.py --query "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
```

or

```bash
py query.py --query "your request here"
```

## What Makes This Impressive?

### ✨ Visual Features

1. **Professional Header Banner**
   - Double-bordered, colorful banner
   - Clear branding and purpose statement

2. **Function Execution Pipeline**
   - Step-by-step visualization
   - Color-coded status indicators
   - Input parameters displayed clearly

3. **Structured Results Display**
   - Color-coded panels (green for success, red for errors)
   - Clear separation of sections
   - Professional typography

4. **Complete Metadata Table**
   - Session tracking
   - Timestamp information
   - Execution statistics

5. **JSON Output Section**
   - Complete API-ready JSON
   - Properly formatted
   - Ready for integration

## Example Output Structure

```
╔═══════════════════════════════════════════════════════════════════════╗
║                                                                       ║
║     🏥  CLINICAL WORKFLOW AUTOMATION AGENT  🏥                       ║
║                                                                       ║
║     AI-Powered Healthcare Operations Orchestrator                    ║
║     Function-Calling LLM Agent for Clinical Workflows                ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝

📋 User Request: [Your query here]

⚙️  FUNCTION EXECUTION PIPELINE
[Table showing all function calls with status]

✅ REQUEST PROCESSED SUCCESSFULLY
[Agent's response]

📊 EXECUTION METADATA
[Session ID, Timestamp, Status, etc.]

📄 JSON OUTPUT (For API Integration)
[Complete JSON structure]
```

## Key Features to Highlight

1. **Automatic Function Selection** - Agent decides which functions to call
2. **Safety Features** - Refuses medical advice requests
3. **Audit Logging** - All actions logged for compliance
4. **Dry-Run Mode** - Safe testing without changes
5. **Structured Output** - Both human-readable and machine-readable

## Best Examples for Demo

### Example 1: Complete Workflow
```bash
python query.py --query "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

### Example 2: Psychiatry Appointment
```bash
python query.py --query "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
```

### Example 3: Patient Search
```bash
python query.py --query "Search for patient Ravi Kumar and check their insurance"
```

### Example 4: Safety Feature
```bash
python query.py --query "What medication should I prescribe for high blood pressure?"
```
(Shows safety refusal)

## Tips for Impressive Demo

1. **Use the `query.py` script** - It has the best formatting
2. **Show the function pipeline** - Demonstrates AI decision-making
3. **Highlight the JSON output** - Shows API integration capability
4. **Mention audit logging** - Important for healthcare compliance
5. **Show safety features** - Critical for healthcare applications

## Command Options

```bash
# Standard impressive output
python query.py --query "your request"

# JSON only (for API integration)
python query.py --query "your request" --json-only

# Dry-run mode (safe testing)
python query.py --query "your request" --dry-run

# Short form
py query.py -q "your request"
```

## What Evaluators Will See

✅ Professional, polished interface
✅ Clear function execution flow
✅ Complete audit trail
✅ Structured, parseable output
✅ Safety features in action
✅ Real-time processing status
✅ Comprehensive metadata

This format is designed to impress and clearly demonstrate the agent's capabilities!

