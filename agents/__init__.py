"""
Multi-Agent Code Generation System
Similar to Cursor - helps create files and folders as requested
"""

from .coordinator import AgentCoordinator
from .file_manager import FileManagerAgent
from .code_generator import CodeGeneratorAgent

__all__ = ['AgentCoordinator', 'FileManagerAgent', 'CodeGeneratorAgent']

