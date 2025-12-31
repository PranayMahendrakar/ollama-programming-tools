"""Tool 4: Code Style Consistency Checker - Ensure consistent code style."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in code style, readability, and consistency.

Style aspects:
- Naming conventions (camelCase, snake_case, PascalCase)
- Indentation and spacing
- Line length and wrapping
- Comment style and documentation
- Import organization
- Function/class organization
- Consistent patterns throughout

Style guides:
- PEP 8 (Python)
- Google Style Guides
- Airbnb (JavaScript)
- PSR (PHP)
- Standard (Ruby)

Focus on readability and maintainability."""

def run():
    console.print("[bold cyan]✨ Code Style Consistency Checker[/bold cyan]")
    console.print("[dim]Ensure your code follows consistent style[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["check-code", "learn-style", "create-guide", "compare-styles"],
        default="check-code"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "check-code":
        console.print("\n[yellow]Paste code to check for style consistency:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        style_guide = Prompt.ask("[green]Style guide to check against[/green]", 
                                 default="standard" if language.lower() != "python" else "PEP 8")
        
        prompt = f"""Check this code for style consistency:

Language: {language}
Style Guide: {style_guide}

```
{code}
```

Provide:
1. 📊 STYLE SCORE
   - Overall rating (1-10)
   - Consistency level

2. ✅ WHAT'S GOOD
   - Things done well
   - Good patterns used

3. ⚠️ ISSUES FOUND
   For each issue:
   - Line number(s)
   - Problem description
   - Rule violated
   - Severity (minor/moderate/major)

4. ✨ FIXED VERSION
   ```{language.lower()}
   # Corrected code
   ```

5. 📋 SUMMARY
   - Most common issues
   - Priority fixes

6. 🔧 AUTOMATION
   - Linter rules to add
   - Formatter config"""

    elif mode == "learn-style":
        prompt = f"""Teach {language} code style best practices:

1. 📛 NAMING CONVENTIONS
   - Variables
   - Functions/methods
   - Classes
   - Constants
   - Files/modules

2. 📐 FORMATTING
   - Indentation
   - Line length
   - Blank lines
   - Spacing

3. 📝 COMMENTS & DOCS
   - When to comment
   - Documentation style
   - Docstrings

4. 📦 ORGANIZATION
   - Import order
   - Function order
   - Class structure

5. 💻 EXAMPLES
   - Good vs bad
   - Before/after

6. 🔧 TOOLS
   - Linters
   - Formatters
   - Config files"""

    elif mode == "create-guide":
        team_size = Prompt.ask("[green]Team size[/green]", default="small")
        project_type = Prompt.ask("[green]Project type[/green]", default="general")
        
        prompt = f"""Create a code style guide:

Language: {language}
Team: {team_size}
Project: {project_type}

Create a comprehensive style guide covering:

1. 📋 OVERVIEW
   - Purpose of this guide
   - How to use it

2. 📛 NAMING
   - All naming conventions
   - Examples for each

3. 📐 FORMATTING
   - All formatting rules
   - Examples

4. 📝 DOCUMENTATION
   - What to document
   - Format to use

5. 🏗️ CODE ORGANIZATION
   - File structure
   - Import organization
   - Function/class order

6. 💡 BEST PRACTICES
   - Patterns to follow
   - Anti-patterns to avoid

7. 🔧 TOOLING
   - Required tools
   - Configuration files
   - Pre-commit hooks

8. ✅ CHECKLIST
   - Code review checklist"""

    else:  # compare-styles
        prompt = f"""Compare popular {language} style guides:

Compare:
- Official style guide
- Google style
- Community standards

1. 📊 COMPARISON TABLE
   | Aspect | Style 1 | Style 2 | Style 3 |

2. 🔑 KEY DIFFERENCES
   - Major disagreements
   - Different approaches

3. 🎯 RECOMMENDATION
   - Which to choose when
   - How to decide

4. 🔄 COMMON GROUND
   - What everyone agrees on
   - Universal best practices"""

    console.print("\n[yellow]Analyzing style...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("✨ Style Check", result, "cyan")

if __name__ == "__main__":
    run()
