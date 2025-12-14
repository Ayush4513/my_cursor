"""
Code Generator Agent - Handles code generation requests
"""

from typing import Dict, Any
from .file_manager import FileManagerAgent


class CodeGeneratorAgent:
    """Agent responsible for generating code based on user requests"""
    
    def __init__(self):
        self.file_manager = FileManagerAgent()
        self.code_templates = {
            'python': {
                'script': '#!/usr/bin/env python3\n"""\n{description}\n"""\n\n\ndef main():\n    pass\n\n\nif __name__ == "__main__":\n    main()\n',
                'class': 'class {name}:\n    """{description}"""\n    \n    def __init__(self):\n        pass\n',
                'function': 'def {name}({params}):\n    """{description}"""\n    pass\n'
            },
            'javascript': {
                'script': '// {description}\n\nfunction main() {\n    // TODO: Implement\n}\n\nmain();\n',
                'class': 'class {name} {{\n    constructor() {{\n        // TODO: Implement\n    }}\n}}\n',
                'function': 'function {name}({params}) {{\n    // {description}\n    // TODO: Implement\n}}\n'
            }
        }
    
    def handle_request(self, request: str) -> Dict[str, Any]:
        """
        Handle code generation requests
        
        Args:
            request: Natural language request for code generation
            
        Returns:
            Dictionary with success status and message
        """
        try:
            # Determine what kind of code to generate
            request_lower = request.lower()
            
            # Detect language
            language = 'python'  # default
            if 'javascript' in request_lower or 'js' in request_lower:
                language = 'javascript'
            elif 'python' in request_lower or 'py' in request_lower:
                language = 'python'
            
            # Detect code type
            code_type = 'script'
            if 'class' in request_lower:
                code_type = 'class'
            elif 'function' in request_lower or 'def' in request_lower:
                code_type = 'function'
            
            # Generate code
            code = self._generate_code(language, code_type, request)
            
            # Extract filename from request or use default
            filename = self._extract_filename(request, language)
            
            # Create file with generated code
            result = self.file_manager._create_file(filename, code)
            
            if result['success']:
                return {
                    'success': True,
                    'message': f"Generated {language} {code_type} in {filename}",
                    'file': filename,
                    'code': code
                }
            else:
                return {
                    'success': False,
                    'message': f"Failed to create file: {result.get('error', 'Unknown error')}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f"Error generating code: {str(e)}"
            }
    
    def _generate_code(self, language: str, code_type: str, request: str) -> str:
        """Generate code based on language, type, and request"""
        templates = self.code_templates.get(language, self.code_templates['python'])
        template = templates.get(code_type, templates['script'])
        
        # Extract name from request
        name = self._extract_name(request)
        description = request[:100]  # Use first 100 chars as description
        
        # Fill template
        code = template.format(
            name=name or 'Main',
            description=description,
            params=''
        )
        
        return code
    
    def _extract_name(self, request: str) -> str:
        """Extract name/identifier from request"""
        import re
        # Look for "class X", "function X", etc.
        patterns = [
            r'class\s+(\w+)',
            r'function\s+(\w+)',
            r'def\s+(\w+)',
            r'(\w+)\s+class',
            r'(\w+)\s+function'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, request, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return 'Main'
    
    def _extract_filename(self, request: str, language: str) -> str:
        """Extract filename from request"""
        import re
        from pathlib import Path
        
        # Look for file paths in request
        patterns = [
            r'["\']([^"\']+\.(py|js|ts))["\']',
            r'(\w+\.(py|js|ts))',
            r'file\s+([\w/\\\.]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, request, re.IGNORECASE)
            if match:
                filename = match.group(1) if isinstance(match.groups(), tuple) else match.group(0)
                return filename
        
        # Default filename based on language
        ext = '.py' if language == 'python' else '.js'
        return f'main{ext}'

