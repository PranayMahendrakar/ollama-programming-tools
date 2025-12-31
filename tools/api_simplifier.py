"""Tool 7: API Documentation Simplifier - Make API docs easy to understand."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at explaining APIs and technical documentation.

Simplification strategies:
- Real-world analogies
- Practical examples first
- Progressive complexity
- Common use cases
- Working code snippets
- Visual diagrams (ASCII)

Cover:
- Authentication
- Endpoints
- Request/response formats
- Error handling
- Rate limits
- Best practices"""

def run():
    console.print("[bold cyan]📚 API Documentation Simplifier[/bold cyan]")
    console.print("[dim]Make API documentation easy to understand[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["simplify-docs", "explain-endpoint", "generate-examples", "troubleshoot"],
        default="simplify-docs"
    )
    
    language = Prompt.ask("[green]Programming language for examples[/green]", default="Python")
    
    if mode == "simplify-docs":
        console.print("\n[yellow]Paste API documentation to simplify:[/yellow]")
        docs = get_multiline_input("Enter documentation (type 'END' when done):")
        
        prompt = f"""Simplify this API documentation:

```
{docs}
```

Create a beginner-friendly guide:

1. 🎯 WHAT THIS API DOES
   - One paragraph summary
   - Real-world analogy

2. 🚀 QUICK START
   - Minimum code to get working
   - Step-by-step first call

3. 🔐 AUTHENTICATION
   - Simple explanation
   - Code example

4. 📋 KEY ENDPOINTS
   For each main endpoint:
   - What it does (plain English)
   - When you'd use it
   - Simple example

5. 💻 CODE EXAMPLES ({language})
   ```{language.lower()}
   # Working examples
   ```

6. ⚠️ COMMON MISTAKES
   - What beginners get wrong
   - How to avoid

7. 📞 ERROR HANDLING
   - Common errors
   - How to handle each

8. 💡 PRO TIPS
   - Best practices
   - Performance tips"""

    elif mode == "explain-endpoint":
        endpoint = Prompt.ask("[green]What endpoint or API call?[/green]")
        api_name = Prompt.ask("[green]Which API?[/green]", default="REST API")
        
        prompt = f"""Explain this API endpoint:

API: {api_name}
Endpoint: {endpoint}

Provide:
1. 🎯 WHAT IT DOES
   - Plain English explanation
   - Use case

2. 📝 REQUEST FORMAT
   - Method (GET/POST/etc)
   - URL structure
   - Headers needed
   - Body format

3. 📤 RESPONSE FORMAT
   - Success response
   - Fields explained

4. 💻 WORKING EXAMPLE
   ```{language.lower()}
   # Complete working code
   ```

5. 🔍 PARAMETERS
   | Parameter | Type | Required | Description |

6. ⚠️ ERRORS
   - Possible errors
   - How to handle

7. 💡 TIPS
   - Best practices
   - Common gotchas"""

    elif mode == "generate-examples":
        api_name = Prompt.ask("[green]Which API?[/green]")
        use_case = Prompt.ask("[green]What do you want to do?[/green]")
        
        prompt = f"""Generate API usage examples:

API: {api_name}
Use case: {use_case}
Language: {language}

Provide:
1. 📋 OVERVIEW
   - What we're building
   - API features used

2. 🔧 SETUP
   ```{language.lower()}
   # Installation and setup
   ```

3. 💻 BASIC EXAMPLE
   ```{language.lower()}
   # Simple working example
   ```

4. 🚀 ADVANCED EXAMPLE
   ```{language.lower()}
   # More complete implementation
   ```

5. ⚠️ ERROR HANDLING
   ```{language.lower()}
   # Proper error handling
   ```

6. 🔄 PAGINATION (if applicable)
   - How to handle large results

7. 💡 PRODUCTION TIPS
   - Rate limiting
   - Caching
   - Best practices"""

    else:  # troubleshoot
        console.print("\n[yellow]Describe the API issue you're having:[/yellow]")
        issue = get_multiline_input("Enter description (type 'END' when done):")
        
        console.print("\n[dim]Paste your code (optional):[/dim]")
        code = get_multiline_input("Enter code (or 'END' to skip):")
        
        prompt = f"""Troubleshoot this API issue:

Issue: {issue}
Language: {language}
{"Code:" + chr(10) + "```" + chr(10) + code + chr(10) + "```" if code.strip() else ""}

Provide:
1. 🔍 LIKELY CAUSES
   - Most probable issues
   - Quick checks

2. 🧪 DIAGNOSTICS
   - How to debug
   - What to log

3. ✅ SOLUTIONS
   For each cause:
   - The fix
   - Code example

4. 💻 CORRECTED CODE
   ```{language.lower()}
   # Working version
   ```

5. 🛡️ PREVENTION
   - How to avoid this
   - Best practices"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 API Guide", result, "blue")

if __name__ == "__main__":
    run()
