"""Tool 9: Database Query Optimizer - Optimize SQL and database queries."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert database administrator and query optimizer.

Optimization techniques:
- Index usage and design
- Query rewriting
- Join optimization
- Subquery elimination
- Proper WHERE clause ordering
- EXPLAIN plan analysis
- Denormalization when appropriate

Cover:
- SQL (MySQL, PostgreSQL, SQLite)
- NoSQL query patterns
- ORM optimization
- Performance benchmarking"""

def run():
    console.print("[bold cyan]🗄️ Database Query Optimizer[/bold cyan]")
    console.print("[dim]Optimize your database queries[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["optimize-query", "explain-plan", "index-advice", "schema-review"],
        default="optimize-query"
    )
    
    db_type = Prompt.ask("[green]Database type[/green]", 
                        default="PostgreSQL",
                        choices=["PostgreSQL", "MySQL", "SQLite", "MongoDB", "Other"])
    
    if mode == "optimize-query":
        console.print("\n[yellow]Paste your SQL query:[/yellow]")
        query = get_multiline_input("Enter query (type 'END' when done):")
        
        console.print("\n[dim]Describe your table structure (optional):[/dim]")
        schema = get_multiline_input("Enter schema (or 'END' to skip):")
        
        prompt = f"""Optimize this query:

Database: {db_type}

Query:
```sql
{query}
```

{"Schema:" + chr(10) + schema if schema.strip() else ""}

Provide:
1. 🔍 ANALYSIS
   - What this query does
   - Performance concerns

2. ⚠️ ISSUES FOUND
   - Inefficiencies
   - Anti-patterns
   - Missing optimizations

3. ✨ OPTIMIZED QUERY
   ```sql
   -- Optimized version
   ```

4. 📈 IMPROVEMENTS
   - What changed
   - Expected performance gain

5. 📊 INDEX RECOMMENDATIONS
   - Indexes to create
   - Why they help

6. 💡 ALTERNATIVE APPROACHES
   - Different ways to achieve same result
   - Trade-offs

7. 🧪 HOW TO VERIFY
   - EXPLAIN usage
   - Benchmark approach"""

    elif mode == "explain-plan":
        console.print("\n[yellow]Paste your EXPLAIN output:[/yellow]")
        explain = get_multiline_input("Enter EXPLAIN output (type 'END' when done):")
        
        console.print("\n[dim]Paste the query (optional):[/dim]")
        query = get_multiline_input("Enter query (or 'END' to skip):")
        
        prompt = f"""Analyze this EXPLAIN plan:

Database: {db_type}

```
{explain}
```

{"Query:" + chr(10) + "```sql" + chr(10) + query + chr(10) + "```" if query.strip() else ""}

Provide:
1. 📖 PLAIN ENGLISH EXPLANATION
   - What's happening
   - Execution order

2. 🚨 RED FLAGS
   - Full table scans
   - Missing indexes
   - Expensive operations

3. 📊 COST BREAKDOWN
   - Where time is spent
   - Bottlenecks

4. ✨ RECOMMENDATIONS
   - How to improve
   - Index suggestions

5. 🎯 OPTIMAL PLAN
   - What good plan looks like"""

    elif mode == "index-advice":
        console.print("\n[yellow]Paste your common queries:[/yellow]")
        queries = get_multiline_input("Enter queries (type 'END' when done):")
        
        console.print("\n[dim]Paste table schema:[/dim]")
        schema = get_multiline_input("Enter schema (type 'END' when done):")
        
        prompt = f"""Recommend indexes:

Database: {db_type}

Schema:
```sql
{schema}
```

Common queries:
```sql
{queries}
```

Provide:
1. 📊 CURRENT INDEX ANALYSIS
   - What exists
   - What's missing

2. ✨ RECOMMENDED INDEXES
   ```sql
   -- CREATE INDEX statements
   ```
   For each:
   - Which queries it helps
   - How much improvement

3. ⚠️ INDEXES TO AVOID
   - Why some indexes hurt
   - Over-indexing signs

4. 🔄 COMPOSITE INDEXES
   - Multi-column recommendations
   - Column order matters

5. 💾 STORAGE TRADE-OFFS
   - Space cost
   - Write performance impact

6. 📋 INDEX STRATEGY
   - Overall approach
   - Maintenance tips"""

    else:  # schema-review
        console.print("\n[yellow]Paste your database schema:[/yellow]")
        schema = get_multiline_input("Enter schema (type 'END' when done):")
        
        prompt = f"""Review this database schema:

Database: {db_type}

```sql
{schema}
```

Provide:
1. 📊 OVERVIEW
   - Tables and relationships
   - Entity diagram (ASCII)

2. ✅ GOOD PRACTICES
   - What's done well

3. ⚠️ ISSUES
   - Normalization problems
   - Missing constraints
   - Data type issues

4. ✨ RECOMMENDATIONS
   - Schema improvements
   - Constraint additions

5. 📈 PERFORMANCE TIPS
   - Partitioning advice
   - Denormalization options

6. 🔒 SECURITY
   - Permission recommendations"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🗄️ Query Optimization", result, "cyan")

if __name__ == "__main__":
    run()
