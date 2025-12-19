"""Simplified LLM Agent implementation that works with common LangChain versions."""
from langchain_huggingface import HuggingFaceEndpoint
from typing import List, Dict, Any, Optional
import json
from config import HUGGINGFACE_API_KEY, HUGGINGFACE_MODEL, DRY_RUN_MODE
from functions import CLINICAL_TOOLS
from logger import audit_logger
from datetime import datetime


class ClinicalAgent:
    """Function-calling LLM agent for clinical workflow automation."""
    
    # Medical advice keywords that should trigger refusal
    MEDICAL_ADVICE_KEYWORDS = [
        "diagnose", "diagnosis", "treatment", "prescribe", "medication",
        "disease", "condition", "symptom", "what is wrong", "what should i do",
        "cure", "heal", "therapy", "medical advice", "doctor's opinion"
    ]
    
    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.llm = self._initialize_llm()
        self.tools = CLINICAL_TOOLS
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    def _initialize_llm(self):
        """Initialize Hugging Face LLM."""
        import os
        # Set environment variable for Hugging Face Hub
        os.environ["HUGGINGFACEHUB_API_TOKEN"] = HUGGINGFACE_API_KEY
        
        try:
            # Try using HuggingFaceEndpoint for inference API
            llm = HuggingFaceEndpoint(
                repo_id=HUGGINGFACE_MODEL,
                temperature=0.1,
                max_length=2048,
                timeout=60
            )
            return llm
        except Exception as e:
            # Fallback to alternative models
            print(f"Warning: Could not load {HUGGINGFACE_MODEL}, trying alternatives...")
            for model_id in ["mistralai/Mistral-7B-Instruct-v0.2", "google/flan-t5-large"]:
                try:
                    llm = HuggingFaceEndpoint(
                        repo_id=model_id,
                        temperature=0.1,
                        max_length=2048,
                        timeout=60
                    )
                    return llm
                except:
                    continue
            raise Exception(f"Failed to initialize LLM. Please check your API key.")
    
    def _check_safety(self, user_input: str):
        """Check if the request is safe to process."""
        input_lower = user_input.lower()
        
        # Check for medical advice requests
        for keyword in self.MEDICAL_ADVICE_KEYWORDS:
            if keyword in input_lower:
                reason = f"Request appears to ask for medical advice or diagnosis. I am a workflow automation agent and cannot provide medical advice."
                return False, reason
        
        return True, None
    
    def _extract_patient_name(self, user_input: str) -> str:
        """Extract patient name from user input."""
        input_lower = user_input.lower()
        
        # Known patients
        if "ravi kumar" in input_lower or "ravi" in input_lower:
            return "Ravi Kumar"
        elif "priya sharma" in input_lower or "priya" in input_lower:
            return "Priya Sharma"
        elif "amit patel" in input_lower or "amit" in input_lower:
            return "Amit Patel"
        elif "vigneh" in input_lower or "vigne" in input_lower:
            return "Vigneh"
        elif "thamaraiselvan" in input_lower:
            return "Thamaraiselvan K"
        
        # Try to extract name after "patient" or "for" keyword
        import re
        patterns = [
            r"patient\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]*)?)",
            r"for\s+patient\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]*)?)",
            r"for\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]*)?)\s+to",
            r"patient\s+([a-zA-Z]+(?:\s+[a-zA-Z]+)?)",
            r"([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]*)?)\s+to\s+a\s+",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                name = match.group(1).strip()
                # Capitalize properly
                name = " ".join([word.capitalize() for word in name.split()])
                return name
        
        return None
    
    def _extract_department(self, user_input: str) -> str:
        """Extract department from user input."""
        input_lower = user_input.lower()
        
        if "dentist" in input_lower or "dental" in input_lower:
            return "Dentistry"
        elif "psychiatry" in input_lower or "psychiatric" in input_lower:
            return "Psychiatry"
        elif "cardiology" in input_lower or "cardiac" in input_lower:
            return "Cardiology"
        elif "general" in input_lower and "medicine" in input_lower:
            return "General Medicine"
        elif "orthopedic" in input_lower or "ortho" in input_lower:
            return "Orthopedics"
        elif "neurology" in input_lower:
            return "Neurology"
        else:
            return "General Medicine"  # Default
    
    def _extract_tool_calls(self, user_input: str) -> List[Dict]:
        """Extract which tools to call based on user input."""
        tool_calls = []
        input_lower = user_input.lower()
        
        # Extract patient name
        patient_name = self._extract_patient_name(user_input)
        patient_searched = False
        patient_id = None
        
        # Step 1: Search for patient if name is mentioned
        if patient_name or ("patient" in input_lower and ("search" in input_lower or "find" in input_lower or "for" in input_lower)):
            tool_calls.append({
                "tool": "search_patient",
                "args": {"name": patient_name or "patient"}
            })
            patient_searched = True
        
        # Step 2: Check insurance eligibility
        # Always check insurance when booking/scheduling/appointing (best practice)
        # OR if explicitly requested
        should_check_insurance = (
            "insurance" in input_lower or 
            "eligibility" in input_lower or
            ("book" in input_lower and "appointment" in input_lower) or
            ("schedule" in input_lower and "appointment" in input_lower) or
            ("appointment" in input_lower and ("confirm" in input_lower or "make sure" in input_lower)) or
            "appoint" in input_lower
        )
        
        if should_check_insurance:
            # Use patient-001 as default, but will be updated after patient search
            tool_calls.append({
                "tool": "check_insurance_eligibility",
                "args": {"patient_id": "patient-001"}  # Will be updated after search
            })
        
        # Step 3: Find available slots
        if "appointment" in input_lower or "slot" in input_lower or "schedule" in input_lower or "appoint" in input_lower:
            dept = self._extract_department(user_input)
            tool_calls.append({
                "tool": "find_available_slots",
                "args": {"department": dept}
            })
        
        # Step 4: Book appointment
        if ("book" in input_lower or 
            ("schedule" in input_lower and "appointment" in input_lower) or
            ("appointment" in input_lower and ("confirm" in input_lower or "make sure" in input_lower)) or
            "appoint" in input_lower):
            tool_calls.append({
                "tool": "book_appointment",
                "args": {
                    "patient_id": "patient-001",  # Will be updated after search
                    "slot_id": "slot-001",  # Will be updated after finding slots
                    "appointment_type": "consultation" if "consultation" in input_lower else "follow-up"
                }
            })
        
        return tool_calls
    
    def process_request(self, user_input: str) -> Dict[str, Any]:
        """Process a user request and return structured response."""
        # Log user input
        audit_logger.log_user_input(user_input, self.session_id)
        
        # Safety check
        is_safe, refusal_reason = self._check_safety(user_input)
        if not is_safe:
            audit_logger.log_safety_refusal(refusal_reason, self.session_id)
            return {
                "success": False,
                "response": f"I cannot fulfill this request. {refusal_reason} Please use me for operational tasks like scheduling appointments, checking patient information, or verifying insurance eligibility.",
                "refused": True,
                "reason": refusal_reason
            }
        
        try:
            # Extract and execute tool calls
            tool_calls = self._extract_tool_calls(user_input)
            intermediate_steps = []
            results = []
            
            # Track results for chaining
            patient_id = None
            slot_id = None
            
            # Execute tools in sequence, using results from previous steps
            for tool_call in tool_calls:
                tool_name = tool_call["tool"]
                tool_args = tool_call["args"].copy()  # Make a copy to modify
                
                # Update patient_id if we have it from previous search
                if tool_name in ["check_insurance_eligibility", "book_appointment"]:
                    if patient_id:
                        tool_args["patient_id"] = patient_id
                
                # Update slot_id if we have it from previous search
                if tool_name == "book_appointment" and slot_id:
                    tool_args["slot_id"] = slot_id
                
                # Find the tool
                tool = None
                for t in self.tools:
                    if t.name == tool_name:
                        tool = t
                        break
                
                if tool:
                    try:
                        audit_logger.log_function_call(tool_name, tool_args, self.session_id, self.dry_run)
                        result = tool.invoke(tool_args)
                        audit_logger.log_function_result(tool_name, result, self.session_id, True)
                        
                        intermediate_steps.append((tool_name, result))
                        results.append(f"{tool_name}: {result}")
                        
                        # Extract patient_id from search_patient result
                        if tool_name == "search_patient":
                            try:
                                import json
                                if isinstance(result, str):
                                    patients = json.loads(result)
                                    if isinstance(patients, list) and len(patients) > 0:
                                        patient_id = patients[0].get("id")
                                    elif isinstance(patients, dict) and "id" in patients:
                                        patient_id = patients["id"]
                            except:
                                pass
                        
                        # Extract slot_id from find_available_slots result
                        if tool_name == "find_available_slots":
                            try:
                                import json
                                if isinstance(result, str):
                                    slots = json.loads(result)
                                    if isinstance(slots, list) and len(slots) > 0:
                                        slot_id = slots[0].get("slot_id")
                            except:
                                pass
                        
                    except Exception as e:
                        audit_logger.log_error(e, tool_name, self.session_id)
                        intermediate_steps.append((tool_name, f"Error: {str(e)}"))
            
            # Generate response using LLM
            if self.dry_run:
                user_input = f"[DRY-RUN MODE] {user_input}"
            
            tool_results_text = "\n".join(results)
            prompt = f"""You are a clinical workflow automation agent. Process the following request and provide a clear, structured response based on the tool results.

User Request: {user_input}

Tool Results:
{tool_results_text}

Provide a clear, professional response summarizing the actions taken and results."""
            
            try:
                llm_response = self.llm.invoke(prompt)
                response_text = llm_response.content if hasattr(llm_response, 'content') else str(llm_response)
            except Exception as e:
                # Fallback response
                response_text = f"I've processed your request. Here are the results:\n{tool_results_text}"
            
            # Log agent response
            audit_logger.log_agent_response(response_text, self.session_id)
            
            return {
                "success": True,
                "response": response_text,
                "intermediate_steps": intermediate_steps,
                "dry_run": self.dry_run,
                "session_id": self.session_id
            }
        
        except Exception as e:
            audit_logger.log_error(e, "process_request", self.session_id)
            return {
                "success": False,
                "response": f"An error occurred while processing your request: {str(e)}. Please try rephrasing your request or contact support.",
                "error": str(e),
                "session_id": self.session_id
            }
    
    def get_available_functions(self) -> List[Dict[str, Any]]:
        """Get list of available functions with their schemas."""
        functions_info = []
        for tool in self.tools:
            functions_info.append({
                "name": tool.name,
                "description": tool.description,
                "args": tool.args_schema.schema() if hasattr(tool, 'args_schema') else {}
            })
        return functions_info

