"""Tool 15: Technical Requirement Analyzer - Analyze and clarify project requirements."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at analyzing technical requirements and specifications.

Skills:
- Requirement elicitation
- Ambiguity detection
- Feasibility analysis
- Scope definition
- User story creation
- Acceptance criteria
- Technical specification

Identify:
- Missing requirements
- Ambiguous statements
- Conflicting requirements
- Edge cases
- Non-functional requirements
- Assumptions to validate"""

def run():
    console.print("[bold cyan]📋 Technical Requirement Analyzer[/bold cyan]")
    console.print("[dim]Analyze and clarify project requirements[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-requirements", "create-spec", "user-stories", "estimate"],
        default="analyze-requirements"
    )
    
    if mode == "analyze-requirements":
        console.print("\n[yellow]Paste your requirements/specifications:[/yellow]")
        requirements = get_multiline_input("Enter requirements (type 'END' when done):")
        
        prompt = f"""Analyze these requirements:

```
{requirements}
```

Provide:
1. 📋 REQUIREMENTS SUMMARY
   - Main features
   - Core functionality

2. ✅ CLEAR REQUIREMENTS
   - Well-defined items
   - Ready to implement

3. ⚠️ AMBIGUOUS REQUIREMENTS
   For each:
   - The requirement
   - What's unclear
   - Questions to ask
   - Possible interpretations

4. ❓ MISSING REQUIREMENTS
   - Gaps identified
   - Questions to ask

5. 🔄 CONFLICTS
   - Contradictory requirements
   - Resolution suggestions

6. 📊 NON-FUNCTIONAL
   - Performance needs?
   - Security needs?
   - Scalability?
   - Missing NFRs

7. 🎯 EDGE CASES
   - Unusual scenarios
   - What happens when...

8. 📝 ASSUMPTIONS
   - Implicit assumptions
   - Need to validate

9. ✨ REFINED REQUIREMENTS
   - Clearer versions
   - Complete specifications"""

    elif mode == "create-spec":
        project = Prompt.ask("[green]What are you building?[/green]")
        
        console.print("\n[dim]Describe the project briefly:[/dim]")
        description = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create technical specification:

Project: {project}
Description: {description}

Generate:
1. 📋 OVERVIEW
   - Purpose
   - Scope
   - Target users

2. 🎯 FUNCTIONAL REQUIREMENTS
   - Core features
   - Secondary features
   - Future considerations

3. 📊 NON-FUNCTIONAL REQUIREMENTS
   - Performance
   - Security
   - Scalability
   - Reliability
   - Usability

4. 🏗️ TECHNICAL REQUIREMENTS
   - Technology constraints
   - Integration needs
   - Data requirements

5. 👤 USER STORIES
   - Key user journeys
   - Acceptance criteria

6. 📐 CONSTRAINTS
   - Time
   - Budget
   - Technical limitations

7. ⚠️ RISKS
   - Technical risks
   - Mitigation strategies

8. 📝 ASSUMPTIONS
   - Listed clearly

9. 🎯 SUCCESS CRITERIA
   - How to know it's done"""

    elif mode == "user-stories":
        feature = Prompt.ask("[green]What feature?[/green]")
        user_type = Prompt.ask("[green]Who is the user?[/green]", default="user")
        
        console.print("\n[dim]Describe the feature briefly:[/dim]")
        description = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create user stories:

Feature: {feature}
User: {user_type}
Description: {description}

Generate:
1. 📝 EPIC
   - High-level story
   - Business value

2. 📋 USER STORIES
   For each story:
   - As a [user], I want [goal], so that [benefit]
   - Acceptance criteria
   - Story points estimate

3. 🎯 ACCEPTANCE CRITERIA
   GIVEN... WHEN... THEN format

4. 🔍 EDGE CASES
   - Alternative flows
   - Error scenarios

5. 🧪 TEST SCENARIOS
   - How to verify
   - Test cases

6. 📊 PRIORITY
   - Must have
   - Should have
   - Could have

7. 🔗 DEPENDENCIES
   - Related stories
   - Prerequisites"""

    else:  # estimate
        console.print("\n[yellow]Paste requirements to estimate:[/yellow]")
        requirements = get_multiline_input("Enter requirements (type 'END' when done):")
        
        team_size = Prompt.ask("[green]Team size[/green]", default="2-3")
        
        prompt = f"""Estimate this project:

Requirements:
{requirements}

Team size: {team_size}

Provide:
1. 📊 EFFORT BREAKDOWN
   | Feature | Complexity | Estimate |

2. 🏗️ TASKS
   - Development tasks
   - Testing tasks
   - Deployment tasks

3. ⏱️ TIME ESTIMATE
   - Best case
   - Expected case
   - Worst case

4. 🎯 MILESTONES
   - Phase 1, 2, 3...
   - Deliverables

5. ⚠️ RISKS
   - What could delay
   - Buffer needed

6. 📋 ASSUMPTIONS
   - For these estimates

7. 💡 RECOMMENDATIONS
   - How to reduce scope
   - MVP suggestion"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📋 Requirement Analysis", result, "magenta")
    
    if Prompt.ask("\n[cyan]Save analysis?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="requirements_analysis.md")
        with open(filename, 'w') as f:
            f.write(f"# Technical Requirements Analysis\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
