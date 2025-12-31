"""Tool 12: Coding Competition Trainer - Practice competitive programming."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a competitive programming coach and problem setter.

Competition platforms: LeetCode, Codeforces, HackerRank, AtCoder, TopCoder

Topics:
- Arrays and Strings
- Dynamic Programming
- Graph Algorithms
- Tree Algorithms
- Binary Search
- Greedy Algorithms
- Number Theory
- Bit Manipulation

Teach optimal solutions, time complexity analysis, and competition strategies."""

def run():
    console.print("[bold cyan]🏆 Coding Competition Trainer[/bold cyan]")
    console.print("[dim]Practice competitive programming skills[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["practice-problem", "solve-problem", "learn-topic", "optimize-solution"],
        default="practice-problem"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    
    if mode == "practice-problem":
        difficulty = Prompt.ask(
            "[green]Difficulty[/green]",
            choices=["easy", "medium", "hard", "expert"],
            default="medium"
        )
        
        topic = Prompt.ask("[green]Topic (or 'any')[/green]", default="any")
        
        prompt = f"""Generate a coding challenge:

Difficulty: {difficulty}
Topic: {topic}
Language: {language}

Create:
1. 📋 PROBLEM STATEMENT
   - Clear description
   - Input format
   - Output format
   - Constraints

2. 📊 EXAMPLES
   - 2-3 test cases
   - Input → Output
   - Explanation

3. 💡 HINTS (hidden by default)
   - Hint 1: Approach
   - Hint 2: Algorithm
   - Hint 3: Edge cases

4. ✨ SOLUTION
   ```{language.lower()}
   # Optimal solution
   ```

5. 📝 EXPLANATION
   - Algorithm used
   - Time complexity
   - Space complexity
   - Why this approach

6. 🎯 SIMILAR PROBLEMS
   - Related challenges to try"""

    elif mode == "solve-problem":
        console.print("\n[yellow]Paste the problem statement:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        
        prompt = f"""Solve this competitive programming problem:

```
{problem}
```

Language: {language}

Provide:
1. 🧠 ANALYSIS
   - Understand the problem
   - Identify constraints
   - Key observations

2. 💭 APPROACH
   - Brute force idea
   - Optimal approach
   - Why optimal works

3. ✨ SOLUTION
   ```{language.lower()}
   # Complete solution
   ```

4. 📊 COMPLEXITY
   - Time: O(?)
   - Space: O(?)

5. 🧪 TEST CASES
   - Edge cases to verify
   - Tricky inputs

6. 🔍 COMMON MISTAKES
   - What to avoid

7. 📚 RELATED CONCEPTS
   - Patterns to remember"""

    elif mode == "learn-topic":
        topic = Prompt.ask(
            "[green]Topic to learn[/green]",
            choices=["dp", "graphs", "trees", "binary-search", "greedy", "strings", "math"],
            default="dp"
        )
        
        level = Prompt.ask(
            "[green]Your level[/green]",
            choices=["beginner", "intermediate", "advanced"],
            default="beginner"
        )
        
        prompt = f"""Teach competitive programming topic: {topic}

Level: {level}
Language: {language}

Provide:
1. 📚 OVERVIEW
   - What it is
   - When to use it
   - Key patterns

2. 🎯 CORE CONCEPTS
   - Fundamental ideas
   - Templates/patterns

3. 💻 TEMPLATE CODE
   ```{language.lower()}
   # Common template
   ```

4. 📝 PRACTICE PROBLEMS
   5 problems (easy → hard):
   - Problem description
   - Key insight
   - Solution approach

5. 🚀 PRO TIPS
   - Competition tricks
   - Time-saving techniques

6. 📈 PROGRESSION
   - What to learn next
   - Related topics"""

    else:  # optimize-solution
        console.print("\n[yellow]Paste your solution:[/yellow]")
        solution = get_multiline_input("Enter code (type 'END' when done):")
        
        console.print("\n[dim]Paste the problem (optional):[/dim]")
        problem = get_multiline_input("Enter problem (or 'END' to skip):")
        
        prompt = f"""Optimize this competition solution:

{"Problem:" + chr(10) + problem if problem.strip() else ""}

Current solution:
```
{solution}
```

Language: {language}

Provide:
1. 📊 CURRENT ANALYSIS
   - Time complexity
   - Space complexity
   - Bottlenecks

2. ⚡ OPTIMIZATIONS
   - Specific improvements
   - Algorithm changes
   - Data structure choices

3. ✨ OPTIMIZED SOLUTION
   ```{language.lower()}
   # Faster solution
   ```

4. 📈 IMPROVEMENT
   - New complexity
   - Speed gain

5. 💡 COMPETITION TIPS
   - Common optimizations
   - Language-specific tricks"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🏆 Competition Trainer", result, "blue")

if __name__ == "__main__":
    run()
