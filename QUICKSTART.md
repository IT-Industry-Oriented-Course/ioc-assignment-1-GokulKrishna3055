# Quick Start Guide

## Prerequisites

- Python 3.8 or higher
- Hugging Face account with API key (already configured in the project)

## Installation Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify Installation**
   ```bash
   python main.py --list-functions
   ```

## Running Your First Request

### 🚀 Quick Start - Automated Demo (Easiest Way)

Simply run the automated demo:

```bash
python run_demo.py
```

This will automatically demonstrate all features with predefined examples. No input needed!

### Manual Usage Examples

#### Basic Example
```bash
python main.py "Search for patient Ravi Kumar"
```

#### Complete Workflow Example
```bash
python main.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

#### Interactive Mode
```bash
python main.py --interactive
```

#### Dry-Run Mode (Safe Testing)
```bash
python main.py --dry-run "Book an appointment for patient-001"
```

## Understanding the Output

1. **Function Calls**: The agent will automatically call the necessary functions
2. **Structured Response**: Results are returned in a structured format
3. **Audit Log**: All actions are logged to `clinical_agent_audit.log`

## Troubleshooting

### If you get API errors:
- Check that your Hugging Face API key is valid
- Verify you have access to the model
- Check your internet connection

### If functions don't execute:
- The agent uses LangChain's ReAct agent which may take a moment to reason
- Check the audit log for detailed execution steps
- Try rephrasing your request more explicitly

### Model Loading Issues:
- The agent will try multiple models if the primary one fails
- Check Hugging Face model availability
- Some models may require specific access permissions

## Next Steps

- Read `examples.md` for more usage examples
- Check `README.md` for detailed documentation
- Review `clinical_agent_audit.log` to see all logged actions

