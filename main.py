#!/usr/bin/env python3
"""
Multi-Agent Code Generation System
Main entry point - Interactive CLI similar to Cursor
"""

import sys
import io
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from agents.coordinator import AgentCoordinator

# Fix Windows console encoding for Unicode characters
if sys.platform == 'win32':
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except AttributeError:
        pass  # Already wrapped or not applicable

console = Console()


def print_banner():
    """Print welcome banner"""
    banner = """
# Multi-Agent Code Generation System
## Cursor-like Assistant for File and Code Generation
"""
    console.print(Markdown(banner))
    console.print()


def print_help():
    """Print help information"""
    help_text = """
## Available Commands:

- **Create files/folders**: 
  - "create file example.py"
  - "make folder src"
  - "add new file config.json"

- **Generate code**:
  - "create a Python script"
  - "generate a JavaScript class"
  - "make a Python function"

- **Commands**:
  - `help` - Show this help message
  - `history` - Show conversation history
  - `exit` or `quit` - Exit the program

## Examples:
- "create a file called main.py"
- "make a folder named src"
- "generate a Python class called User"
- "create file config.json and folder data"
"""
    console.print(Panel(Markdown(help_text), title="Help", border_style="blue"))


def main():
    """Main interactive loop"""
    print_banner()
    
    coordinator = AgentCoordinator()
    
    console.print("[bold green]Multi-Agent System Ready![/bold green]")
    console.print("[dim]Type 'help' for commands, 'exit' to quit[/dim]\n")
    
    while True:
        try:
            # Get user input
            user_input = Prompt.ask("\n[bold cyan]You[/bold cyan]")
            
            if not user_input.strip():
                continue
            
            # Handle special commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                console.print("\n[bold yellow]Goodbye![/bold yellow]")
                break
            
            if user_input.lower() == 'help':
                print_help()
                continue
            
            if user_input.lower() == 'history':
                history = coordinator.get_history()
                if history:
                    console.print("\n[bold]Conversation History:[/bold]")
                    for msg in history[-10:]:  # Show last 10 messages
                        role = msg['role']
                        content = msg['content'][:100]  # Truncate long messages
                        style = "cyan" if role == "user" else "green"
                        console.print(f"[{style}]{role}:[/{style}] {content}")
                else:
                    console.print("[dim]No history yet[/dim]")
                continue
            
            # Process request through coordinator
            console.print("\n[bold yellow]Processing...[/bold yellow]")
            result = coordinator.process_request(user_input)
            
            # Display result
            if result.get('success'):
                console.print(f"\n[bold green]✓ Success![/bold green]")
                console.print(Panel(result.get('message', ''), border_style="green"))
            else:
                console.print(f"\n[bold red]✗ Error[/bold red]")
                console.print(Panel(result.get('message', 'Unknown error'), border_style="red"))
            
        except KeyboardInterrupt:
            console.print("\n\n[bold yellow]Interrupted. Type 'exit' to quit.[/bold yellow]")
        except Exception as e:
            console.print(f"\n[bold red]Unexpected error: {str(e)}[/bold red]")


if __name__ == "__main__":
    main()

