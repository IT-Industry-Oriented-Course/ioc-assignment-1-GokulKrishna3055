"""Quick launcher for the Streamlit UI."""
import subprocess
import sys
import os

def main():
    """Launch the Streamlit UI."""
    print("Starting Clinical Workflow Automation Agent UI...")
    print("Opening in your default browser...")
    print("Press Ctrl+C to stop the server\n")
    
    try:
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n\nUI server stopped. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure Streamlit is installed:")
        print("   pip install streamlit")

if __name__ == "__main__":
    main()

