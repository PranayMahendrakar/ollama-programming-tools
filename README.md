# 💻 Ollama Programming Assistance Tools

**15 AI-Powered Tools for Developers**

A collection of local LLM-powered tools built with [Ollama](https://ollama.ai) to help with coding, debugging, optimization, and software development.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-Required-orange.svg)

## 📋 Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Beginner Coding Coach** | Patient guidance for new programmers |
| 2 | **Programming Pattern Recommender** | Suggest design patterns for your problem |
| 3 | **Debugging Strategy Advisor** | Learn systematic debugging approaches |
| 4 | **Code Style Consistency Checker** | Ensure consistent code style |
| 5 | **Algorithm Complexity Analyzer** | Understand Big O and optimize |
| 6 | **Test Case Generator** | Generate comprehensive test cases |
| 7 | **API Documentation Simplifier** | Make API docs easy to understand |
| 8 | **Programming Concept Visualizer** | Visualize data structures and algorithms |
| 9 | **Database Query Optimizer** | Optimize SQL and database queries |
| 10 | **Front-End Design Advisor** | UI/UX and front-end best practices |
| 11 | **Code Refactoring Guide** | Make code cleaner and maintainable |
| 12 | **Coding Competition Trainer** | Practice competitive programming |
| 13 | **Version Control Workflow Assistant** | Master Git and collaboration |
| 14 | **Framework Selection Advisor** | Choose the right framework |
| 15 | **Technical Requirement Analyzer** | Analyze project requirements |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama** (https://ollama.ai)
   ```bash
   # Linux
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # macOS
   brew install ollama
   ```

2. **Pull a model** (codellama recommended for programming)
   ```bash
   ollama pull llama3.2
   # or for coding-specific:
   ollama pull codellama
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

### Installation

```bash
cd ollama-programming-tools
pip install -r requirements.txt
python main.py
```

## 📖 Tool Details

### 1. Beginner Coding Coach
Patient, encouraging guidance for new programmers:
- Concept explanations with analogies
- Line-by-line code breakdown
- Error fixing with learning
- First project guidance

### 2. Programming Pattern Recommender
Find the right design pattern:
- Problem → Pattern matching
- Implementation examples
- Pattern comparisons
- Refactoring suggestions

### 3. Debugging Strategy Advisor
Systematic debugging approaches:
- Binary search debugging
- Rubber duck debugging
- Stack trace analysis
- Error message interpretation

### 4. Code Style Consistency Checker
Maintain clean, consistent code:
- Style guide compliance (PEP 8, Google, Airbnb)
- Naming conventions
- Formatting rules
- Auto-fix suggestions

### 5. Algorithm Complexity Analyzer
Understand and optimize performance:
- Big O analysis
- Line-by-line complexity
- Optimization suggestions
- Complexity comparisons

### 6. Test Case Generator
Comprehensive testing:
- Unit test generation
- Edge case identification
- Test data generation
- Coverage analysis

### 7. API Documentation Simplifier
Understand APIs easily:
- Plain English explanations
- Working code examples
- Troubleshooting help
- Quick start guides

### 8. Programming Concept Visualizer
See concepts visually:
- Data structure diagrams
- Algorithm visualization
- Memory layout
- Execution traces

### 9. Database Query Optimizer
Optimize database performance:
- Query analysis
- Index recommendations
- EXPLAIN plan interpretation
- Schema review

### 10. Front-End Design Advisor
UI/UX best practices:
- Code review for front-end
- Responsive design help
- Accessibility checks
- Performance optimization

### 11. Code Refactoring Guide
Clean code principles:
- Code smell detection
- Refactoring techniques
- Before/after examples
- Architecture review

### 12. Coding Competition Trainer
Competitive programming practice:
- Problem generation
- Solution strategies
- Optimization tips
- Topic-based learning

### 13. Version Control Workflow Assistant
Master Git:
- Command help
- Workflow guidance
- Problem fixing
- Best practices

### 14. Framework Selection Advisor
Choose the right tools:
- Framework recommendations
- Comparisons
- Migration guides
- Stack suggestions

### 15. Technical Requirement Analyzer
Clarify project requirements:
- Requirement analysis
- Ambiguity detection
- User story creation
- Effort estimation

## 📁 Project Structure

```
ollama-programming-tools/
├── main.py                     # Main menu interface
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── tools/
    ├── __init__.py
    ├── base.py                 # Shared utilities
    ├── coding_coach.py         # Tool 1
    ├── pattern_recommender.py  # Tool 2
    ├── debugging_advisor.py    # Tool 3
    ├── style_checker.py        # Tool 4
    ├── complexity_analyzer.py  # Tool 5
    ├── test_generator.py       # Tool 6
    ├── api_simplifier.py       # Tool 7
    ├── concept_visualizer.py   # Tool 8
    ├── query_optimizer.py      # Tool 9
    ├── frontend_advisor.py     # Tool 10
    ├── refactoring_guide.py    # Tool 11
    ├── competition_trainer.py  # Tool 12
    ├── git_assistant.py        # Tool 13
    ├── framework_advisor.py    # Tool 14
    └── requirement_analyzer.py # Tool 15
```

## ⚙️ Configuration

Change the default model in `tools/base.py`:
```python
DEFAULT_MODEL = "llama3.2"  # or "codellama" for coding
```

## 📝 License

MIT License - Free to use and modify!

---

**Happy Coding! 💻**
