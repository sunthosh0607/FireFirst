# FireFirst – Multi-Agent AI Workflow Automation System

## 1. Project Overview

FireFirst is a role-based Multi-Agent AI Workflow Automation System developed using Python and Ollama. It automates research, analysis, verification, and report generation through multiple specialized AI agents.

## 2. Problem Statement

Manual research and report preparation require significant time and effort. Information may also contain unsupported claims or missing details.

FireFirst aims to simplify this process by dividing the workflow into specialized agent responsibilities.

## 3. Project Objectives

- Automate topic-based research.
- Analyze collected information.
- Verify claims against the supplied research.
- Generate structured HTML reports.
- Maintain workflow history and execution logs.
- Track agent execution time.

## 4. Technologies Used

- Python – Core programming language.
- Ollama – Local Large Language Model runtime.
- Qwen 2.5 1.5B – AI model.
- DDGS – Web search integration.
- HTML and CSS – Report presentation.
- JSON – Workflow history storage.
- Git and GitHub – Version control.

## 5. System Architecture

The system contains five specialized agents:

1. Manager Agent – Coordinates the complete workflow.
2. Research Agent – Collects topic-related web information.
3. Analysis Agent – Analyzes research findings.
4. Verification Agent – Checks analysis against the supplied research.
5. Report Agent – Generates the final HTML report.

## 6. Working Process

1. User enters a research topic.
2. Manager Agent receives the request.
3. Research Agent collects information.
4. Analysis Agent processes the findings.
5. Verification Agent reviews the analysis.
6. Report Agent generates the final report.
7. Report is saved as an HTML file.
8. Workflow details are stored in history and logs.

## 7. Main Features

- Multi-agent workflow coordination.
- AI-powered research and analysis.
- Research-based verification.
- Automatic HTML report generation.
- Report history management.
- Delete previous reports.
- Workflow execution history.
- Workflow statistics.
- Agent execution time tracking.
- Error handling and logging.

## 8. Project Limitations

- Research depends on external web search availability.
- AI-generated content may contain errors.
- Verification is based on the supplied research and does not independently establish factual accuracy.
- The current implementation uses a single local AI model for different agent roles.

## 9. Future Enhancements

- Improve web research reliability.
- Develop a graphical user interface.
- Add database-based workflow storage.
- Improve agent output quality.
- Introduce more advanced agent coordination.

## 10. Conclusion

FireFirst demonstrates how specialized AI agents can work together to automate a research and report-generation workflow. It combines local LLM integration, web research, analysis, verification, and automated reporting in a Python-based application.