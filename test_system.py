#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick test script to verify the multi-agent system works
"""

import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from agents.coordinator import AgentCoordinator

def test_system():
    """Test the system with sample requests"""
    coordinator = AgentCoordinator()
    
    print("Testing Multi-Agent System...")
    print("=" * 50)
    
    # Test 1: Create a file
    print("\nTest 1: Creating a test file...")
    result = coordinator.process_request("create file test_example.txt")
    print(f"Success: {result.get('success')}")
    msg = result.get('message', '')
    # Replace problematic unicode characters for Windows console
    msg = msg.replace('✓', '[OK]').replace('✗', '[FAIL]')
    print(f"Message: {msg[:100]}")
    
    # Test 2: Create a folder
    print("\nTest 2: Creating a test folder...")
    result = coordinator.process_request("make folder test_folder")
    print(f"Success: {result.get('success')}")
    msg = result.get('message', '')
    # Replace problematic unicode characters for Windows console
    msg = msg.replace('✓', '[OK]').replace('✗', '[FAIL]')
    print(f"Message: {msg[:100]}")
    
    # Test 3: Generate code
    print("\nTest 3: Generating Python code...")
    result = coordinator.process_request("create a Python script called test_script.py")
    print(f"Success: {result.get('success')}")
    msg = result.get('message', '')
    # Replace problematic unicode characters for Windows console
    msg = msg.replace('✓', '[OK]').replace('✗', '[FAIL]')
    print(f"Message: {msg[:100]}")
    
    print("\n" + "=" * 50)
    print("All tests completed!")
    print("\nTo run the interactive system, use: python main.py")

if __name__ == "__main__":
    test_system()

