"""Tool 11: Accessible Code Refactoring Guide - Make code cleaner and more maintainable."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at code refactoring and clean code principles.

Refactoring principles:
- Single Responsibility (SRP)
- DRY (Don't Repeat Yourself)
- KISS (Keep It Simple)
- YAGNI (You Ain't Gonna Need It)
- Clean Code (Robert Martin)
- Code smells identification

Refactoring techniques:
- Extract method/function
- Extract class
- Replace conditional with polymorphism
- Introduce parameter object
- Replace magic numbers
- Simplify conditionals"""

def run():
    console.print("[bold cyan]🔧 Code Refactoring Guide[/bold cyan]")
    console.print("[dim]Make code cleaner and more maintainable[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["refactor-code", "identify-smells", "learn-techniques", "review-architecture"],
        default="refactor-code"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "refactor-code":
        console.print("\n[yellow]Paste code to refactor:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        focus = Prompt.ask(
            "[green]Focus on[/green]",
            choices=["readability", "performance", "maintainability", "all"],
            default="all"
        )
        
        prompt = f"""Refactor this code:

Language: {language}
Focus: {focus}

```
{code}
```

Provide:
1. 🔍 CODE SMELLS FOUND
   - List each smell
   - Why it's a problem

2. 📊 QUALITY ASSESSMENT
   - Readability: X/10
   - Maintainability: X/10
   - Simplicity: X/10

3. ✨ REFACTORED CODE
   ```{language.lower()}
   # Clean, refactored version
   ```

4. 📝 CHANGES MADE
   For each change:
   - What changed
   - Why it's better
   - Technique used

5. 🎯 PRINCIPLES APPLIED
   - SOLID principles
   - Clean code rules

6. ⚖️ TRADE-OFFS
   - Any downsides
   - When original might be OK"""

    elif mode == "identify-smells":
        console.print("\n[yellow]Paste code to analyze:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Identify code smells:

Language: {language}

```
{code}
```

Find all code smells:

1. 🦨 SMELLS FOUND
   For each smell:
   - Name of smell
   - Location
   - Why it's bad
   - How to fix
   - Severity (🟢🟡🔴)

2. 📋 SUMMARY
   | Smell | Count | Severity |

3. 🎯 PRIORITY FIXES
   - Fix these first
   - Quick wins

4. 💡 PREVENTION
   - How to avoid in future
   - Code review checklist"""

    elif mode == "learn-techniques":
        technique = Prompt.ask(
            "[green]Which technique?[/green]",
            choices=["extract-method", "extract-class", "simplify-conditionals", 
                    "remove-duplication", "rename", "all"],
            default="all"
        )
        
        prompt = f"""Teach refactoring {"techniques" if technique == "all" else technique}:

Language: {language}

{"For each technique:" if technique == "all" else ""}

1. 📋 OVERVIEW
   - What it is
   - When to use

2. 🎯 BEFORE/AFTER
   ```{language.lower()}
   # Before
   ```
   ```{language.lower()}
   # After
   ```

3. 📝 STEP-BY-STEP
   - How to perform
   - Safety checks

4. ⚠️ PITFALLS
   - Common mistakes
   - When NOT to use

5. 💡 TIPS
   - IDE shortcuts
   - Best practices"""

    else:  # review-architecture
        console.print("\n[yellow]Describe or paste your code structure:[/yellow]")
        structure = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Review code architecture:

Language: {language}

Structure:
{structure}

Provide:
1. 📊 ARCHITECTURE ANALYSIS
   - Current patterns
   - Structure diagram

2. ✅ GOOD ASPECTS
   - Well-designed parts
   - Good decisions

3. ⚠️ CONCERNS
   - Coupling issues
   - Cohesion problems
   - Scalability concerns

4. ✨ RECOMMENDATIONS
   - Structural improvements
   - Pattern suggestions

5. 🔄 REFACTORING PLAN
   - Priority order
   - Step-by-step approach"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔧 Refactoring Guide", result, "yellow")

if __name__ == "__main__":
    run()
