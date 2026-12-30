import ast
import re
from pathlib import Path
from collections import Counter


def scan_file(filename):
    findings = []
    risk_score = 0

    try:
        source = Path(filename).read_text(encoding="utf-8")
    except OSError as error:
        return [{
            "issue": f"File error: {error}",
            "line": "N/A",
            "severity": "ERROR",
            "suggestion": "Check the filename and try again."
        }], 0, {}

    lines = source.splitlines()

    # 1. Detect hardcoded passwords and API keys
    patterns = {
        "Hardcoded password": r'password\s*=\s*["\'][^"\']+["\']',
        "Hardcoded API key": r'api[_-]?key\s*=\s*["\'][^"\']+["\']'
    }

    for line_number, line in enumerate(lines, 1):
        for name, pattern in patterns.items():
            if re.search(pattern, line, re.IGNORECASE):
                findings.append({
                    "issue": name,
                    "line": line_number,
                    "severity": "HIGH",
                    "suggestion": "Store secrets in environment variables."
                })
                risk_score += 25

    # 2. Detect dangerous functions
    function_count = 0
    complexity = 1

    try:
        tree = ast.parse(source)

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                function_count += 1

            if isinstance(node, (ast.If, ast.For, ast.While,
                                 ast.ExceptHandler, ast.With)):
                complexity += 1

            if isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1

            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):

                if node.func.id == "eval":
                    findings.append({
                        "issue": "Dangerous eval() function",
                        "line": node.lineno,
                        "severity": "HIGH",
                        "suggestion": "Avoid eval(). Use safer alternatives."
                    })
                    risk_score += 25

                elif node.func.id == "exec":
                    findings.append({
                        "issue": "Dangerous exec() function",
                        "line": node.lineno,
                        "severity": "HIGH",
                        "suggestion": "Avoid exec() with untrusted input."
                    })
                    risk_score += 25

    except SyntaxError as error:
        findings.append({
            "issue": f"Syntax error: {error.msg}",
            "line": error.lineno,
            "severity": "ERROR",
            "suggestion": "Correct the Python syntax."
        })
        risk_score += 25

    # 3. Detect duplicate non-empty lines
    cleaned_lines = [
        line.strip() for line in lines
        if line.strip() and not line.strip().startswith("#")
    ]

    duplicates = [
        line for line, count in Counter(cleaned_lines).items()
        if count > 1
    ]

    for duplicate in duplicates:
        findings.append({
            "issue": "Duplicate code line",
            "line": "Multiple",
            "severity": "LOW",
            "suggestion": "Consider reusing a function instead of repeating code."
        })

    # 4. Advanced analysis summary
    analysis = {
        "function_count": function_count,
        "complexity": complexity,
        "duplicate_lines": len(duplicates)
    }

    return findings, min(risk_score, 100), analysis