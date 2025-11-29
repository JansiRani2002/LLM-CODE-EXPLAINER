import ast

def parse_code(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {"error": "Invalid Python code"}

    summary = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            summary.append(f"Function name: {node.name}")

        if isinstance(node, ast.Assign):
            summary.append("Variable assignment found")

        if isinstance(node, ast.If):
            summary.append("Conditional (if/else) found")

        if isinstance(node, ast.For):
            summary.append("For-loop found")

        if isinstance(node, ast.While):
            summary.append("While-loop found")

        if isinstance(node, ast.Return):
            summary.append("Return statement detected")

    return "\n".join(summary)
