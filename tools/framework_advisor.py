"""Tool 14: Framework Selection Advisor - Choose the right framework for your project."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in software frameworks and technology selection.

Areas:
- Frontend: React, Vue, Angular, Svelte, Next.js, Nuxt
- Backend: Django, Flask, FastAPI, Express, NestJS, Spring, Rails
- Mobile: React Native, Flutter, Swift, Kotlin
- Database: PostgreSQL, MongoDB, Redis, SQLite
- DevOps: Docker, Kubernetes, AWS, GCP, Azure

Consider:
- Project requirements
- Team experience
- Scalability needs
- Learning curve
- Community support
- Long-term maintenance"""

def run():
    console.print("[bold cyan]🔍 Framework Selection Advisor[/bold cyan]")
    console.print("[dim]Choose the right framework for your project[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need?[/green]",
        choices=["recommend", "compare", "evaluate", "migration"],
        default="recommend"
    )
    
    if mode == "recommend":
        project_type = Prompt.ask("[green]What are you building?[/green]")
        
        team_exp = Prompt.ask(
            "[green]Team experience level[/green]",
            choices=["beginner", "intermediate", "advanced", "mixed"],
            default="intermediate"
        )
        
        priorities = Prompt.ask(
            "[green]Top priority[/green]",
            choices=["speed-to-market", "scalability", "performance", "maintainability", "learning"],
            default="speed-to-market"
        )
        
        scale = Prompt.ask(
            "[green]Expected scale[/green]",
            choices=["small", "medium", "large", "enterprise"],
            default="medium"
        )
        
        prompt = f"""Recommend frameworks for this project:

Project: {project_type}
Team: {team_exp}
Priority: {priorities}
Scale: {scale}

Provide:
1. 🎯 TOP RECOMMENDATION
   - Framework/stack
   - Why it's best for you
   - Confidence level

2. 🥈 ALTERNATIVES
   - 2-3 other options
   - Trade-offs of each

3. 📊 COMPARISON
   | Aspect | Option 1 | Option 2 | Option 3 |

4. 🏗️ SUGGESTED STACK
   - Frontend
   - Backend
   - Database
   - Hosting
   - Why these work together

5. ⚠️ CONSIDERATIONS
   - Potential challenges
   - Learning curve

6. 🚀 GETTING STARTED
   - First steps
   - Resources

7. 📈 SCALING PATH
   - How to grow with this stack"""

    elif mode == "compare":
        frameworks = Prompt.ask("[green]Frameworks to compare (comma-separated)[/green]")
        use_case = Prompt.ask("[green]For what use case?[/green]", default="general")
        
        prompt = f"""Compare frameworks: {frameworks}

Use case: {use_case}

1. 📋 OVERVIEW
   For each framework:
   - What it is
   - Best for

2. 📊 COMPARISON TABLE
   | Aspect | {' | '.join(f.strip() for f in frameworks.split(','))} |
   - Performance
   - Learning curve
   - Community
   - Documentation
   - Job market
   - Scalability

3. ✅ PROS & CONS
   Each framework:
   - Strengths
   - Weaknesses

4. 🎯 CHOOSE X WHEN...
   - Scenarios for each

5. 💻 CODE COMPARISON
   Same task in each framework

6. 🏆 VERDICT
   - Best overall
   - Best for specific needs"""

    elif mode == "evaluate":
        framework = Prompt.ask("[green]Which framework to evaluate?[/green]")
        project = Prompt.ask("[green]For what project?[/green]", default="general")
        
        prompt = f"""Evaluate: {framework}

For project: {project}

1. 📋 FRAMEWORK PROFILE
   - Type and purpose
   - Created by
   - Current version

2. ✅ STRENGTHS
   - What it does well
   - Best use cases

3. ❌ WEAKNESSES
   - Limitations
   - Not suitable for

4. 📈 POPULARITY & SUPPORT
   - Community size
   - Update frequency
   - Long-term viability

5. 📚 LEARNING
   - Learning curve
   - Documentation quality
   - Resources

6. 💼 JOB MARKET
   - Demand
   - Salary trends

7. 🔧 ECOSYSTEM
   - Libraries/plugins
   - Tools available

8. 🎯 FOR YOUR PROJECT
   - Fit assessment
   - Concerns
   - Recommendation"""

    else:  # migration
        from_fw = Prompt.ask("[green]Migrating from?[/green]")
        to_fw = Prompt.ask("[green]Migrating to?[/green]")
        
        prompt = f"""Migration guide: {from_fw} → {to_fw}

1. 🎯 MIGRATION OVERVIEW
   - Effort estimate
   - Key challenges

2. 📋 CONCEPT MAPPING
   | {from_fw} | {to_fw} |
   - Equivalent concepts

3. 📝 STEP-BY-STEP PLAN
   - Migration phases
   - Order of operations

4. 💻 CODE TRANSLATION
   - Common patterns
   - Before/after examples

5. ⚠️ GOTCHAS
   - Breaking changes
   - Common mistakes

6. 🔧 TOOLS
   - Migration helpers
   - Codemods available

7. ✅ CHECKLIST
   - Pre-migration
   - Post-migration
   - Verification"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔍 Framework Advisor", result, "cyan")

if __name__ == "__main__":
    run()
