"""
Clinical Workflow Automation Agent - Web UI
Beautiful, thoughtful interface for impressive demonstrations
"""
import streamlit as st
import json
import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
import sys
import os

# Import agent
try:
    from agent import ClinicalAgent
except ImportError:
    from agent_simple import ClinicalAgent

# Page configuration
st.set_page_config(
    page_title="Clinical Workflow Automation Agent",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    .result-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .function-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        background: #e3f2fd;
        color: #1976d2;
        font-size: 0.85rem;
        margin: 0.25rem;
    }
    .success-badge {
        background: #e8f5e9;
        color: #2e7d32;
    }
    .info-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        text-align: center;
    }
    .json-viewer {
        background: #1e1e1e;
        color: #d4d4d4;
        padding: 1rem;
        border-radius: 8px;
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
        overflow-x: auto;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'session_id' not in st.session_state:
    st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
if 'query_history' not in st.session_state:
    st.session_state.query_history = []
if 'last_result' not in st.session_state:
    st.session_state.last_result = None

def extract_final_results(result, function_calls):
    """Extract final, essential results from function calls."""
    final_results = {
        "patient": None,
        "insurance": None,
        "appointment": None,
        "slots_found": 0,
        "functions_executed": []
    }
    
    for call in function_calls:
        func_name = call.get("function_name", "")
        output = call.get("output", {})
        final_results["functions_executed"].append(func_name)
        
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
                
                output_data = observation
                if isinstance(observation, str):
                    try:
                        output_data = json.loads(observation)
                    except:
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
    
    # Extract final results
    final_results = extract_final_results(result, json_output["function_calls"])
    json_output["results"] = {
        "patient": final_results["patient"],
        "insurance": final_results["insurance"],
        "appointment": final_results["appointment"],
        "slots_available": final_results["slots_found"]
    }
    
    if result.get("error"):
        json_output["error"] = result["error"]
    if result.get("reason"):
        json_output["refusal_reason"] = result["reason"]
    
    return json_output, final_results

# Main UI
def main():
    # Header
    st.markdown('<h1 class="main-header">Clinical Workflow Automation Agent</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Powered Healthcare Operations Orchestrator | Function-Calling LLM Agent</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("###Quick Actions")
        
        example_queries = [
            "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility",
            "Search for patient Priya Sharma and check insurance",
            "Find available psychiatry appointments",
            "Book an appointment for patient Amit Patel in General Medicine"
        ]
        
        st.markdown("####Example Queries")
        for i, example in enumerate(example_queries, 1):
            if st.button(f"Example {i}", key=f"example_{i}"):
                st.session_state.example_query = example
        
        st.markdown("---")
        st.markdown("### Session Info")
        st.info(f"**Session ID:** {st.session_state.session_id}")
        st.info(f"**Queries:** {len(st.session_state.query_history)}")
        
        st.markdown("---")
        st.markdown("###Settings")
        dry_run = st.checkbox("Dry-Run Mode", help="No actual changes will be made")
        
        st.markdown("---")
        st.markdown("###Features")
        st.markdown("""
        - ✅ Natural Language Processing
        - ✅ Automatic Function Selection
        - ✅ Insurance Eligibility Check
        - ✅ Appointment Scheduling
        - ✅ Safety & Compliance
        - ✅ Complete Audit Trail
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("###Enter Your Request")
        
        # Get query from example or input
        default_query = ""
        if 'example_query' in st.session_state:
            default_query = st.session_state.example_query
            del st.session_state.example_query
        
        user_query = st.text_area(
            "Describe what you need (e.g., 'Schedule a psychiatry appointment for patient Vigneh next week and check insurance')",
            value=default_query,
            height=100,
            placeholder="Type your request in natural language..."
        )
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
        with col_btn1:
            process_btn = st.button("Process Request", type="primary", use_container_width=True)
        with col_btn2:
            clear_btn = st.button("Clear", use_container_width=True)
    
    with col2:
        st.markdown("###Quick Stats")
        if st.session_state.last_result:
            final_results = st.session_state.last_result.get("final_results", {})
            st.metric("Functions Executed", len(final_results.get("functions_executed", [])))
            st.metric("Slots Found", final_results.get("slots_found", 0))
            st.metric("Status", "Success" if st.session_state.last_result.get("success") else "❌ Failed")
        else:
            st.info("Process a request to see stats")
    
    # Process request
    if process_btn and user_query:
        with st.spinner("Processing your request with AI agent..."):
            try:
                agent = ClinicalAgent(dry_run=dry_run)
                result = agent.process_request(user_query)
                
                # Format results
                json_output, final_results = format_json_output(result, user_query, dry_run)
                
                # Store in session
                st.session_state.last_result = {
                    "result": result,
                    "json_output": json_output,
                    "final_results": final_results,
                    "user_query": user_query,
                    "success": result.get("success", False)
                }
                st.session_state.query_history.append({
                    "query": user_query,
                    "timestamp": datetime.now().isoformat(),
                    "success": result.get("success", False)
                })
                
                st.success("Request processed successfully!")
                time.sleep(0.5)
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    if clear_btn:
        st.session_state.last_result = None
        st.rerun()
    
    # Display results
    if st.session_state.last_result:
        result_data = st.session_state.last_result
        result = result_data["result"]
        json_output = result_data["json_output"]
        final_results = result_data["final_results"]
        user_query = result_data["user_query"]
        
        st.markdown("---")
        st.markdown("### 📋 Results")
        
        # Function execution flow
        if final_results.get("functions_executed"):
            st.markdown("####Function Execution Flow")
            function_cols = st.columns(len(final_results["functions_executed"]))
            for i, func in enumerate(final_results["functions_executed"]):
                with function_cols[i]:
                    st.markdown(f'<div class="function-badge success-badge">{func}</div>', unsafe_allow_html=True)
            st.markdown("")
        
        # Results in tabs
        tab1, tab2, tab3, tab4 = st.tabs(["Summary", "Patient", "Insurance", "Appointment"])
        
        with tab1:
            st.markdown("####Agent Response")
            st.info(result.get("response", "No response"))
            
            # Metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Status", "Success" if result.get("success") else "Failed")
            with col2:
                st.metric("Functions", len(final_results.get("functions_executed", [])))
            with col3:
                st.metric("Slots Available", final_results.get("slots_found", 0))
            with col4:
                st.metric("Session", st.session_state.session_id[:8])
        
        with tab2:
            if final_results.get("patient"):
                patient = final_results["patient"]
                st.markdown("####Patient Information")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Name:** {patient.get('name', 'N/A')}")
                    st.markdown(f"**ID:** {patient.get('id', 'N/A')}")
                with col2:
                    if patient.get('date_of_birth'):
                        st.markdown(f"**Date of Birth:** {patient.get('date_of_birth')}")
                    if patient.get('gender'):
                        st.markdown(f"**Gender:** {patient.get('gender')}")
                
                if patient.get('identifiers'):
                    st.markdown("**Identifiers:**")
                    for ident in patient['identifiers']:
                        st.code(f"{ident.get('system', '')}: {ident.get('value', '')}")
            else:
                st.info("No patient information available")
        
        with tab3:
            if final_results.get("insurance"):
                insurance = final_results["insurance"]
                st.markdown("####Insurance Eligibility")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Provider:** {insurance.get('insurance_provider', 'N/A')}")
                    st.markdown(f"**Policy Number:** {insurance.get('policy_number', 'N/A')}")
                with col2:
                    eligibility_status = "Eligible" if insurance.get('is_eligible') else "Not Eligible"
                    st.markdown(f"**Status:** {eligibility_status}")
                    st.markdown(f"**Copay:** ${insurance.get('copay_amount', 0):.2f}")
                
                if insurance.get('coverage_type'):
                    st.markdown(f"**Coverage Type:** {insurance.get('coverage_type')}")
            else:
                st.info("No insurance information available")
        
        with tab4:
            if final_results.get("appointment"):
                apt = final_results["appointment"]
                st.markdown("####Appointment Confirmation")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Appointment ID:** {apt.get('appointment_id', 'N/A')}")
                    st.markdown(f"**Patient:** {apt.get('patient_name', 'N/A')}")
                    st.markdown(f"**Provider:** {apt.get('provider_name', 'N/A')}")
                with col2:
                    st.markdown(f"**Department:** {apt.get('department', 'N/A')}")
                    st.markdown(f"**Location:** {apt.get('location', 'N/A')}")
                    status_color = "🟢" if apt.get('status') == 'scheduled' else "🟡"
                    st.markdown(f"**Status:** {status_color} {apt.get('status', 'N/A').title()}")
                
                if apt.get('appointment_date'):
                    try:
                        if isinstance(apt['appointment_date'], str):
                            dt = datetime.fromisoformat(apt['appointment_date'].replace('Z', '+00:00'))
                            st.markdown(f"**Date & Time:** {dt.strftime('%B %d, %Y at %I:%M %p')}")
                    except Exception as e:
                        st.markdown(f"**Date & Time:** {apt.get('appointment_date', 'N/A')}")
            else:
                st.info("No appointment information available")
        
        # JSON Output
        st.markdown("---")
        st.markdown("###JSON Output (For API Integration)")
        with st.expander("View Complete JSON", expanded=False):
            st.code(json.dumps(json_output, indent=2, ensure_ascii=False), language="json")
        
        # Download JSON
        json_str = json.dumps(json_output, indent=2, ensure_ascii=False)
        st.download_button(
            label="Download JSON",
            data=json_str,
            file_name=f"clinical_agent_result_{st.session_state.session_id}.json",
            mime="application/json"
        )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>Powered by LangChain & Hugging Face | Function-Calling LLM Agent</p>
        <p>All actions are logged to: <code>clinical_agent_audit.log</code></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

