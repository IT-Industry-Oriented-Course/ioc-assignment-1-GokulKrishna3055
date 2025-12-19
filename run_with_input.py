"""Run the agent with user input and output results in JSON format."""
import json
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.layout import Layout
from rich.text import Text
from rich.columns import Columns
from rich import box
from datetime import datetime
from agent import ClinicalAgent
from logger import audit_logger

console = Console()

def format_json_output(result, user_input, dry_run):
    """Format the result as impressive JSON output."""
    json_output = {
        "success": result.get("success", False),
        "refused": result.get("refused", False),
        "dry_run": dry_run,
        "user_input": user_input,
        "response": result.get("response", ""),
        "session_id": result.get("session_id", ""),
        "function_calls": [],
        "timestamp": datetime.now().isoformat()
    }
    
    # Add function call details
    if result.get("intermediate_steps"):
        for step in result["intermediate_steps"]:
            if len(step) >= 2:
                action = step[0]
                observation = step[1]
                
                # Try to parse observation as JSON if it's a string
                output_data = observation
                if isinstance(observation, str):
                    try:
                        output_data = json.loads(observation)
                    except (json.JSONDecodeError, ValueError):
                        output_data = observation
                
                function_call_info = {
                    "function_name": action.tool if hasattr(action, 'tool') else "unknown",
                    "input": action.tool_input if hasattr(action, 'tool_input') else {},
                    "output": output_data
                }
                json_output["function_calls"].append(function_call_info)
    
    # Add error if present
    if result.get("error"):
        json_output["error"] = result["error"]
    
    # Add refusal reason if present
    if result.get("reason"):
        json_output["refusal_reason"] = result["reason"]
    
    return json_output

def extract_final_results(result, function_calls):
    """Extract final, essential results from function calls."""
    final_results = {
        "patient": None,
        "insurance": None,
        "appointment": None,
        "slots_found": 0
    }
    
    for call in function_calls:
        func_name = call.get("function_name", "")
        output = call.get("output", {})
        
        if func_name == "search_patient":
            if isinstance(output, str):
                try:
                    patients = json.loads(output)
                    if isinstance(patients, list) and len(patients) > 0:
                        final_results["patient"] = patients[0]
                except:
                    pass
            elif isinstance(output, list) and len(output) > 0:
                final_results["patient"] = output[0]
        
        elif func_name == "check_insurance_eligibility":
            if isinstance(output, str):
                try:
                    final_results["insurance"] = json.loads(output)
                except:
                    pass
            elif isinstance(output, dict):
                final_results["insurance"] = output
        
        elif func_name == "find_available_slots":
            if isinstance(output, str):
                try:
                    slots = json.loads(output)
                    final_results["slots_found"] = len(slots) if isinstance(slots, list) else 0
                except:
                    pass
            elif isinstance(output, list):
                final_results["slots_found"] = len(output)
        
        elif func_name == "book_appointment":
            if isinstance(output, str):
                try:
                    final_results["appointment"] = json.loads(output)
                except:
                    pass
            elif isinstance(output, dict):
                final_results["appointment"] = output
    
    return final_results

def print_clean_output(result, user_input, dry_run):
    """Print clean, essential output only."""
    
    # Header
    console.print("\n")
    console.print(Panel.fit(
        "[bold bright_cyan]🏥 Clinical Workflow Automation Agent[/bold bright_cyan]\n"
        "[dim]AI-Powered Healthcare Operations Orchestrator[/dim]",
        border_style="bright_cyan",
        box=box.ROUNDED
    ))
    console.print()
    
    # User Request
    console.print(f"[bold yellow]📋 Request:[/bold yellow] [white]{user_input}[/white]\n")
    
    if dry_run:
        console.print(Panel(
            "[bold yellow]⚠️  DRY-RUN MODE: No actual changes will be made[/bold yellow]",
            border_style="yellow",
            box=box.ROUNDED
        ))
        console.print()
    
    # Format JSON to extract results
    json_output = format_json_output(result, user_input, dry_run)
    final_results = extract_final_results(result, json_output.get("function_calls", []))
    
    # Patient Information
    if final_results["patient"]:
        patient = final_results["patient"]
        patient_table = Table(show_header=False, box=box.SIMPLE, border_style="dim")
        patient_table.add_column("Field", style="cyan", width=15)
        patient_table.add_column("Value", style="white")
        
        patient_table.add_row("👤 Patient Name", patient.get("name", "N/A"))
        patient_table.add_row("🆔 Patient ID", patient.get("id", "N/A"))
        
        console.print(Panel(
            patient_table,
            title="[bold green]Patient Information[/bold green]",
            border_style="green",
            box=box.ROUNDED
        ))
        console.print()
    
    # Insurance Information
    if final_results["insurance"]:
        insurance = final_results["insurance"]
        insurance_table = Table(show_header=False, box=box.SIMPLE, border_style="dim")
        insurance_table.add_column("Field", style="cyan", width=20)
        insurance_table.add_column("Value", style="white")
        
        insurance_table.add_row("🏥 Insurance Provider", insurance.get("insurance_provider", "N/A"))
        insurance_table.add_row("📄 Policy Number", insurance.get("policy_number", "N/A"))
        insurance_table.add_row("✅ Eligibility", "[bold green]Eligible[/bold green]" if insurance.get("is_eligible") else "[bold red]Not Eligible[/bold red]")
        insurance_table.add_row("💰 Copay", f"${insurance.get('copay_amount', 0):.2f}")
        
        console.print(Panel(
            insurance_table,
            title="[bold green]Insurance Eligibility[/bold green]",
            border_style="green",
            box=box.ROUNDED
        ))
        console.print()
    
    # Available Slots Summary
    if final_results["slots_found"] > 0:
        console.print(Panel(
            f"[bold green]✅ Found {final_results['slots_found']} available appointment slots[/bold green]",
            border_style="green",
            box=box.ROUNDED
        ))
        console.print()
    
    # Appointment Confirmation
    if final_results["appointment"]:
        apt = final_results["appointment"]
        apt_table = Table(show_header=False, box=box.SIMPLE, border_style="dim")
        apt_table.add_column("Field", style="cyan", width=20)
        apt_table.add_column("Value", style="white")
        
        apt_table.add_row("🆔 Appointment ID", apt.get("appointment_id", "N/A"))
        apt_table.add_row("👤 Patient", apt.get("patient_name", "N/A"))
        apt_table.add_row("👨‍⚕️ Provider", apt.get("provider_name", "N/A"))
        apt_table.add_row("🏥 Department", apt.get("department", "N/A"))
        
        if apt.get("appointment_date"):
            try:
                from datetime import datetime
                if isinstance(apt["appointment_date"], str):
                    dt = datetime.fromisoformat(apt["appointment_date"].replace('Z', '+00:00'))
                    apt_table.add_row("📅 Date & Time", dt.strftime("%B %d, %Y at %I:%M %p"))
            except:
                apt_table.add_row("📅 Date & Time", str(apt.get("appointment_date", "N/A")))
        
        apt_table.add_row("📍 Location", apt.get("location", "N/A"))
        apt_table.add_row("📋 Status", f"[bold green]{apt.get('status', 'N/A').title()}[/bold green]")
        
        console.print(Panel(
            apt_table,
            title="[bold green]✅ Appointment Confirmed[/bold green]",
            border_style="green",
            box=box.ROUNDED
        ))
        console.print()
    
    # Agent Response Summary (truncated)
    if result.get("response"):
        response_text = result.get("response", "")
        if len(response_text) > 200:
            response_text = response_text[:200] + "..."
        
        console.print(Panel(
            f"[white]{response_text}[/white]",
            title="[bold cyan]Summary[/bold cyan]",
            border_style="cyan",
            box=box.ROUNDED
        ))
        console.print()
    
    # JSON Output
    console.print(Panel(
        "[bold bright_cyan]📄 JSON Output (For API Integration)[/bold bright_cyan]",
        border_style="bright_cyan",
        box=box.ROUNDED
    ))
    console.print()
    console.print(json.dumps(json_output, indent=2, ensure_ascii=False))
    console.print()
    
    # Footer
    console.print(Panel.fit(
        f"[dim]Session: {result.get('session_id', 'N/A')} | Audit Log: clinical_agent_audit.log[/dim]",
        border_style="dim",
        box=box.SIMPLE
    ))
    console.print()

def run_with_input(user_input: str, dry_run: bool = False, json_only: bool = False):
    """Process user input and return JSON formatted result."""
    try:
        # Initialize agent
        agent = ClinicalAgent(dry_run=dry_run)
        
        # Process request
        result = agent.process_request(user_input)
        
        if json_only:
            # Return JSON only
            return format_json_output(result, user_input, dry_run)
        else:
            # Print clean output
            print_clean_output(result, user_input, dry_run)
            # Also return JSON for programmatic use
            return format_json_output(result, user_input, dry_run)
    
    except Exception as e:
        error_output = {
            "success": False,
            "error": str(e),
            "user_input": user_input,
            "timestamp": datetime.now().isoformat()
        }
        if json_only:
            return error_output
        else:
            console.print(Panel(
                f"[bold red]❌ Error: {str(e)}[/bold red]",
                title="[bold red]Error[/bold red]",
                border_style="red"
            ))
            return error_output


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        console.print("\n[bold cyan]Clinical Workflow Automation Agent[/bold cyan]\n")
        console.print("[yellow]Usage:[/yellow] python run_with_input.py \"your request here\" [options]\n")
        console.print("[yellow]Options:[/yellow]")
        console.print("  --dry-run    Run in dry-run mode (no actual changes)")
        console.print("  --json-only  Output only JSON (no formatted display)\n")
        console.print("[yellow]Example:[/yellow]")
        console.print('  python run_with_input.py "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"\n')
        sys.exit(1)
    
    user_input = sys.argv[1]
    dry_run = "--dry-run" in sys.argv or "-d" in sys.argv
    json_only = "--json-only" in sys.argv or "-j" in sys.argv
    
    # Process and get result
    result = run_with_input(user_input, dry_run, json_only)
    
    # If json_only, print just the JSON
    if json_only:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
