"""Interactive mode that accepts user input and outputs JSON."""
import json
import sys
try:
    from agent import ClinicalAgent
except ImportError:
    from agent_simple import ClinicalAgent
from logger import audit_logger

def main():
    """Interactive mode with JSON output."""
    print("="*70)
    print("Clinical Workflow Automation Agent - JSON Output Mode")
    print("="*70)
    print("\nEnter your request (or 'exit' to quit):\n")
    
    dry_run = "--dry-run" in sys.argv or "-d" in sys.argv
    if dry_run:
        print("[DRY-RUN MODE: No actual changes will be made]\n")
    
    agent = ClinicalAgent(dry_run=dry_run)
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\nGoodbye!")
                break
            
            print("\nProcessing...\n")
            
            # Process request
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
            print("\n" + "="*70)
            print("RESULT (JSON):")
            print("="*70)
            print(json.dumps(json_output, indent=2, ensure_ascii=False))
            print("="*70 + "\n")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            error_output = {
                "success": False,
                "error": str(e),
                "user_input": user_input if 'user_input' in locals() else ""
            }
            print("\n" + json.dumps(error_output, indent=2))
            print()


if __name__ == "__main__":
    main()

