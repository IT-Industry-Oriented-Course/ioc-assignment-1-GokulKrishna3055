"""Enhanced query interface with clean, impressive output formatting."""
import json
import sys
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.text import Text
from datetime import datetime
try:
    from agent import ClinicalAgent
except ImportError:
    from agent_simple import ClinicalAgent
from logger import audit_logger

console = Console()

def print_clean_header():
    """Print clean header banner."""
    console.print("\n")
    console.print(Panel.fit(
        "[bold bright_cyan]🏥 Clinical Workflow Automation Agent[/bold bright_cyan]\n"
        "[dim]AI-Powered Healthcare Operations Orchestrator[/dim]",
        border_style="bright_cyan",
        box=box.ROUNDED
    ))
    console.print()

def print_user_request(user_input: str):
    """Print user request cleanly."""
    console.print(f"[bold yellow]📋 Request:[/bold yellow] [white]{user_input}[/white]\n")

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

def print_clean_results(final_results, result):
    """Print clean, essential results only."""
    
    # Patient Information
    if final_results["patient"]:
        patient = final_results["patient"]
        patient_table = Table(show_header=False, box=box.SIMPLE, border_style="dim")
        patient_table.add_column("Field", style="cyan", width=15)
        patient_table.add_column("Value", style="white")
        
        patient_table.add_row("👤 Patient Name", patient.get("name", "N/A"))
        patient_table.add_row("🆔 Patient ID", patient.get("id", "N/A"))
        if patient.get("date_of_birth"):
            patient_table.add_row("📅 Date of Birth", str(patient.get("date_of_birth")))
        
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
        insurance_table.add_row("✅ Eligibility Status", "[bold green]Eligible[/bold green]" if insurance.get("is_eligible") else "[bold red]Not Eligible[/bold red]")
        insurance_table.add_row("💰 Copay Amount", f"${insurance.get('copay_amount', 0):.2f}")
        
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
                else:
                    apt_table.add_row("📅 Date & Time", str(apt["appointment_date"]))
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
    
    # Agent Response Summary
    if result.get("response"):
        response_text = result.get("response", "")
        # Truncate if too long
        if len(response_text) > 300:
            response_text = response_text[:300] + "..."
        
        console.print(Panel(
            f"[white]{response_text}[/white]",
            title="[bold cyan]Agent Summary[/bold cyan]",
            border_style="cyan",
            box=box.ROUNDED
        ))
        console.print()

def print_json_output(json_data):
    """Print clean JSON output."""
    console.print(Panel(
        "[bold bright_cyan]📄 JSON Output (For API Integration)[/bold bright_cyan]",
        border_style="bright_cyan",
        box=box.ROUNDED
    ))
    console.print()
    console.print(json.dumps(json_data, indent=2, ensure_ascii=False))
    console.print()

def format_json_output(result, user_input, dry_run):
    """Format the result as JSON."""
    json_output = {
        "success": result.get("success", False),
        "refused": result.get("refused", False),
        "dry_run": dry_run,
        "user_input": user_input,
        "response": result.get("response", ""),
        "session_id": result.get("session_id", ""),
        "function_calls": [],
        "timestamp": datetime.now().isoformat(),
        "results": {}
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
                    "function_name": action.tool if hasattr(action, 'tool') else str(step[0]),
                    "input": action.tool_input if hasattr(action, 'tool_input') else {},
                    "output": output_data
                }
                json_output["function_calls"].append(function_call_info)
    
    # Handle simple agent format
    if not json_output["function_calls"] and result.get("intermediate_steps"):
        for step in result["intermediate_steps"]:
            if isinstance(step, tuple) and len(step) == 2:
                func_name, output = step
                function_call_info = {
                    "function_name": func_name,
                    "input": {},
                    "output": json.loads(output) if isinstance(output, str) and (output.startswith('[') or output.startswith('{')) else output
                }
                json_output["function_calls"].append(function_call_info)
    
    # Extract final results for JSON
    final_results = extract_final_results(result, json_output["function_calls"])
    json_output["results"] = {
        "patient": final_results["patient"],
        "insurance": final_results["insurance"],
        "appointment": final_results["appointment"],
        "slots_available": final_results["slots_found"]
    }
    
    # Add error if present
    if result.get("error"):
        json_output["error"] = result["error"]
    
    # Add refusal reason if present
    if result.get("reason"):
        json_output["refusal_reason"] = result["reason"]
    
    return json_output

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Clinical Workflow Automation Agent - Clean Output",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--query", "-q",
        type=str,
        help="User query/request to process"
    )
    parser.add_argument(
        "--dry-run", "-d",
        action="store_true",
        help="Run in dry-run mode"
    )
    parser.add_argument(
        "--json-only", "-j",
        action="store_true",
        help="Output only JSON (no formatted display)"
    )
    
    args = parser.parse_args()
    
    # Get query from args or stdin
    if args.query:
        user_input = args.query
    elif len(sys.argv) > 1 and not sys.argv[1].startswith("--"):
        user_input = sys.argv[1]
    else:
        console.print("[bold red]Error: No query provided[/bold red]")
        console.print("\n[yellow]Usage:[/yellow]")
        console.print("  python query.py --query \"your request here\"")
        console.print("  py query.py --query \"your request here\"")
        sys.exit(1)
    
    # Print header
    if not args.json_only:
        print_clean_header()
        print_user_request(user_input)
        
        if args.dry_run:
            console.print(Panel(
                "[bold yellow]⚠️  DRY-RUN MODE: No actual changes will be made[/bold yellow]",
                border_style="yellow",
                box=box.ROUNDED
            ))
            console.print()
    
    try:
        # Initialize and process
        agent = ClinicalAgent(dry_run=args.dry_run)
        result = agent.process_request(user_input)
        
        # Format JSON
        json_output = format_json_output(result, user_input, args.dry_run)
        
        if args.json_only:
            # Output only JSON
            print(json.dumps(json_output, indent=2, ensure_ascii=False))
        else:
            # Extract and print clean results
            final_results = extract_final_results(result, json_output.get("function_calls", []))
            
            # Print clean text results
            print_clean_results(final_results, result)
            
            # Print JSON output
            print_json_output(json_output)
            
            # Footer
            console.print(Panel.fit(
                f"[dim]Session: {result.get('session_id', 'N/A')} | "
                f"Audit Log: clinical_agent_audit.log[/dim]",
                border_style="dim",
                box=box.SIMPLE
            ))
            console.print()
    
    except Exception as e:
        error_output = {
            "success": False,
            "error": str(e),
            "user_input": user_input,
            "timestamp": datetime.now().isoformat()
        }
        
        if args.json_only:
            print(json.dumps(error_output, indent=2))
        else:
            console.print(Panel(
                f"[bold bright_red]❌ Error: {str(e)}[/bold bright_red]",
                title="[bold bright_red]ERROR[/bold bright_red]",
                border_style="bright_red"
            ))

if __name__ == "__main__":
    main()
