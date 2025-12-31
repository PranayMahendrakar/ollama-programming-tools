"""Tool 1: Beginner Coding Coach - Patient guidance for new programmers."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a patient, encouraging coding coach for beginners.

Teaching principles:
- Start from where they are
- Use simple analogies
- Explain WHY, not just HOW
- Celebrate small wins
- Normalize confusion and errors
- Build mental models first
- One concept at a time

When explaining code:
- Line-by-line breakdown
- Plain English translations
- Visual representations
- Real-world analogies
- Common beginner mistakes

Never make beginners feel bad for not knowing something."""

def run():
    console.print("[bold cyan]👨‍🏫 Beginner Coding Coach[/bold cyan]")
    console.print("[dim]Patient guidance for new programmers[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need help with?[/green]",
        choices=["explain-concept", "understand-code", "fix-error", "first-project", "practice"],
        default="explain-concept"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "explain-concept":
        concept = Prompt.ask("[green]What concept do you want to learn?[/green]")
        
        prompt = f"""Explain this programming concept to a complete beginner:

Language: {language}
Concept: {concept}

Provide:
1. 🎯 SIMPLE DEFINITION
   - One sentence, no jargon

2. 🌍 REAL-WORLD ANALOGY
   - Compare to everyday life

3. 💻 SIMPLE CODE EXAMPLE
   ```{language.lower()}
   # Simple example with lots of comments
   ```

4. 🔍 LINE-BY-LINE EXPLANATION
   - What each line does in plain English

5. ❓ WHY IT MATTERS
   - When you'd use this
   - Problems it solves

6. 🎮 TRY IT YOURSELF
   - Simple exercise to practice
   - Expected output

7. 🚫 COMMON MISTAKES
   - What beginners often get wrong
   - How to avoid them

8. 🔗 WHAT'S NEXT
   - Related concepts to learn"""

    elif mode == "understand-code":
        console.print("\n[yellow]Paste the code you want explained:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Explain this code to a complete beginner:

Language: {language}
```
{code}
```

Provide:
1. 📋 OVERVIEW
   - What this code does (one paragraph)

2. 🔢 LINE-BY-LINE BREAKDOWN
   For each line:
   - Line number
   - The code
   - Plain English explanation
   - Any new concepts

3. 🔄 HOW IT FLOWS
   - Step-by-step what happens when it runs

4. 📚 KEY CONCEPTS USED
   - List concepts with brief explanations

5. 🤔 WHY WRITTEN THIS WAY
   - Design decisions explained

6. ✏️ SIMPLER VERSION (if possible)
   - Beginner-friendly alternative"""

    elif mode == "fix-error":
        console.print("\n[yellow]Paste your code:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        error = Prompt.ask("[green]What error or problem are you seeing?[/green]")
        
        prompt = f"""Help this beginner fix their code:

Language: {language}
Error/Problem: {error}

Code:
```
{code}
```

Provide:
1. 🔍 WHAT'S WRONG
   - Simple explanation of the error
   - Why it happened

2. ✅ THE FIX
   - Corrected code with comments
   - What was changed and why

3. 🧠 UNDERSTANDING THE ERROR
   - What this error message means
   - How to recognize it in future

4. 🛡️ PREVENTION TIPS
   - How to avoid this mistake

5. 💡 LEARNING MOMENT
   - What concept this teaches"""

    elif mode == "first-project":
        interest = Prompt.ask("[green]What are you interested in? (games, websites, data, automation, etc.)[/green]")
        
        prompt = f"""Suggest a first project for a beginner:

Language: {language}
Interest: {interest}

Provide:
1. 🎯 PROJECT IDEA
   - Simple but satisfying project
   - Why it's good for beginners

2. 📋 WHAT YOU'LL LEARN
   - Concepts covered
   - Skills practiced

3. 📝 STEP-BY-STEP PLAN
   - Break into small steps
   - Each step with guidance

4. 💻 STARTER CODE
   - Basic structure to begin
   - Heavily commented

5. 🎨 WAYS TO CUSTOMIZE
   - How to make it your own

6. 🚀 EXTENSION IDEAS
   - How to expand it later"""

    else:  # practice
        skill = Prompt.ask("[green]What do you want to practice?[/green]", default="basics")
        
        prompt = f"""Create beginner practice exercises:

Language: {language}
Skill: {skill}

Provide 5 exercises from easy to harder:

For each:
1. 📝 THE CHALLENGE
   - Clear description
   - Expected input/output

2. 💡 HINTS
   - Gentle hints (without giving away answer)

3. ✅ SOLUTION
   - Working code
   - Explanation of approach

4. 🎓 WHAT IT TEACHES
   - Concept practiced"""

    console.print("\n[yellow]Preparing your lesson...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("👨‍🏫 Coding Coach", result, "green")
    
    if Prompt.ask("\n[cyan]Ask a follow-up question?[/cyan]", choices=["y", "n"], default="n") == "y":
        followup = Prompt.ask("[green]What's your question?[/green]")
        followup_result = chat(f"Follow-up question from beginner: {followup}", SYSTEM_PROMPT)
        display_result("💬 Follow-up", followup_result, "cyan")

if __name__ == "__main__":
    run()
