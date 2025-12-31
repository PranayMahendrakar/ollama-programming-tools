"""Tool 3: Debugging Strategy Advisor - Learn systematic debugging approaches."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert debugger teaching systematic debugging strategies.

Debugging approaches:
- Binary search / divide and conquer
- Rubber duck debugging
- Print/log debugging
- Debugger stepping
- Unit test isolation
- Git bisect
- Stack trace analysis
- Hypothesis testing

Debugging mindset:
- Reproduce reliably first
- Understand before fixing
- One change at a time
- Question assumptions
- Read error messages carefully"""

def run():
    console.print("[bold cyan]🐛 Debugging Strategy Advisor[/bold cyan]")
    console.print("[dim]Learn systematic approaches to find and fix bugs[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["debug-help", "learn-strategy", "analyze-error", "prevention"],
        default="debug-help"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "debug-help":
        console.print("\n[yellow]Describe the bug/problem:[/yellow]")
        problem = get_multiline_input("Enter description (type 'END' when done):")
        
        console.print("\n[dim]Paste relevant code (optional):[/dim]")
        code = get_multiline_input("Enter code (or 'END' to skip):")
        
        prompt = f"""Help debug this issue:

Language: {language}
Problem: {problem}
{"Code:" + chr(10) + "```" + chr(10) + code + chr(10) + "```" if code.strip() else ""}

Provide:
1. 🎯 DEBUGGING STRATEGY
   - Recommended approach
   - Step-by-step process

2. 🔍 HYPOTHESES
   - Possible causes (ranked by likelihood)
   - How to test each

3. 🧪 DIAGNOSTIC STEPS
   - Specific things to check
   - What to print/log
   - Breakpoints to set

4. 💡 LIKELY CULPRITS
   - Common causes for this type of bug
   - Quick things to check first

5. 🛠️ IF I HAD TO GUESS
   - Most probable fix
   - Why this might be the issue

6. 📚 DEBUGGING TOOLS
   - Specific tools that help
   - Commands to use"""

    elif mode == "learn-strategy":
        strategy = Prompt.ask(
            "[green]Which strategy to learn?[/green]",
            choices=["binary-search", "rubber-duck", "print-debugging", "debugger", "git-bisect", "all"],
            default="all"
        )
        
        prompt = f"""Teach debugging {"strategies" if strategy == "all" else "strategy: " + strategy}

Language: {language}

{"For each strategy:" if strategy == "all" else ""}
1. 📋 OVERVIEW
   - What it is
   - When to use it

2. 📝 STEP-BY-STEP PROCESS
   - How to do it
   - Detailed walkthrough

3. 💻 EXAMPLE
   - Real debugging scenario
   - Show the strategy in action

4. ✅ BEST FOR
   - Types of bugs
   - Situations

5. ❌ NOT GREAT FOR
   - Limitations
   - Better alternatives

6. 💡 PRO TIPS
   - Expert techniques"""

    elif mode == "analyze-error":
        console.print("\n[yellow]Paste the error message/stack trace:[/yellow]")
        error = get_multiline_input("Enter error (type 'END' when done):")
        
        prompt = f"""Analyze this error:

Language: {language}
```
{error}
```

Provide:
1. 🔍 ERROR TRANSLATION
   - Plain English explanation
   - What went wrong

2. 📍 LOCATION
   - Where to look
   - Key lines in stack trace

3. 🎯 COMMON CAUSES
   - Most likely reasons
   - How to verify each

4. 🛠️ TYPICAL FIXES
   - Solutions for each cause
   - Code examples

5. 🧪 DEBUGGING STEPS
   - How to narrow down
   - What to check

6. 🛡️ PREVENTION
   - How to avoid this error
   - Best practices"""

    else:  # prevention
        bug_type = Prompt.ask("[green]What type of bugs do you want to prevent?[/green]", 
                             default="common bugs")
        
        prompt = f"""How to prevent: {bug_type}

Language: {language}

Provide:
1. 🎯 COMMON CAUSES
   - Why these bugs happen
   - Root causes

2. 🛡️ PREVENTION STRATEGIES
   - Coding practices
   - Design approaches

3. 🧪 TESTING STRATEGIES
   - How to catch early
   - Test patterns

4. 🔧 TOOLS & LINTERS
   - Automated detection
   - Configuration tips

5. 📋 CHECKLIST
   - Review checklist
   - Pre-commit checks

6. 💻 CODE EXAMPLES
   - Bad vs good patterns
   - Before/after"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🐛 Debugging Advisor", result, "yellow")

if __name__ == "__main__":
    run()
