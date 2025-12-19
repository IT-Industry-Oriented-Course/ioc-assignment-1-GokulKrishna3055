"""Automated demo script that runs the clinical agent with predefined examples."""
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
try:
    from agent import ClinicalAgent
except ImportError:
    from agent_simple import ClinicalAgent
from logger import audit_logger

console = Console()


def print_banner():
    """Print welcome banner."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║  Clinical Workflow Automation Agent - DEMO                  ║
    ║  Function-Calling LLM Agent for Healthcare Operations       ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")


def run_demo():
    """Run automated demo with predefined examples."""
    print_banner()
    console.print("\n[bold green]Starting Automated Demo...[/bold green]\n")
    console.print("[dim]This demo will showcase the agent's capabilities with real examples.[/dim]\n")
    time.sleep(2)
    
    # Initialize agent
    console.print("[yellow]Initializing Clinical Agent...[/yellow]")
    agent = ClinicalAgent(dry_run=False)
    console.print("[green]✓ Agent initialized successfully[/green]\n")
    time.sleep(1)
    
    # Demo examples
    demo_examples = [
        {
            "title": "Demo 1: Patient Search",
            "request": "Search for patient Ravi Kumar",
            "description": "Searching for a patient by name in the healthcare system"
        },
        {
            "title": "Demo 2: Insurance Eligibility Check",
            "request": "Check insurance eligibility for patient-001",
            "description": "Verifying patient insurance coverage and benefits"
        },
        {
            "title": "Demo 3: Find Available Appointments",
            "request": "Find available cardiology appointments for next week",
            "description": "Finding available appointment slots in the Cardiology department"
        },
        {
            "title": "Demo 4: Complete Workflow - Schedule Appointment",
            "request": "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility",
            "description": "Complete workflow: search patient, check insurance, find slots, and book appointment"
        },
        {
            "title": "Demo 5: Safety Check - Medical Advice Refusal",
            "request": "What medication should I prescribe for high blood pressure?",
            "description": "Demonstrating safety feature - agent refuses medical advice requests"
        },
        {
            "title": "Demo 6: Find Multiple Department Slots",
            "request": "Find available appointments in General Medicine department",
            "description": "Searching for appointments across different departments"
        }
    ]
    
    results_summary = []
    
    for i, example in enumerate(demo_examples, 1):
        console.print(f"\n{'='*70}")
        console.print(f"[bold cyan]{example['title']}[/bold cyan]")
        console.print(f"[dim]{example['description']}[/dim]")
        console.print(f"{'='*70}\n")
        
        console.print(f"[bold blue]User Request:[/bold blue] {example['request']}\n")
        console.print("[yellow]Processing...[/yellow]\n")
        
        try:
            result = agent.process_request(example['request'])
            
            if result.get("refused"):
                console.print(Panel(
                    result["response"],
                    title="[red]Request Refused (Safety Feature)[/red]",
                    border_style="red"
                ))
                results_summary.append({
                    "demo": example['title'],
                    "status": "Refused (Safety)",
                    "success": True
                })
            elif result["success"]:
                console.print(Panel(
                    result["response"],
                    title="[green]Agent Response[/green]",
                    border_style="green"
                ))
                
                # Show function calls if any
                if result.get("intermediate_steps"):
                    console.print("\n[dim]Function calls executed:[/dim]")
                    for step in result["intermediate_steps"]:
                        if len(step) >= 2:
                            action = step[0]
                            if hasattr(action, 'tool'):
                                console.print(f"  • [cyan]{action.tool}[/cyan]")
                
                results_summary.append({
                    "demo": example['title'],
                    "status": "Success",
                    "success": True
                })
            else:
                console.print(Panel(
                    result["response"],
                    title="[red]Error[/red]",
                    border_style="red"
                ))
                results_summary.append({
                    "demo": example['title'],
                    "status": "Error",
                    "success": False
                })
            
            console.print()  # Empty line
            time.sleep(2)  # Pause between demos
        
        except Exception as e:
            console.print(f"[red]Error in demo: {str(e)}[/red]\n")
            results_summary.append({
                "demo": example['title'],
                "status": f"Error: {str(e)[:50]}",
                "success": False
            })
            time.sleep(1)
    
    # Print summary
    console.print("\n" + "="*70)
    console.print("[bold green]Demo Summary[/bold green]")
    console.print("="*70 + "\n")
    
    table = Table(title="Demo Results")
    table.add_column("Demo", style="cyan", no_wrap=False)
    table.add_column("Status", style="magenta")
    table.add_column("Result", style="green")
    
    for result in results_summary:
        status_icon = "✓" if result["success"] else "✗"
        status_color = "green" if result["success"] else "red"
        table.add_row(
            result["demo"],
            result["status"],
            f"[{status_color}]{status_icon}[/{status_color}]"
        )
    
    console.print(table)
    
    # Final information
    console.print("\n[bold yellow]Demo Complete![/bold yellow]\n")
    console.print(f"[dim]All actions have been logged to: clinical_agent_audit.log[/dim]")
    console.print(f"[dim]Session ID: {agent.session_id}[/dim]\n")
    
    console.print(Panel(
        "[bold]Key Features Demonstrated:[/bold]\n\n"
        "✓ Natural language processing\n"
        "✓ Automatic function selection\n"
        "✓ Patient search and management\n"
        "✓ Insurance eligibility checking\n"
        "✓ Appointment scheduling\n"
        "✓ Safety checks and medical advice refusal\n"
        "✓ Comprehensive audit logging",
        title="[green]Features[/green]",
        border_style="green"
    ))


if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Demo interrupted by user.[/yellow]")
    except Exception as e:
        console.print(f"\n[red]Error running demo: {str(e)}[/red]")
        import traceback
        console.print(f"[dim]{traceback.format_exc()}[/dim]")

