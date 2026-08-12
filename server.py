from mcp.server import MCPServer

mcp = MCPServer("Developer Assistant")


@mcp.tool()
def hello_developer(name: str) -> str:
    """Return a welcome message for a developer."""
    return f"Hello {name}! Welcome to the Developer Assistant MCP Server."


@mcp.tool()
def calculate_lines(code: str) -> str:
    """Count lines and characters in source code."""

    if not code.strip():
        return "Please provide some code."

    lines = code.splitlines()

    total_lines = len(lines)
    non_empty_lines = sum(
        1 for line in lines if line.strip()
    )
    characters = len(code)

    return (
        f"Total lines: {total_lines}\n"
        f"Non-empty lines: {non_empty_lines}\n"
        f"Characters: {characters}"
    )


@mcp.tool()
def explain_code(code: str) -> str:
    """Explain the provided source code."""

    if not code.strip():
        return "Please provide some code."

    return (
        "Code Explanation:\n\n"
        f"{code}\n\n"
        "This code was received successfully. "
        "AI-powered explanation can be added next."
    )


@mcp.tool()
def find_bugs(code: str) -> str:
    """Find common potential bugs in source code."""

    if not code.strip():
        return "Please provide some code."

    issues = []

    if "==" in code and "=" in code:
        issues.append(
            "Check assignment (=) and comparison (==) operators."
        )

    if "except:" in code:
        issues.append(
            "Bare except detected. Catch specific exceptions instead."
        )

    if "eval(" in code:
        issues.append(
            "eval() detected. Avoid eval() with untrusted input."
        )

    if "print(" in code:
        issues.append(
            "print() statements detected. Consider using logging "
            "in production applications."
        )

    if "password" in code.lower():
        issues.append(
            "Possible password handling detected. Avoid hardcoding "
            "credentials."
        )

    if not issues:
        return "No obvious common issues were detected."

    result = "Potential Issues:\n\n"

    for number, issue in enumerate(issues, 1):
        result += f"{number}. {issue}\n"

    return result


@mcp.tool()
def improve_code(code: str) -> str:
    """Suggest improvements for source code."""

    if not code.strip():
        return "Please provide some code."

    suggestions = []

    if "print(" in code:
        suggestions.append(
            "Consider using logging instead of print() "
            "for production applications."
        )

    if len(code.splitlines()) > 50:
        suggestions.append(
            "The code is relatively long. Consider breaking it "
            "into smaller functions."
        )

    if "for i in range(len(" in code:
        suggestions.append(
            "Consider using enumerate() instead of "
            "range(len(...))."
        )

    if "except:" in code:
        suggestions.append(
            "Replace bare except with specific exception handling."
        )

    if not suggestions:
        suggestions.append(
            "No obvious improvements detected. "
            "Consider readability, maintainability, and testing."
        )

    result = "Code Improvement Suggestions:\n\n"

    for number, suggestion in enumerate(suggestions, 1):
        result += f"{number}. {suggestion}\n"

    return result


@mcp.tool()
def generate_tests(code: str) -> str:
    """Generate basic test ideas for the supplied code."""

    if not code.strip():
        return "Please provide some code."

    return (
        "Suggested Test Cases:\n\n"
        "1. Test normal input.\n"
        "2. Test empty input.\n"
        "3. Test invalid input.\n"
        "4. Test boundary values.\n"
        "5. Test unexpected input types.\n\n"
        "For functions, also test expected return values "
        "and exception handling."
    )


@mcp.tool()
def security_scan(code: str) -> str:
    """Scan source code for basic security risks."""

    if not code.strip():
        return "Please provide some code."

    risks = []

    dangerous_patterns = {
        "eval(": "eval() can execute arbitrary Python code.",
        "exec(": "exec() can execute dynamically supplied code.",
        "os.system(": "os.system() can be dangerous with user-controlled input.",
        "subprocess.call(": "Check subprocess arguments for command injection.",
        "password": "Possible hardcoded password or credential.",
        "api_key": "Possible hardcoded API key.",
        "secret": "Possible hardcoded secret.",
    }

    for pattern, message in dangerous_patterns.items():
        if pattern.lower() in code.lower():
            risks.append(message)

    if not risks:
        return (
            "Security Scan Result:\n\n"
            "No obvious basic security risks were detected."
        )

    result = "Security Risks Detected:\n\n"

    for number, risk in enumerate(risks, 1):
        result += f"{number}. {risk}\n"

    return result


@mcp.tool()
def generate_docs(code: str) -> str:
    """Generate basic documentation suggestions for code."""

    if not code.strip():
        return "Please provide some code."

    return (
        "Documentation Template:\n\n"
        "## Description\n"
        "Describe what this code does.\n\n"
        "## Parameters\n"
        "Document the inputs and their expected types.\n\n"
        "## Returns\n"
        "Describe the returned value.\n\n"
        "## Exceptions\n"
        "Document possible errors or exceptions.\n\n"
        "## Example\n"
        "Provide an example showing how to use the code."
    )


if __name__ == "__main__":
    mcp.run()