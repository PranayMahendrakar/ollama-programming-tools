"""Tool 6: Test Case Generator - Generate comprehensive test cases."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in software testing and test case design.

Testing strategies:
- Boundary value analysis
- Equivalence partitioning
- Decision table testing
- State transition testing
- Error guessing
- Edge case identification

Test types:
- Unit tests
- Integration tests
- Edge cases
- Negative tests
- Performance tests
- Security tests

Follow testing best practices and generate comprehensive coverage."""

def run():
    console.print("[bold cyan]🧪 Test Case Generator[/bold cyan]")
    console.print("[dim]Generate comprehensive test cases for your code[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["generate-tests", "edge-cases", "test-data", "coverage-check"],
        default="generate-tests"
    )
    
    language = Prompt.ask("[green]Programming language[/green]", default="Python")
    framework = Prompt.ask("[green]Testing framework[/green]", 
                          default="pytest" if language.lower() == "python" else "jest")
    
    if mode == "generate-tests":
        console.print("\n[yellow]Paste the code/function to test:[/yellow]")
        code = get_multiline_input("Enter code (type 'END' when done):")
        
        prompt = f"""Generate comprehensive test cases:

Language: {language}
Framework: {framework}

Code to test:
```
{code}
```

Generate:
1. 📋 TEST PLAN
   - What to test
   - Test categories

2. ✅ HAPPY PATH TESTS
   - Normal usage tests
   - Expected inputs

3. 🔍 EDGE CASES
   - Boundary values
   - Empty inputs
   - Maximum values

4. ❌ NEGATIVE TESTS
   - Invalid inputs
   - Error conditions

5. 💻 TEST CODE
   ```{language.lower()}
   # Complete test file using {framework}
   ```

6. 📊 COVERAGE NOTES
   - What's covered
   - Any gaps"""

    elif mode == "edge-cases":
        func_desc = Prompt.ask("[green]Describe the function/feature[/green]")
        input_types = Prompt.ask("[green]What are the input types?[/green]")
        
        prompt = f"""Generate edge cases:

Function: {func_desc}
Inputs: {input_types}
Language: {language}

Identify ALL edge cases:

1. 🔢 NUMERIC EDGE CASES
   - Zero, negative, positive
   - Min/max values
   - Overflow potential
   - Floating point precision

2. 📝 STRING EDGE CASES
   - Empty string
   - Very long strings
   - Special characters
   - Unicode/encoding

3. 📦 COLLECTION EDGE CASES
   - Empty collection
   - Single element
   - Duplicates
   - Null elements

4. 🔄 STATE EDGE CASES
   - Initial state
   - Concurrent access
   - Order dependencies

5. 💾 RESOURCE EDGE CASES
   - Memory limits
   - File not found
   - Network failure

6. 💻 TEST CODE
   ```{language.lower()}
   # Edge case tests
   ```"""

    elif mode == "test-data":
        data_type = Prompt.ask("[green]What type of test data?[/green]")
        quantity = Prompt.ask("[green]How many examples?[/green]", default="10")
        
        prompt = f"""Generate test data:

Type: {data_type}
Quantity: {quantity}
Language: {language}

Generate:
1. 📊 VALID DATA
   - Normal cases
   - Variety of values

2. 🔍 BOUNDARY DATA
   - Edge values
   - Limits

3. ❌ INVALID DATA
   - Wrong types
   - Out of range

4. 🎲 RANDOM DATA
   - Varied inputs
   - Stress test data

5. 💻 DATA FIXTURES
   ```{language.lower()}
   # Test data fixtures/factories
   ```

6. 📁 DATA FILES
   - JSON/CSV format if applicable"""

    else:  # coverage-check
        console.print("\n[yellow]Paste your test code:[/yellow]")
        tests = get_multiline_input("Enter test code (type 'END' when done):")
        
        console.print("\n[dim]Paste the code being tested:[/dim]")
        code = get_multiline_input("Enter source code (type 'END' when done):")
        
        prompt = f"""Analyze test coverage:

Source code:
```
{code}
```

Tests:
```
{tests}
```

Provide:
1. 📊 COVERAGE ANALYSIS
   - Estimated coverage %
   - Covered paths
   - Uncovered paths

2. 🔍 MISSING TESTS
   - What's not tested
   - Why it matters

3. ✅ ADDITIONAL TESTS NEEDED
   ```{language.lower()}
   # New tests to add
   ```

4. 💡 IMPROVEMENT SUGGESTIONS
   - Test quality
   - Better assertions"""

    console.print("\n[yellow]Generating tests...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧪 Test Cases", result, "green")
    
    if Prompt.ask("\n[cyan]Save tests to file?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"test_generated.{language.lower()[:2]}")
        with open(filename, 'w') as f:
            f.write(f"# Generated Test Cases\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
