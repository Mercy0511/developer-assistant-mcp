#  Developer Assistant MCP Server

An AI-powered **Developer Assistant MCP Server** built with Python and the **Model Context Protocol (MCP)**.

This project provides a collection of developer-focused tools that can be connected to MCP-compatible clients and tested using **MCP Inspector**.

The goal is to create a centralized AI developer assistant that helps with code explanation, debugging, security analysis, testing, documentation, optimization, and Git workflows.

---

##  Features

###  AI Code Assistance

* **Explain Code** — Understand what a piece of code does.
* **Find Bugs** — Identify potential bugs and problematic code.
* **Improve Code** — Suggest cleaner and more maintainable implementations.
* **Convert Code** — Convert code between supported programming languages.
* **Explain Errors** — Understand error messages and possible solutions.

###  Debugging

* Detect potential coding issues.
* Analyze error messages.
* Suggest possible fixes.
* Identify common programming mistakes.

###  Security

* Scan code for common security problems.
* Identify potentially unsafe coding practices.
* Provide security improvement suggestions.

### Testing

* Generate unit test ideas.
* Create test cases for functions.
* Suggest edge cases.
* Improve test coverage.

###  Code Analysis

* Count lines of code.
* Count non-empty lines.
* Analyze functions and structures.
* Identify possible performance improvements.
* Provide code quality suggestions.

###  Documentation

* Generate code documentation.
* Generate comments and docstrings.
* Create README content.
* Create developer-friendly explanations.

### Git Assistance

* Analyze Git changes.
* Generate commit messages.
* Review modified code.
* Suggest improvements before committing.

---

## Project Architecture

```text
                    ┌──────────────────────┐
                    │    MCP Inspector     │
                    │       / Client       │
                    └──────────┬───────────┘
                               │
                               │ MCP Protocol
                               ▼
                 ┌───────────────────────────┐
                 │  Developer Assistant MCP  │
                 │          Server           │
                 └─────────────┬─────────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
   Code Analysis          Debugging              Security
        │                      │                      │
        ▼                      ▼                      ▼
   AI Assistance          Testing              Optimization
        │                      │                      │
        └──────────────────────┼──────────────────────┘
                               ▼
                       Developer Output
```

---

##  Technologies Used

* **Python**
* **Model Context Protocol (MCP)**
* **MCP Inspector**
* **OpenAI API**
* **Python dotenv**
* **uv**
* **Git & GitHub**

---

## Project Structure

```text
developer-assistant-mcp/
│
├── .venv/
│
├── server.py
│
├── .env
│
├── .gitignore
│
└── README.md
```

---

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/developer-assistant-mcp.git
```

Move into the project:

```bash
cd developer-assistant-mcp
```

---

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

---

### 3. Install dependencies

```bash
pip install "mcp[cli]" openai python-dotenv uv
```

---

## OpenAI API Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

 **Never commit your API key to GitHub.**

Add this to `.gitignore`:

```text
.env
.venv/
__pycache__/
*.pyc
```

---

##  Running the MCP Server

Start the MCP Inspector:

```bash
mcp dev server.py
```

MCP Inspector will start and allow you to interact with the MCP server through the browser.

---

## Testing with MCP Inspector

The project can be tested directly through MCP Inspector.

### Current Tools

#### 1. `hello_developer`

Returns a welcome message.

Example:

```text
Input:
Rose
```

Output:

```text
Hello Rose! Welcome to the Developer Assistant MCP Server.
```

---

#### 2. `calculate_lines`

Analyzes basic code metrics.

Example:

```python
def add(a, b):
    return a + b
```

Example output:

```text
Total lines: 2
Non-empty lines: 2
Characters: 31
```

---

#### 3. `explain_code`

Accepts source code and provides an explanation.

Example:

```python
for i in range(5):
    print(i)
```

The tool can be extended to use an AI model for detailed explanations.

---

##  Planned AI Features

The project is designed to grow into a complete AI Developer Assistant.

### Phase 1 — Core Tools

* [x] `hello_developer`
* [x] `calculate_lines`
* [x] `explain_code`

### Phase 2 — AI Features

* [ ] `find_bugs`
* [ ] `improve_code`
* [ ] `explain_error`
* [ ] `convert_code`

### Phase 3 — Developer Productivity

* [ ] `generate_tests`
* [ ] `generate_docs`
* [ ] `generate_readme`
* [ ] `generate_commit`

### Phase 4 — Advanced Analysis

* [ ] `security_scan`
* [ ] `optimize_code`
* [ ] `analyze_project`
* [ ] Git integration

### Phase 5 — MCP Features

* [ ] MCP Resources
* [ ] MCP Prompts
* [ ] Project context
* [ ] Repository analysis

---

##  Use Cases

This MCP server can help developers:

* Understand unfamiliar code.
* Debug programming errors.
* Review code quality.
* Find potential security problems.
* Generate tests.
* Improve performance.
* Create documentation.
* Generate Git commit messages.
* Analyze projects.
* Automate repetitive development tasks.

---

##  Example Workflow

```text
Developer
    │
    ▼
MCP Inspector
    │
    ▼
Developer Assistant MCP
    │
    ├── Explain Code
    ├── Find Bugs
    ├── Security Scan
    ├── Generate Tests
    ├── Improve Code
    └── Generate Documentation
    │
    ▼
AI-Powered Developer Feedback
```

---

##  Future Improvements

Future versions may include:

* Multi-language code analysis.
* Full project analysis.
* GitHub repository integration.
* Automated code reviews.
* Security vulnerability detection.
* AI-generated test suites.
* Performance profiling.
* Repository documentation generation.
* MCP resources for project files.
* MCP prompts for common development workflows.

---

##  Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/new-feature
```

3. Make your changes.
4. Commit your changes.

```bash
git add .
git commit -m "Add new developer assistant feature"
```

5. Push the branch.

```bash
git push origin feature/new-feature
```

6. Open a Pull Request.

---

##  License

This project is intended for learning, experimentation, and development purposes.

Add an appropriate open-source license if you plan to distribute the project publicly.

---



## Support

If you find this project useful, consider giving the repository a on GitHub.

Feedback, suggestions, and contributions are welcome!
