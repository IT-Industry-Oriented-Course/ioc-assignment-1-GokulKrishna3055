"""Example showing how to use the agent with user input and get JSON output."""
import json
from run_with_input import run_with_input

# Example 1: Complete workflow request
user_request = "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"

print("="*70)
print("Example: User Input with JSON Output")
print("="*70)
print(f"\nUser Request: {user_request}\n")
print("Processing...\n")

# Process the request
result = run_with_input(user_request, dry_run=False)

# Display JSON output
print("="*70)
print("JSON OUTPUT:")
print("="*70)
print(json.dumps(result, indent=2, ensure_ascii=False))
print("="*70)

# Example 2: Simple patient search
print("\n\n" + "="*70)
print("Example 2: Patient Search")
print("="*70)
user_request2 = "Search for patient Ravi Kumar"
print(f"\nUser Request: {user_request2}\n")
result2 = run_with_input(user_request2)
print("\nJSON OUTPUT:")
print(json.dumps(result2, indent=2, ensure_ascii=False))

