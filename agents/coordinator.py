"""
Agent Coordinator - Orchestrates multiple agents to handle user requests
"""

from typing import List, Dict, Any
from .file_manager import FileManagerAgent
from .code_generator import CodeGeneratorAgent


class AgentCoordinator:
    """Coordinates multiple agents to fulfill user requests"""
    
    def __init__(self):
        self.file_manager = FileManagerAgent()
        self.code_generator = CodeGeneratorAgent()
        self.conversation_history = []
    
    def process_request(self, user_request: str) -> Dict[str, Any]:
        """
        Process user request and coordinate agents to fulfill it
        
        Args:
            user_request: Natural language request from user
            
        Returns:
            Dictionary with results and status
        """
        self.conversation_history.append({"role": "user", "content": user_request})
        
        # Analyze request to determine which agents to use
        request_lower = user_request.lower()
        
        # Determine intent
        if any(keyword in request_lower for keyword in ['create', 'make', 'new', 'add', 'generate']):
            if any(keyword in request_lower for keyword in ['file', 'folder', 'directory']):
                # File/folder creation request
                result = self.file_manager.handle_request(user_request)
            elif any(keyword in request_lower for keyword in ['code', 'function', 'class', 'script']):
                # Code generation request
                result = self.code_generator.handle_request(user_request)
            else:
                # General creation - try file manager first
                result = self.file_manager.handle_request(user_request)
                if not result.get('success'):
                    result = self.code_generator.handle_request(user_request)
        else:
            # Default to file manager for general requests
            result = self.file_manager.handle_request(user_request)
        
        self.conversation_history.append({"role": "assistant", "content": result.get('message', '')})
        
        return result
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history"""
        return self.conversation_history

