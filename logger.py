"""Audit logging system for compliance."""
import logging
import json
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path
from config import LOG_FILE, LOG_LEVEL


class AuditLogger:
    """Audit logger for clinical agent actions."""
    
    def __init__(self, log_file: str = None):
        self.log_file = log_file or LOG_FILE
        self.logger = self._setup_logger()
    
    def _setup_logger(self) -> logging.Logger:
        """Set up the audit logger."""
        logger = logging.getLogger("ClinicalAgentAudit")
        logger.setLevel(getattr(logging, LOG_LEVEL))
        
        # File handler for audit trail
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def log_user_input(self, user_input: str, session_id: str = None):
        """Log user input."""
        log_entry = {
            "event_type": "user_input",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "input": user_input
        }
        self.logger.info(f"USER_INPUT: {json.dumps(log_entry)}")
    
    def log_function_call(self, function_name: str, arguments: Dict[str, Any], 
                         session_id: str = None, dry_run: bool = False):
        """Log function call."""
        log_entry = {
            "event_type": "function_call",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "function_name": function_name,
            "arguments": arguments,
            "dry_run": dry_run
        }
        self.logger.info(f"FUNCTION_CALL: {json.dumps(log_entry)}")
    
    def log_function_result(self, function_name: str, result: Any,
                           session_id: str = None, success: bool = True):
        """Log function result."""
        log_entry = {
            "event_type": "function_result",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "function_name": function_name,
            "success": success,
            "result": str(result) if not isinstance(result, (dict, list)) else result
        }
        self.logger.info(f"FUNCTION_RESULT: {json.dumps(log_entry)}")
    
    def log_agent_response(self, response: str, session_id: str = None):
        """Log agent response."""
        log_entry = {
            "event_type": "agent_response",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "response": response
        }
        self.logger.info(f"AGENT_RESPONSE: {json.dumps(log_entry)}")
    
    def log_safety_refusal(self, reason: str, session_id: str = None):
        """Log safety refusal."""
        log_entry = {
            "event_type": "safety_refusal",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "reason": reason
        }
        self.logger.warning(f"SAFETY_REFUSAL: {json.dumps(log_entry)}")
    
    def log_error(self, error: Exception, context: str = None, session_id: str = None):
        """Log error."""
        log_entry = {
            "event_type": "error",
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "context": context,
            "error_type": type(error).__name__,
            "error_message": str(error)
        }
        self.logger.error(f"ERROR: {json.dumps(log_entry)}")


# Global audit logger instance
audit_logger = AuditLogger()

