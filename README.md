<<<<<<< HEAD
# Function-Calling LLM Agent for Clinical Workflow Automation

A function-calling LLM agent that interprets natural-language clinical requests and safely interacts with healthcare APIs to perform validated actions. This agent acts as a workflow orchestrator, not a medical advisor.

## 🎨 Beautiful Web UI (Recommended for Demonstrations!)

**Launch the impressive web interface:**

```bash
# Install Streamlit
pip install streamlit

# Run the UI
python run_ui.py
```

Or directly:
```bash
streamlit run app.py
```

The UI will open in your browser with:
- ✨ Beautiful, modern design
- 💬 Natural language query input
- 📊 Visual function execution flow
- 📋 Organized results in tabs
- 📄 Complete JSON output
- 📥 Download functionality

**Perfect for impressing evaluators!** See [UI_GUIDE.md](UI_GUIDE.md) for details.

## 🚀 Quick Start - Automated Demo

**Simply run the automated demo - no user input needed:**

```bash
python run_demo.py
```

or on Windows:
```bash
run_demo.bat
```

This will automatically demonstrate all features with predefined examples!

## Features

- ✅ Natural language interpretation of clinical requests
- ✅ Automatic function selection and execution
- ✅ FHIR-style schema validation
- ✅ Mock healthcare API integration
- ✅ Comprehensive audit logging
- ✅ Dry-run mode for safe testing
- ✅ Safety checks to prevent medical advice

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. The API key is already configured in `config.py`. If you want to use a different key, you can:
   - Set environment variable:
   ```bash
   export HUGGINGFACE_API_KEY="your_api_key_here"
   ```
   - Or create a `.env` file:
   ```
   HUGGINGFACE_API_KEY=your_api_key_here
   ```

## Usage

### 🎯 Impressive Output Mode (Recommended for Demonstrations)

**For impressive, professional output with your query:**

```bash
python query.py --query "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

or using the shorter format:

```bash
py query.py --query "Schedule an psychiatry appointment for patient vigneh next week and book appointment"
```

This will display:
- ✨ Beautiful formatted output with colors and tables
- 📊 Function execution pipeline visualization
- 📄 Complete JSON output for integration
- 📝 Execution metadata and audit trail

**Other options:**
```bash
# JSON only output
python query.py --query "your request" --json-only

# Dry-run mode
python query.py --query "your request" --dry-run
```

### Alternative: Simple JSON Output

**To provide input and get JSON output:**

```bash
python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

**Or use the main script with JSON flag:**
```bash
python main.py --json "your request here"
```

**Interactive JSON mode:**
```bash
python run_interactive_json.py
```

See [README_JSON.md](README_JSON.md) for detailed JSON output documentation.

### Quick Start - Automated Demo

Run the automated demo that showcases all features:

```bash
python run_demo.py
```

or simply:

```bash
python run.py
```

This will automatically run through multiple examples demonstrating:
- Patient search
- Insurance eligibility checking
- Appointment scheduling
- Safety features
- Complete workflows

### Manual Usage

#### Basic Usage

```bash
python main.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
```

#### Dry-Run Mode

```bash
python main.py --dry-run "Schedule an appointment for patient John Doe"
```

#### Interactive Mode

```bash
python main.py --interactive
```

## Available Functions

1. **search_patient()** - Search for patient records by name
2. **check_insurance_eligibility()** - Verify patient insurance coverage
3. **find_available_slots()** - Find available appointment slots
4. **book_appointment()** - Schedule an appointment

## Project Structure

```
.
├── main.py                 # Main CLI interface
├── agent.py                # LLM agent implementation
├── functions.py            # Healthcare function definitions
├── schemas.py              # FHIR-style data schemas
├── api_client.py           # Mock API client
├── logger.py               # Audit logging system
├── config.py               # Configuration management
└── requirements.txt        # Python dependencies
```

## Safety Features

- No medical diagnosis or advice
- All actions are logged and auditable
- Input validation against FHIR schemas
- Dry-run mode prevents accidental changes
- Explicit refusal when actions cannot be safely performed

## 📤 Pushing to GitHub Classroom

To push this project to GitHub Classroom:

1. **Quick Method**: Run `push_to_github.bat` (Windows) or see `QUICK_PUSH.md`
2. **Detailed Guide**: See `GITHUB_PUSH_GUIDE.md` for step-by-step instructions

**Quick Commands:**
```bash
git init
git add .
git commit -m "Clinical Workflow Automation Agent - Complete Project"
git branch -M main
git remote add origin YOUR_GITHUB_CLASSROOM_URL
git push -u origin main
```

## License

Educational project for clinical workflow automation demonstration.

=======
[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/HkHTIwfX)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=22090443&assignment_repo_type=AssignmentRepo)
>>>>>>> 126641ec744a19b6043698098bf915e28cc62f09
