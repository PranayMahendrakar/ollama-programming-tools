#!/usr/bin/env python3
"""
Ollama Programming Assistance Tools - 15 AI-Powered Developer Assistants
Run: python main.py
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Beginner Coding Coach", "tools.coding_coach", "Patient guidance for new programmers"),
    2: ("Programming Pattern Recommender", "tools.pattern_recommender", "Suggest design patterns for your problem"),
    3: ("Debugging Strategy Advisor", "tools.debugging_advisor", "Learn systematic debugging approaches"),
    4: ("Code Style Consistency Checker", "tools.style_checker", "Ensure consistent code style"),
    5: ("Algorithm Complexity Analyzer", "tools.complexity_analyzer", "Understand Big O and optimize"),
    6: ("Test Case Generator", "tools.test_generator", "Generate comprehensive test cases"),
    7: ("API Documentation Simplifier", "tools.api_simplifier", "Make API docs easy to understand"),
    8: ("Programming Concept Visualizer", "tools.concept_visualizer", "Visualize programming concepts"),
    9: ("Database Query Optimizer", "tools.query_optimizer", "Optimize SQL and database queries"),
    10: ("Front-End Design Advisor", "tools.frontend_advisor", "UI/UX and front-end best practices"),
    11: ("Code Refactoring Guide", "tools.refactoring_guide", "Make code cleaner and maintainable"),
    12: ("Coding Competition Trainer", "tools.competition_trainer", "Practice competitive programming"),
    13: ("Version Control Workflow Assistant", "tools.git_assistant", "Master Git and collaboration"),
    14: ("Framework Selection Advisor", "tools.framework_advisor", "Choose the right framework"),
    15: ("Technical Requirement Analyzer", "tools.requirement_analyzer", "Analyze project requirements"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]💻 Ollama Programming Assistance Tools[/bold cyan]\n"
        "[dim]15 AI-Powered Tools for Developers[/dim]",
        border_style="cyan"
    ))
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=35)
    table.add_column("Description", style="dim")
    
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    
    table.add_row("0", "Exit", "Quit the application")
    console.print(table)
    console.print()

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Happy coding! 💻[/yellow]")
        sys.exit(0)
    
    if choice not in TOOLS:
        console.print("[red]Invalid choice. Please try again.[/red]")
        return
    
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except ImportError as e:
        console.print(f"[red]Error loading module: {e}[/red]")
    except Exception as e:
        console.print(f"[red]Error running tool: {e}[/red]")
    
    console.print("\n[dim]Press Enter to return to menu...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
        console.print("[green]✓ Ollama connected successfully[/green]\n")
    except Exception as e:
        console.print(f"[red]✗ Ollama not running. Please start Ollama first.[/red]")
        console.print(f"[dim]Run: ollama serve[/dim]\n")
        sys.exit(1)
    
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select a tool", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break

if __name__ == "__main__":
    main()
