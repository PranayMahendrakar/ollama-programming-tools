"""Tool 2: Programming Pattern Recommender - Suggest design patterns for your problem."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in software design patterns and best practices.

Pattern categories:
- Creational: Singleton, Factory, Builder, Prototype
- Structural: Adapter, Bridge, Composite, Decorator, Facade, Proxy
- Behavioral: Observer, Strategy, Command, State, Template, Iterator
- Architectural: MVC, MVP, MVVM, Repository, Service Layer

For each pattern:
- When to use it
- When NOT to use it
- Trade-offs
- Implementation examples
- Common mistakes"""

def run():
    console.print("[bold cyan]🎨 Programming Pattern Recommender[/bold cyan]")
    console.print("[dim]Find the right design pattern for your problem[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["recommend", "explain", "compare", "refactor"],
        default="recommend"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "recommend":
        console.print("\n[yellow]Describe your problem or situation:[/yellow]")
        problem = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Recommend design patterns for this problem:

Language: {language}
Problem: {problem}

Provide:
1. 🎯 TOP RECOMMENDATION
   - Pattern name
   - Why it fits
   - Confidence level

2. 🔄 ALTERNATIVES
   - Other patterns that could work
   - Trade-offs of each

3. 💻 IMPLEMENTATION
   ```{language.lower()}
   # Example implementation
   ```

4. ⚠️ WATCH OUT FOR
   - Common mistakes with this pattern
   - When it might be overkill

5. 🔗 COMBINES WELL WITH
   - Complementary patterns"""

    elif mode == "explain":
        pattern = Prompt.ask("[green]Which pattern do you want explained?[/green]")
        
        prompt = f"""Explain this design pattern:

Pattern: {pattern}
Language: {language}

Provide:
1. 📋 OVERVIEW
   - What it is
   - Category (Creational/Structural/Behavioral)
   - One-sentence summary

2. 🤔 PROBLEM IT SOLVES
   - Scenarios where you need it
   - Pain without this pattern

3. 🏗️ STRUCTURE
   - Components/classes involved
   - Relationships diagram (ASCII)

4. 💻 IMPLEMENTATION
   ```{language.lower()}
   # Full working example
   ```

5. ✅ WHEN TO USE
   - Good scenarios
   - Signs you need this pattern

6. ❌ WHEN NOT TO USE
   - Anti-patterns
   - Simpler alternatives

7. 🌍 REAL-WORLD EXAMPLES
   - Where it's used in popular projects

8. 🔗 RELATED PATTERNS
   - Similar patterns
   - Patterns often used together"""

    elif mode == "compare":
        pattern1 = Prompt.ask("[green]First pattern[/green]")
        pattern2 = Prompt.ask("[green]Second pattern[/green]")
        
        prompt = f"""Compare these design patterns:

Pattern 1: {pattern1}
Pattern 2: {pattern2}
Language: {language}

Provide:
1. 📊 COMPARISON TABLE
   | Aspect | {pattern1} | {pattern2} |
   
2. 🎯 KEY DIFFERENCES
   - Intent
   - Structure
   - Use cases

3. 💻 CODE COMPARISON
   Same problem solved both ways

4. ✅ CHOOSE {pattern1} WHEN...
   - Scenarios

5. ✅ CHOOSE {pattern2} WHEN...
   - Scenarios

6. 🔄 CAN THEY WORK TOGETHER?
   - If yes, how"""

    else:  # refactor
        console.print("\n[yellow]Paste code you want to refactor with patterns:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Refactor this code using appropriate design patterns:

Language: {language}
```
{code}
```

Provide:
1. 🔍 ANALYSIS
   - Current issues/smells
   - Opportunities for patterns

2. 🎨 RECOMMENDED PATTERNS
   - Which patterns to apply
   - Why each helps

3. ✨ REFACTORED CODE
   ```{language.lower()}
   # Refactored with patterns
   ```

4. 📈 IMPROVEMENTS
   - What's better now
   - Maintainability gains

5. ⚠️ TRADE-OFFS
   - Added complexity
   - When original might be fine"""

    console.print("\n[yellow]Analyzing patterns...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎨 Pattern Recommendation", result, "magenta")

if __name__ == "__main__":
    run()
