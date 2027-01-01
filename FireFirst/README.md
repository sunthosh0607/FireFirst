# FireFirst – Multi-Agent AI Workflow Automation System

An AI-powered workflow automation system that coordinates multiple specialized agents to perform research, analysis, verification, and automated report generation.

## Project Overview

FireFirst uses Python and a locally running Qwen model through Ollama to coordinate different AI agent roles.

## Architecture

- **Manager Agent:** Coordinates all agents.
- **Research Agent:** Collects web-based information.
- **Analysis Agent:** Analyzes collected findings.
- **Verification Agent:** Reviews analysis against research.
- **Report Agent:** Generates professional HTML reports.

## Technologies

- Python
- Ollama
- Qwen 2.5 1.5B
- DDGS
- HTML
- CSS
- JSON
- Git & GitHub

## Features

- Automated multi-agent workflow
- Web research integration
- AI-powered analysis
- Research-based verification
- Automatic HTML report generation
- Report history management
- Workflow logging and statistics
- Agent execution time tracking
- Basic error handling

## How to Run

1. Install Python.
2. Install Ollama.
3. Download the model:

   `ollama pull qwen2.5:1.5b`

4. Install dependencies:

   `python -m pip install ollama ddgs`

5. Run the application:

   `python main.py`

## Project Structure

```text
FireFirst/
├── main.py
├── manager_agent.py
├── research_agent.py
├── analysis_agent.py
├── verification_agent.py
├── report_agent.py
├── logger.py
├── history_manager.py
├── reports/
├── logs/
├── PROJECT_DOCUMENTATION.md
└── README.md
```

## Limitations

- Web research depends on external search availability.
- AI-generated outputs require human review.
- Verification does not independently prove factual accuracy.

## Future Scope

- Graphical user interface
- Database integration
- Improved web research reliability
- Advanced agent coordination

## Author

Developed as an AI-based academic project.