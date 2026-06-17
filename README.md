# Software Architecture Analysis Agent

An Agentic AI system that performs architecture reviews on software repositories.

Instead of generating documentation, the system analyzes repository structure, modules, symbols, and dependencies to produce an Architecture Review Report containing findings, risks, and recommendations.

The project was built as a practical continuation of an Agent Evolution learning journey, applying planning, execution, reflection, and replanning techniques to a real software engineering problem.

---

## Features

* Repository structure analysis
* Symbol extraction (classes and functions)
* Dependency analysis
* Agent-based investigation workflow
* Reflection and replanning loop
* Automated architecture review report generation

The generated report includes:

* Architecture Style
* Technology Stack
* Major Modules
* Dependency Relationships
* Findings
* Risks
* Recommendations

---

## Architecture

```text
User Repository
        │
        ▼
Repository Scanner
        │
        ▼
Planner
        │
        ▼
Executor
        │
        ▼
Evidence Collection
        │
        ▼
Reflector
        │
        ▼
Replanner
        │
        ▼
Report Generator
        │
        ▼
Architecture Review Report
```

---

## Project Structure

```text
software-architecture-analysis-agent/

├── src/
│
├── agents/
│   ├── planner/
│   ├── executor/
│   ├── reflector/
│   └── replanner/
│
├── tools/
│   ├── repository_scanner.py
│   ├── file_reader.py
│   ├── symbol_search.py
│   └── dependency_analyzer.py
│
├── state/
│   └── architecture_review_state.py
│
├── orchestration/
│   └── workflow.py
│
├── report/
│   ├── prompts.py
│   └── report_generator.py
│
├── llm/
│   └── openai_client.py
│
├── config/
│   └── settings.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Agent Workflow

### Planner

Creates an investigation plan for the repository.

Example tasks:

* Analyze repository structure
* Identify major modules
* Analyze dependency relationships
* Assess maintainability concerns

### Executor

Executes investigation tasks using repository analysis tools.

Available tools:

* Repository Scanner
* File Reader
* Symbol Search
* Dependency Analyzer

### Reflector

Reviews collected evidence and determines whether additional investigation is required.

### Replanner

Generates follow-up investigation tasks when evidence is insufficient.

### Report Generator

Produces a final Architecture Review Report based on the collected evidence.

---

## Analysis Tools

### Repository Scanner

Collects:

* Directory structure
* File structure
* File extension statistics

### File Reader

Reads repository files safely for further analysis.

### Symbol Search

Extracts:

* Classes
* Functions
* Async Functions

### Dependency Analyzer

Extracts:

* Internal imports
* External imports
* Module dependency relationships

---

## State Management

The workflow is driven by a centralized state object.

### ArchitectureReviewState

Stores:

* Repository path
* Repository structure
* Symbols
* Dependencies
* Investigation plan
* Completed tasks
* Findings
* Risks
* Recommendations
* Reflection notes
* Final report

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd software-architecture-analysis-agent
```

### Create Virtual Environment

```bash
uv venv
source .venv/bin/activate
```

### Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

## Usage

Update `main.py` with the repository path:

```python
state = workflow.run(
    "/path/to/repository"
)
```

Run:

```bash
python main.py
```

---

## Example Output

```text
Architecture Style

Technology Stack

Major Modules

Dependency Relationships

Findings

Risks

Recommendations
```

---

## Current Scope (V1)

Implemented:

* Repository structure analysis
* Symbol extraction
* Dependency analysis
* Planning
* Execution
* Reflection
* Replanning
* Architecture report generation

Not implemented:

* AST-based architecture analysis
* Call graph generation
* Language server integration
* Runtime analysis
* Architectural diagrams
* Advanced static analysis

---

## Future Improvements

* Circular dependency detection
* Dependency graph generation
* Architectural smell detection
* Layer violation detection
* Coupling analysis
* Deterministic finding generation
* Enhanced architecture pattern detection

---

## Motivation

This project was built to explore how Agentic AI techniques can be applied to real software engineering workflows.

The goal is not code generation or documentation generation, but architectural understanding, evaluation, and review of real-world repositories.
