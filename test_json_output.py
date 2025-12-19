"""Test script to verify JSON output functionality."""
import json
import sys
from run_with_input import run_with_input

def test_json_output():
    """Test JSON output with example request."""
    print("Testing JSON Output Functionality...")
    print("="*70)
    
    # Test with the exact example from user
    test_request = "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
    
    print(f"\nTest Request: {test_request}\n")
    print("Processing...\n")
    
    try:
        result = run_with_input(test_request, dry_run=False)
        
        # Verify it's valid JSON
        json_str = json.dumps(result, indent=2, ensure_ascii=False)
        
        print("="*70)
        print("JSON OUTPUT (Valid JSON):")
        print("="*70)
        print(json_str)
        print("="*70)
        
        # Verify structure
        assert "success" in result, "Missing 'success' field"
        assert "user_input" in result, "Missing 'user_input' field"
        assert "response" in result, "Missing 'response' field"
        assert "function_calls" in result, "Missing 'function_calls' field"
        
        print("\n✓ JSON structure is valid")
        print(f"✓ Success: {result.get('success')}")
        print(f"✓ Function calls executed: {len(result.get('function_calls', []))}")
        print(f"✓ Session ID: {result.get('session_id')}")
        
        print("\n✅ Test passed! JSON output is working correctly.")
        
        return True
    
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        import traceback
        print(traceback.format_exc())
        return False


if __name__ == "__main__":
    success = test_json_output()
    sys.exit(0 if success else 1)

