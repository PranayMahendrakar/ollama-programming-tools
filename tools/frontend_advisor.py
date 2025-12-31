"""Tool 10: Front-End Design Advisor - UI/UX and front-end best practices."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert front-end developer and UI/UX advisor.

Areas of expertise:
- CSS/SCSS best practices
- Responsive design
- Accessibility (WCAG)
- Performance optimization
- Component architecture
- Design systems
- Animation and UX

Frameworks: React, Vue, Angular, Svelte, vanilla JS
Styling: CSS, Tailwind, styled-components, CSS-in-JS"""

def run():
    console.print("[bold cyan]🎨 Front-End Design Advisor[/bold cyan]")
    console.print("[dim]UI/UX and front-end best practices[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["review-ui", "responsive-help", "accessibility", "performance", "component-design"],
        default="review-ui"
    )
    
    framework = Prompt.ask("[green]Framework/Library[/green]", default="React")
    
    if mode == "review-ui":
        console.print("\n[yellow]Paste your HTML/JSX and CSS:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Review this front-end code:

Framework: {framework}

```
{code}
```

Provide:
1. 🎨 VISUAL ASSESSMENT
   - Layout structure
   - Design patterns used

2. ✅ WHAT'S GOOD
   - Best practices followed
   - Clean patterns

3. ⚠️ ISSUES
   - CSS problems
   - HTML structure issues
   - Component concerns

4. ♿ ACCESSIBILITY
   - A11y issues
   - ARIA needs

5. 📱 RESPONSIVENESS
   - Mobile considerations
   - Breakpoint suggestions

6. ✨ IMPROVED VERSION
   ```jsx
   // Better implementation
   ```

7. 💡 TIPS
   - Modern CSS techniques
   - UX improvements"""

    elif mode == "responsive-help":
        console.print("\n[yellow]Describe or paste your current layout:[/yellow]")
        layout = get_multiline_input("Enter description/code (type 'END' when done):")
        
        prompt = f"""Make this responsive:

Framework: {framework}

Current:
{layout}

Provide:
1. 📱 RESPONSIVE STRATEGY
   - Mobile-first approach
   - Breakpoint plan

2. 💻 CODE IMPLEMENTATION
   ```css
   /* Responsive CSS */
   ```

3. 📐 BREAKPOINTS
   | Device | Width | Changes |

4. 🔧 FLEXBOX/GRID SOLUTION
   - Layout technique
   - Implementation

5. 🖼️ IMAGES & MEDIA
   - Responsive images
   - srcset usage

6. 🧪 TESTING
   - How to test
   - Common issues"""

    elif mode == "accessibility":
        console.print("\n[yellow]Paste code to check accessibility:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Accessibility review:

Framework: {framework}

```
{code}
```

Check WCAG 2.1 compliance:

1. 📊 A11Y SCORE
   - Level A/AA/AAA compliance

2. 🚨 CRITICAL ISSUES
   - Must-fix problems
   - WCAG violations

3. ⚠️ WARNINGS
   - Should-fix issues

4. ✅ GOOD PRACTICES
   - What's done well

5. 🔧 FIXES
   For each issue:
   - Problem
   - Solution code
   - Why it matters

6. ♿ ARIA
   - Missing ARIA labels
   - Role attributes

7. ⌨️ KEYBOARD
   - Focus management
   - Tab order

8. 🎨 COLOR/CONTRAST
   - Contrast issues
   - Color blindness"""

    elif mode == "performance":
        console.print("\n[yellow]Paste front-end code to optimize:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Optimize front-end performance:

Framework: {framework}

```
{code}
```

Analyze and optimize:

1. 📊 PERFORMANCE ISSUES
   - Render blocking
   - Large bundles
   - Expensive operations

2. ⚡ QUICK WINS
   - Easy optimizations
   - Big impact changes

3. 🔄 RENDER OPTIMIZATION
   - Unnecessary re-renders
   - Memoization needs

4. 📦 BUNDLE SIZE
   - Code splitting
   - Tree shaking

5. 🖼️ ASSETS
   - Image optimization
   - Lazy loading

6. ✨ OPTIMIZED CODE
   ```jsx
   // Optimized version
   ```

7. 📈 METRICS
   - What to measure
   - Tools to use"""

    else:  # component-design
        component = Prompt.ask("[green]What component do you want to build?[/green]")
        
        prompt = f"""Design a reusable component:

Component: {component}
Framework: {framework}

Provide:
1. 🎯 COMPONENT DESIGN
   - Purpose
   - Use cases

2. 📋 PROPS/API
   | Prop | Type | Default | Description |

3. 💻 IMPLEMENTATION
   ```jsx
   // Complete component code
   ```

4. 🎨 STYLING
   ```css
   /* Component styles */
   ```

5. ♿ ACCESSIBILITY
   - A11y considerations
   - ARIA implementation

6. 📱 RESPONSIVE
   - Mobile behavior

7. 🧪 TESTS
   - Test cases
   - Edge cases

8. 📚 DOCUMENTATION
   - Usage examples
   - Props documentation"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎨 Front-End Advice", result, "magenta")

if __name__ == "__main__":
    run()
