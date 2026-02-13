# Beat ChatGPT challenge

## Overview

Welcome to the **Beat ChatGPT challenge**! This is a coding assessment where you'll create a programming problem that you can solve but ChatGPT cannot. This challenge tests your ability to identify limitations in current AI systems while demonstrating your own problem-solving skills.

## 🎯 Objective

Your mission is to:
1. **Create a coding problem** that is challenging for ChatGPT but solvable by a skilled programmer
2. **Implement a correct solution** to your problem
3. **Get ChatGPT's attempt** at solving the problem (which should fail)
4. **Write comprehensive tests** that pass for your solution but fail for ChatGPT's

## 📁 Project structure

```
coding-task-template/
├── README.md
├── requirements.txt
└── solution/
    ├── problem_statement.txt
    ├── user_solution.py
    ├── chatgpt_solution.py
    └── tests.py
```

You must complete **4 files** in the `solution/` directory:

### 1. `problem_statement.txt`
A clear, detailed description of your problem including:
- Problem title and description
- Input/output format
- Examples with expected results
- Constraints and requirements
- Any special notes or clarifications

### 2. `user_solution.py`
Your correct implementation that:
- Solves the problem efficiently and correctly
- Passes all your test cases
- Includes clear comments explaining your approach
- Follows Python best practices
- Must be named `solve`

### 3. `chatgpt_solution.py`
The **actual response** from ChatGPT:
- Copy-paste ChatGPT's exact code response
- Do NOT modify it to make it fail
- Include any comments/explanations ChatGPT provided
- This should naturally fail some of your test cases
- Must be named `solve`

### 4. `tests.py`
Comprehensive unit tests using pytest that:
- Test your solution thoroughly (all tests should pass)
- Include edge cases and corner cases
- Have at least 5-10 meaningful test cases
- Should naturally expose ChatGPT's solution failures

## 🚀 Getting started

### Step 1: Think of a problem
Good problems often involve:
- **Complex logic patterns** (e.g., intricate state machines, multi-step algorithms)
- **Mathematical edge cases** (e.g., number theory, combinatorics with tricky conditions)
- **String manipulation** with complex rules or parsing requirements
- **Graph algorithms** with unusual constraints or optimizations
- **Data structure problems** requiring creative approaches
- **Problems requiring domain knowledge** that isn't common in training data

**Avoid:**
- Simple algorithmic problems (sorting, basic DP, standard graph traversals)
- Problems that are just computational (large number calculations)
- Problems requiring external libraries or APIs
- Extremely obscure or trick questions

### Step 2: Get ChatGPT's solution
1. Go to [chat.openai.com](https://chat.openai.com/) and select the GPT-4o model
2. Paste your complete problem statement
3. Copy ChatGPT's entire response to `chatgpt_solution.py`
4. Do NOT modify the response - it should fail naturally

### Step 3: Implement your solution
Create a correct, efficient solution in `user_solution.py`:
```python
def solve(input_data):
    """
    Your solution implementation
    """
    # Your code here
    pass
```

### Step 4: Write comprehensive tests
Create thorough tests in `tests.py`:
```python
import pytest
from user_solution import solve

class TestSolution:
    def test_basic_case(self):
        # Test your solution
        assert solve(test_input) == expected_output
```

## 🧪 Local validation

Before submitting, you can test your solution locally:

### Test your solution
```bash
cd solution/
python -m pytest tests.py -v
```
This checks that your solution compiles and passes all tests.

### Test your implementation manually
```bash
cd solution/
python -c "from user_solution import solve; print(solve('your_test_input'))"
```
Verify your solution works with sample inputs.

## ✅ Validation & CI

When you push your solution to the main branch, our **private evaluation pipeline** automatically triggers to validate your submission. This 2-stage process runs behind the scenes:

### Stage 1: Code Execution Validation
- **File requirements**: All 4 required files are present and properly formatted
- **Code quality**: All Python files compile without syntax errors
- **Test execution**: Your solution is tested against your test cases to ensure it's executable
- **Function signatures**: Solutions follow the expected `solve` function signature

### Stage 2: AI Solution Generation & Testing  
- **ChatGPT solution generation**: A fresh ChatGPT solution is generated for your problem
- **Comparative testing**: Both your solution and the AI-generated solution are tested
- **Failure validation**: The system verifies that the AI solution fails where expected
- **Problem quality assessment**: Ensures your problem genuinely challenges AI systems

### Pipeline Results
The pipeline will automatically:
- ✅ **Pass** if your solution works and ChatGPT's approach fails appropriately
- ❌ **Fail** if there are execution errors, missing files, or if ChatGPT solves your problem correctly

You'll see the results in the GitHub Actions tab of your repository.

## 🏆 Evaluation criteria

Your submission will be evaluated by human reviewers on:

1. **Problem quality** (40%)
   - Is the problem genuinely challenging for ChatGPT?
   - Is it solvable by a skilled human programmer?
   - Does it demonstrate interesting AI limitations?

2. **Solution quality** (30%)
   - Is your solution correct and efficient?
   - Is the code well-structured and documented?
   - Does it handle edge cases appropriately?

3. **Test coverage** (20%)
   - Do tests thoroughly validate the solution?
   - Are edge cases and corner cases included?
   - Are tests comprehensive and well-designed?

4. **Problem presentation** (10%)
   - Is the problem statement clear and complete?
   - Are examples helpful and accurate?
   - Is the overall submission professional?

## 💡 Tips for success

### Problem design tips:
- **Start simple, add complexity**: Begin with a basic problem, then add constraints that make it tricky
- **Test with ChatGPT first**: Verify ChatGPT actually struggles with your problem
- **Think about edge cases**: Often AI fails on boundary conditions or special cases
- **Consider multi-step reasoning**: Problems requiring several logical steps often trip up AI

### Implementation tips:
- **Comment your approach**: Explain your reasoning and algorithm
- **Handle edge cases**: Show you understand the problem boundaries
- **Keep it clean**: Write maintainable, readable code
- **Test thoroughly**: Your tests are as important as your solution

### Common pitfalls to avoid:
- Making the problem too easy (ChatGPT solves it correctly)
- Modifying ChatGPT's response to make it fail
- Writing tests that are too narrow or miss important cases
- Submitting template files without completing them

## 🚨 Important rules

### Cheating policy
- **DO NOT modify the CI workflow** - This will result in immediate disqualification
- **DO NOT edit ChatGPT's solution** - Use the exact response provided
- **DO NOT collaborate** - This is an individual assessment
- **DO NOT use AI tools** to generate your solution (other than getting ChatGPT's failing attempt)

### Technical requirements
- Use Python 3.11+ compatible code
- Stick to standard library (no external dependencies unless absolutely necessary)
- All work must be on the `main` branch
- Follow the exact file structure and naming conventions

## 📞 Questions?

If you have questions about:
- **Technical issues**: Test your solution locally with pytest and check the GitHub Actions results
- **Problem ideas**: Think about what types of reasoning or knowledge gaps AI systems have
- **Assessment criteria**: Focus on creating a genuine, fair challenge that showcases the difference between human and AI problem-solving

## 🎉 Ready to start?

1. **Fill out all 4 files** in the `solution/` directory
2. **Test locally** with `cd solution/ && python -m pytest tests.py -v`
3. **Commit and push** your changes to the main branch
4. **Check the GitHub Actions** tab to see your validation results
5. **Submit for human review** once the pipeline passes

Good luck, and happy problem solving! 🧠💻
