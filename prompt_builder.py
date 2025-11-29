def build_prompt(code: str, parsed_info: str):
    prompt = f"""
You are an expert Python instructor.
Explain the following code in a simple, step-by-step manner.

---

### Code:
{code}

---

### AST Summary:
{parsed_info}

---

### Explain:
1. What the function does
2. Step-by-step logic
3. Explain variables
4. Explain loops/conditions
5. Time complexity
6. Improvements

Keep it beginner-friendly.
"""
    return prompt
