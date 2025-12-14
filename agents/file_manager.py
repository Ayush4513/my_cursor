"""
File Manager Agent - Handles file and folder creation requests
"""

import os
import re
from pathlib import Path
from typing import Dict, Any, List, Optional


class FileManagerAgent:
    """Agent responsible for creating files and folders"""
    
    def __init__(self):
        self.workspace_root = Path.cwd()
    
    def handle_request(self, request: str) -> Dict[str, Any]:
        """
        Handle file/folder creation requests
        
        Args:
            request: Natural language request
            
        Returns:
            Dictionary with success status and message
        """
        try:
            # Parse request to extract file/folder names and paths
            parsed = self._parse_request(request)
            
            if not parsed:
                return {
                    'success': False,
                    'message': "Could not understand the request. Please specify what files or folders to create."
                }
            
            results = []
            
            for item in parsed:
                if item['type'] == 'folder':
                    result = self._create_folder(item['path'])
                    results.append(result)
                elif item['type'] == 'file':
                    result = self._create_file(item['path'], item.get('content', ''))
                    results.append(result)
            
            success_count = sum(1 for r in results if r['success'])
            total_count = len(results)
            
            message = f"Successfully created {success_count}/{total_count} items:\n"
            for r in results:
                # Use ASCII-safe characters for cross-platform compatibility
                status = "[OK]" if r['success'] else "[FAIL]"
                message += f"  {status} {r['path']}\n"
            
            return {
                'success': success_count > 0,
                'message': message,
                'results': results
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Error: {str(e)}"
            }
    
    def _parse_request(self, request: str) -> List[Dict[str, Any]]:
        """
        Parse natural language request to extract file/folder information
        
        Args:
            request: User request string
            
        Returns:
            List of dictionaries with type, path, and optional content
        """
        items = []
        request_lower = request.lower()
        
        # Patterns to match file/folder names
        # Look for quoted strings, file extensions, or common patterns
        patterns = [
            r'["\']([^"\']+)["\']',  # Quoted strings
            r'(\w+\.(py|js|ts|html|css|json|txt|md|yml|yaml|xml))',  # Files with extensions
            r'folder\s+([\w/\\]+)',  # "folder name"
            r'directory\s+([\w/\\]+)',  # "directory name"
            r'file\s+([\w/\\\.]+)',  # "file name"
        ]
        
        # Extract potential paths
        found_paths = []
        for pattern in patterns:
            matches = re.findall(pattern, request, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    found_paths.append(match[0])
                else:
                    found_paths.append(match)
        
        # If no patterns found, try to extract from common phrases
        if not found_paths:
            # Look for "create X" or "make X" patterns
            create_pattern = r'(?:create|make|add|new)\s+([\w/\\\.]+)'
            matches = re.findall(create_pattern, request, re.IGNORECASE)
            found_paths.extend(matches)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_paths = []
        for path in found_paths:
            if path not in seen:
                seen.add(path)
                unique_paths.append(path)
        
        # Determine type and create items
        for path_str in unique_paths:
            path = Path(path_str)
            
            # Determine if it's a folder or file
            if path.suffix:  # Has extension, likely a file
                item_type = 'file'
            elif 'folder' in request_lower or 'directory' in request_lower:
                item_type = 'folder'
            else:
                # Default: if it has a common file extension pattern, it's a file
                item_type = 'file'
            
            items.append({
                'type': item_type,
                'path': path_str,
                'content': ''
            })
        
        # If still no items found, try a simpler approach
        if not items:
            # Extract any word sequences that might be paths
            words = request.split()
            for i, word in enumerate(words):
                if word.lower() in ['create', 'make', 'add', 'new']:
                    if i + 1 < len(words):
                        next_word = words[i + 1]
                        # Clean up the word
                        next_word = next_word.strip('.,!?;:')
                        if next_word:
                            path = Path(next_word)
                            item_type = 'file' if path.suffix else 'folder'
                            items.append({
                                'type': item_type,
                                'path': next_word,
                                'content': ''
                            })
        
        return items
    
    def _create_folder(self, folder_path: str) -> Dict[str, Any]:
        """Create a folder/directory"""
        try:
            full_path = self.workspace_root / folder_path
            full_path.mkdir(parents=True, exist_ok=True)
            return {
                'success': True,
                'path': str(full_path.relative_to(self.workspace_root)),
                'type': 'folder'
            }
        except Exception as e:
            return {
                'success': False,
                'path': folder_path,
                'type': 'folder',
                'error': str(e)
            }
    
    def _create_file(self, file_path: str, content: str = '') -> Dict[str, Any]:
        """Create a file with optional content"""
        try:
            full_path = self.workspace_root / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            # If file exists and has content, don't overwrite
            if full_path.exists() and not content:
                return {
                    'success': False,
                    'path': str(full_path.relative_to(self.workspace_root)),
                    'type': 'file',
                    'error': 'File already exists'
                }
            
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return {
                'success': True,
                'path': str(full_path.relative_to(self.workspace_root)),
                'type': 'file'
            }
        except Exception as e:
            return {
                'success': False,
                'path': file_path,
                'type': 'file',
                'error': str(e)
            }

