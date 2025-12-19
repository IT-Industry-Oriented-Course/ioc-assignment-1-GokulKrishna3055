"""Main CLI interface for the Clinical Workflow Automation Agent."""
import argparse
import sys
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
import json
try:
    from agent import ClinicalAgent
except ImportError:
    from agent_simple import ClinicalAgent
from config import DRY_RUN_MODE
from logger import audit_logger


console = Console()


def print_banner():
    """Print welcome banner."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║  Clinical Workflow Automation Agent                         ║
    ║  Function-Calling LLM Agent for Healthcare Operations       ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")


def print_help():
    """Print help information."""
    help_text = """
## Available Functions

1. **search_patient(name, date_of_birth?)**
   - Search for patients by name
   - Example: "Find patient Ravi Kumar"

2. **check_insurance_eligibility(patient_id)**
   - Check patient insurance coverage
   - Example: "Check insurance for patient-001"

3. **find_available_slots(department, start_date?, end_date?)**
   - Find available appointment slots
   - Example: "Find cardiology appointments next week"

4. **book_appointment(patient_id, slot_id, appointment_type, notes?)**
   - Schedule an appointment
   - Example: "Book a follow-up appointment for patient-001"

## Example Queries

- "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
- "Find available cardiology appointments"
- "Search for patient Priya Sharma"
- "Check insurance eligibility for patient Ravi Kumar"

## Safety Features

- No medical diagnosis or advice
- All actions are logged
- Dry-run mode available
- Input validation
    """
    console.print(Markdown(help_text))


def interactive_mode(dry_run: bool = False):
    """Run in interactive mode."""
    print_banner()
    console.print("\n[bold green]Interactive Mode[/bold green]")
    if dry_run:
        console.print("[yellow]⚠️  DRY-RUN MODE: No actual changes will be made[/yellow]\n")
    
    agent = ClinicalAgent(dry_run=dry_run)
    
    console.print("Type your requests below. Type 'exit' or 'quit' to stop, 'help' for help.\n")
    
    while True:
        try:
            user_input = console.input("[bold blue]You:[/bold blue] ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'q']:
                console.print("\n[bold yellow]Goodbye![/bold yellow]")
                break
            
            if user_input.lower() == 'help':
                print_help()
                continue
            
            # Process request
            console.print("\n[bold yellow]Processing...[/bold yellow]\n")
            result = agent.process_request(user_input)
            
            if result.get("refused"):
                console.print(Panel(
                    result["response"],
                    title="[red]Request Refused[/red]",
                    border_style="red"
                ))
            elif result["success"]:
                console.print(Panel(
                    result["response"],
                    title="[green]Agent Response[/green]",
                    border_style="green"
                ))
                
                if result.get("intermediate_steps"):
                    console.print("\n[dim]Function calls executed:[/dim]")
                    for step in result["intermediate_steps"]:
                        if len(step) >= 2:
                            action = step[0]
                            if hasattr(action, 'tool'):
                                console.print(f"  • {action.tool}")
            else:
                console.print(Panel(
                    result["response"],
                    title="[red]Error[/red]",
                    border_style="red"
                ))
            
            console.print()  # Empty line for spacing
        
        except KeyboardInterrupt:
            console.print("\n\n[bold yellow]Interrupted. Goodbye![/bold yellow]")
            break
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]\n")


def json_output_mode(user_input: str, dry_run: bool = False):
    """Process a single request and output in JSON format."""
    import json
    
    agent = ClinicalAgent(dry_run=dry_run)
    
    result = agent.process_request(user_input)
    
    # Format as JSON
    json_output = {
        "success": result.get("success", False),
        "refused": result.get("refused", False),
        "dry_run": dry_run,
        "user_input": user_input,
        "response": result.get("response", ""),
        "session_id": result.get("session_id", agent.session_id),
        "function_calls": []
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
    
    # Output JSON
    print(json.dumps(json_output, indent=2, ensure_ascii=False))


def single_request_mode(user_input: str, dry_run: bool = False):
    """Process a single request."""
    print_banner()
    if dry_run:
        console.print("[yellow]⚠️  DRY-RUN MODE: No actual changes will be made[/yellow]\n")
    
    agent = ClinicalAgent(dry_run=dry_run)
    
    console.print(f"[bold blue]Request:[/bold blue] {user_input}\n")
    console.print("[bold yellow]Processing...[/bold yellow]\n")
    
    result = agent.process_request(user_input)
    
    if result.get("refused"):
        console.print(Panel(
            result["response"],
            title="[red]Request Refused[/red]",
            border_style="red"
        ))
    elif result["success"]:
        console.print(Panel(
            result["response"],
            title="[green]Agent Response[/green]",
            border_style="green"
        ))
        
        # Show function calls if any
        if result.get("intermediate_steps"):
            table = Table(title="Function Calls Executed")
            table.add_column("Step", style="cyan")
            table.add_column("Function", style="magenta")
            table.add_column("Result", style="green")
            
            for i, step in enumerate(result["intermediate_steps"], 1):
                if len(step) >= 2:
                    action = step[0]
                    observation = step[1]
                    func_name = action.tool if hasattr(action, 'tool') else "Unknown"
                    table.add_row(str(i), func_name, str(observation)[:100] + "..." if len(str(observation)) > 100 else str(observation))
            
            console.print("\n")
            console.print(table)
    else:
        console.print(Panel(
            result["response"],
            title="[red]Error[/red]",
            border_style="red"
        ))
    
    # Print session info
    if result.get("session_id"):
        console.print(f"\n[dim]Session ID: {result['session_id']}[/dim]")
        console.print(f"[dim]Audit log: clinical_agent_audit.log[/dim]\n")


def list_functions():
    """List available functions."""
    print_banner()
    agent = ClinicalAgent()
    functions = agent.get_available_functions()
    
    table = Table(title="Available Functions")
    table.add_column("Function Name", style="cyan", no_wrap=True)
    table.add_column("Description", style="white")
    table.add_column("Parameters", style="yellow")
    
    for func in functions:
        params = []
        if "properties" in func.get("args", {}):
            for param_name, param_info in func["args"]["properties"].items():
                param_type = param_info.get("type", "string")
                required = param_name in func["args"].get("required", [])
                param_str = f"{param_name}: {param_type}"
                if not required:
                    param_str += " (optional)"
                params.append(param_str)
        
        table.add_row(
            func["name"],
            func["description"][:80] + "..." if len(func["description"]) > 80 else func["description"],
            ", ".join(params) if params else "None"
        )
    
    console.print(table)
    console.print("\n[dim]Use --interactive or provide a request to use these functions[/dim]\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Clinical Workflow Automation Agent - Function-Calling LLM Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Schedule a cardiology follow-up for patient Ravi Kumar"
  python main.py --dry-run "Book an appointment"
  python main.py --interactive
  python main.py --list-functions
        """
    )
    
    parser.add_argument(
        "request",
        nargs="?",
        help="Natural language request to process"
    )
    
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run in dry-run mode (no actual changes)"
    )
    
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    
    parser.add_argument(
        "--list-functions",
        "-l",
        action="store_true",
        help="List available functions and exit"
    )
    
    parser.add_argument(
        "--help-functions",
        action="store_true",
        help="Show detailed help about functions"
    )
    
    parser.add_argument(
        "--json",
        "-j",
        action="store_true",
        help="Output results in JSON format"
    )
    
    args = parser.parse_args()
    
    # Handle different modes
    if args.list_functions:
        list_functions()
        return
    
    if args.help_functions:
        print_help()
        return
    
    if args.interactive:
        interactive_mode(dry_run=args.dry_run)
        return
    
    if not args.request:
        # No request provided - run automated demo
        console.print("\n[bold yellow]No request provided. Running automated demo...[/bold yellow]\n")
        console.print("[dim]Tip: Provide a request or use --interactive mode for manual input[/dim]\n")
        time.sleep(2)
        try:
            from run_demo import run_demo
            run_demo()
        except ImportError:
            parser.print_help()
            console.print("\n[red]Error: Please provide a request or use --interactive mode[/red]\n")
            sys.exit(1)
        return
    
    # If JSON mode, output in JSON format
    if args.json:
        json_output_mode(args.request, dry_run=args.dry_run)
    else:
        single_request_mode(args.request, dry_run=args.dry_run)


if __name__ == "__main__":
    main()

