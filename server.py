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
        "Here is the code you provided:\n\n"
        f"{code}\n\n"
        "This tool received your code successfully. "
        "We can connect it to an AI model later "
        "for a detailed explanation."
    )


if __name__ == "__main__":
    mcp.run()