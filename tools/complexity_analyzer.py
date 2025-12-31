"""Tool 5: Algorithm Complexity Analyzer - Understand Big O and optimize code."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in algorithm analysis and computational complexity.

Complexity classes:
- O(1) - Constant
- O(log n) - Logarithmic
- O(n) - Linear
- O(n log n) - Linearithmic
- O(n²) - Quadratic
- O(n³) - Cubic
- O(2ⁿ) - Exponential
- O(n!) - Factorial

Analysis types:
- Time complexity
- Space complexity
- Best/Average/Worst case
- Amortized analysis

Explain in practical terms with real examples."""

def run():
    console.print("[bold cyan]📈 Algorithm Complexity Analyzer[/bold cyan]")
    console.print("[dim]Understand Big O and optimize your algorithms[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-code", "learn-bigO", "compare-algorithms", "optimize"],
        default="analyze-code"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "analyze-code":
        console.print("\n[yellow]Paste code to analyze complexity:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Analyze the complexity of this code:

Language: {language}
```
{code}
```

Provide:
1. ⏱️ TIME COMPLEXITY
   - Big O notation
   - Best case
   - Average case
   - Worst case
   - Explanation of analysis

2. 💾 SPACE COMPLEXITY
   - Big O notation
   - Extra space used
   - Stack space (if recursive)

3. 🔍 LINE-BY-LINE ANALYSIS
   - Which lines contribute to complexity
   - Loop analysis
   - Recursive call analysis

4. 📊 PRACTICAL IMPACT
   | Input Size | Estimated Operations | Time @ 1M ops/sec |

5. 🚨 BOTTLENECKS
   - Performance issues
   - Scaling concerns

6. ✨ OPTIMIZATION SUGGESTIONS
   - How to improve
   - Alternative approaches
   - Trade-offs"""

    elif mode == "learn-bigO":
        level = Prompt.ask("[green]Your level[/green]", 
                         choices=["beginner", "intermediate", "advanced"],
                         default="beginner")
        
        prompt = f"""Teach Big O notation for {level} level:

1. 📚 WHAT IS BIG O?
   - Simple explanation
   - Why it matters
   - Real-world analogy

2. 📊 COMPLEXITY CLASSES
   For each class (O(1) through O(n!)):
   - What it means
   - Visual growth rate
   - Code example in {language}
   - Real algorithm example

3. 📈 COMPLEXITY CHART
   - Visual comparison
   - When each becomes slow

4. 🔍 HOW TO ANALYZE
   - Step-by-step method
   - Rules for calculating
   - Common patterns

5. 💡 TIPS & TRICKS
   - Quick identification
   - Common mistakes

6. 🎮 PRACTICE PROBLEMS
   - Analyze these code snippets
   - Answers included"""

    elif mode == "compare-algorithms":
        problem = Prompt.ask("[green]What problem are you solving?[/green]")
        
        prompt = f"""Compare algorithm complexities for: {problem}

Language: {language}

1. 📋 ALGORITHMS AVAILABLE
   - List common approaches

2. 📊 COMPLEXITY COMPARISON
   | Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space |

3. 💻 CODE EXAMPLES
   Each algorithm implemented

4. 🎯 WHEN TO USE EACH
   - Best scenarios
   - Trade-offs

5. 📈 BENCHMARK GUIDE
   - Expected performance
   - Input size thresholds

6. ✅ RECOMMENDATION
   - Best general choice
   - Situational picks"""

    else:  # optimize
        console.print("\n[yellow]Paste code to optimize:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Optimize this code's complexity:

Language: {language}
```
{code}
```

Provide:
1. 📊 CURRENT COMPLEXITY
   - Time: O(?)
   - Space: O(?)

2. 🔍 INEFFICIENCIES
   - What's slow and why

3. ✨ OPTIMIZED VERSION
   ```{language.lower()}
   # Optimized code
   ```

4. 📈 NEW COMPLEXITY
   - Time: O(?)
   - Space: O(?)
   - Improvement factor

5. 🔧 TECHNIQUES USED
   - What optimizations applied
   - General techniques to remember

6. ⚖️ TRADE-OFFS
   - What was sacrificed
   - Is it worth it"""

    console.print("\n[yellow]Analyzing complexity...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📈 Complexity Analysis", result, "blue")

if __name__ == "__main__":
    run()
