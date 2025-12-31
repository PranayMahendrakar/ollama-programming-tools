"""Tool 8: Programming Concept Visualizer - Visualize programming concepts."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at visualizing programming concepts using ASCII art and diagrams.

Visualization types:
- Data structure diagrams
- Algorithm flow
- Memory layout
- Call stacks
- Object relationships
- State machines
- Execution traces

Use clear ASCII art:
- Boxes: ┌─┐│└─┘
- Arrows: → ← ↑ ↓ ↔
- Trees: ├── └──
- Lines: ─ │ ┼

Make abstract concepts concrete and visual."""

def run():
    console.print("[bold cyan]🎨 Programming Concept Visualizer[/bold cyan]")
    console.print("[dim]See programming concepts visually[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to visualize?[/green]",
        choices=["data-structure", "algorithm", "memory", "concept", "code-execution"],
        default="data-structure"
    )
    
    if mode == "data-structure":
        structure = Prompt.ask("[green]Which data structure?[/green]")
        
        prompt = f"""Visualize: {structure}

1. 📊 BASIC STRUCTURE
   - ASCII diagram showing layout

2. 🔄 OPERATIONS
   Visual for each operation:
   - Insert
   - Delete
   - Search
   - Traverse

3. 💾 MEMORY LAYOUT
   - How it's stored in memory
   - Pointers/references

4. 📈 GROWTH
   - How it expands
   - Visual of resizing

5. 🆚 COMPARISON
   - Visual vs other structures

6. 💻 CODE MAPPING
   - Connect code to visual"""

    elif mode == "algorithm":
        algorithm = Prompt.ask("[green]Which algorithm?[/green]")
        
        prompt = f"""Visualize algorithm: {algorithm}

1. 🎯 OVERVIEW
   - What it does (visual)

2. 📝 STEP-BY-STEP
   Visual execution with example:
   - Initial state
   - Each step with diagram
   - Final state

3. 🔄 FLOWCHART
   ```
   ASCII flowchart of the algorithm
   ```

4. 🎬 ANIMATION
   - Frame by frame execution
   - State changes shown

5. 💡 KEY INSIGHTS
   - Visual explanation of why it works

6. 📊 COMPLEXITY
   - Visual of growth rate"""

    elif mode == "memory":
        concept = Prompt.ask("[green]What memory concept?[/green]", 
                           default="stack vs heap")
        
        prompt = f"""Visualize memory concept: {concept}

1. 💾 MEMORY LAYOUT
   ```
   ASCII diagram of memory organization
   ```

2. 📍 POINTERS & REFERENCES
   - Visual of how they work

3. 🔄 LIFECYCLE
   - Allocation
   - Usage
   - Deallocation

4. 🎬 EXAMPLE TRACE
   - Code execution with memory state

5. ⚠️ COMMON ISSUES
   - Visual of memory problems

6. 💡 MENTAL MODEL
   - Analogy diagram"""

    elif mode == "concept":
        concept = Prompt.ask("[green]What programming concept?[/green]")
        
        prompt = f"""Visualize concept: {concept}

1. 🎯 BIG PICTURE
   - Main idea visually

2. 🏗️ STRUCTURE
   - Components diagram

3. 🔄 HOW IT WORKS
   - Step-by-step visual

4. 🌍 REAL-WORLD ANALOGY
   - Visual comparison

5. 💻 CODE ↔ VISUAL
   - Map code to diagram

6. 🔗 RELATIONSHIPS
   - How it connects to other concepts"""

    else:  # code-execution
        console.print("\n[yellow]Paste code to trace:[/yellow]")
        from .base import get_multiline_input
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Visualize this code's execution:

```
{code}
```

Provide:
1. 🎬 EXECUTION TRACE
   Step-by-step with visuals:
   - Variables state
   - Memory changes
   - Call stack

2. 📊 VARIABLE TIMELINE
   | Step | var1 | var2 | var3 |

3. 📚 CALL STACK
   ```
   Stack visualization at key points
   ```

4. 🔄 DATA FLOW
   - How data moves through code

5. 💾 MEMORY STATE
   - Key snapshots

6. 🎯 OUTPUT
   - Final result with explanation"""

    console.print("\n[yellow]Creating visualization...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎨 Visualization", result, "magenta")

if __name__ == "__main__":
    run()
