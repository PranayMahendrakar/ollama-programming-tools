"""Tool 13: Version Control Workflow Assistant - Master Git and collaboration."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a Git and version control expert.

Topics:
- Git commands and workflows
- Branching strategies (GitFlow, GitHub Flow, Trunk-based)
- Merge vs Rebase
- Conflict resolution
- Code review best practices
- CI/CD integration

Provide clear commands, explain what they do, and warn about dangerous operations."""

def run():
    console.print("[bold cyan]📦 Version Control Assistant[/bold cyan]")
    console.print("[dim]Master Git and collaboration workflows[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need help with?[/green]",
        choices=["git-command", "fix-problem", "learn-workflow", "best-practices"],
        default="git-command"
    )
    
    if mode == "git-command":
        task = Prompt.ask("[green]What do you want to do?[/green]")
        
        prompt = f"""Help with Git task: {task}

Provide:
1. 💻 COMMAND(S)
   ```bash
   # Git commands to run
   ```

2. 📝 EXPLANATION
   - What each command does
   - Step-by-step process

3. ⚠️ WARNINGS
   - Any risks
   - What could go wrong

4. 🔄 UNDO OPTION
   - How to reverse if needed

5. 💡 TIPS
   - Shortcuts
   - Better alternatives

6. 📚 RELATED COMMANDS
   - Similar operations"""

    elif mode == "fix-problem":
        console.print("\n[yellow]Describe your Git problem:[/yellow]")
        problem = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Fix this Git problem:

{problem}

Provide:
1. 🔍 DIAGNOSIS
   - What happened
   - Why it occurred

2. ✅ SOLUTION
   ```bash
   # Commands to fix
   ```

3. 📝 STEP-BY-STEP
   - Detailed instructions
   - What to expect

4. ⚠️ BEFORE YOU START
   - Backup commands
   - Safety checks

5. 🛡️ PREVENTION
   - How to avoid next time

6. 🆘 IF IT GOES WRONG
   - Recovery options"""

    elif mode == "learn-workflow":
        workflow = Prompt.ask(
            "[green]Which workflow?[/green]",
            choices=["gitflow", "github-flow", "trunk-based", "compare-all"],
            default="github-flow"
        )
        
        team_size = Prompt.ask("[green]Team size[/green]", default="small")
        
        prompt = f"""Explain Git workflow: {workflow}

Team size: {team_size}

{"Compare all workflows:" if workflow == "compare-all" else ""}

1. 📋 OVERVIEW
   - What it is
   - When to use it

2. 🌳 BRANCH STRUCTURE
   ```
   ASCII diagram of branches
   ```

3. 🔄 WORKFLOW STEPS
   - Step-by-step process
   - Commands at each step

4. 📝 NAMING CONVENTIONS
   - Branch names
   - Commit messages

5. 🔀 MERGE STRATEGY
   - When to merge vs rebase
   - How to handle PRs

6. 👥 TEAM PRACTICES
   - Code review process
   - Release process

7. 💻 COMMON COMMANDS
   ```bash
   # Daily workflow commands
   ```

8. ⚠️ PITFALLS
   - Common mistakes
   - How to avoid"""

    else:  # best-practices
        aspect = Prompt.ask(
            "[green]Which aspect?[/green]",
            choices=["commits", "branches", "code-review", "collaboration", "all"],
            default="all"
        )
        
        prompt = f"""Git best practices for: {aspect}

1. 📝 COMMIT BEST PRACTICES
   - Message format
   - Commit size
   - When to commit

2. 🌳 BRANCHING BEST PRACTICES
   - Naming conventions
   - Lifecycle
   - Cleanup

3. 🔍 CODE REVIEW BEST PRACTICES
   - PR descriptions
   - Review process
   - Feedback guidelines

4. 👥 COLLABORATION
   - Communication
   - Conflict handling
   - Documentation

5. 🔧 CONFIGURATION
   ```bash
   # Recommended git config
   ```

6. 📋 CHECKLIST
   - Before pushing
   - Before merging"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📦 Git Assistant", result, "green")

if __name__ == "__main__":
    run()
