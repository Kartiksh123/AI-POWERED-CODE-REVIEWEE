# AI Powered Code Reviewer

![Python](https://img.shields.io/badge/Python-3.10+-blue)  
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)   
![Google Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success)

## 🌐 Live Demo

👉 **Try the application here:** https://ai-powered-code-reviewee.streamlit.app/

**AI Powered Code Reviewer** is a Streamlit-based application that leverages **Google Gemini** to automatically review source code and software projects. It provides actionable insights on security, performance, maintainability, readability, and best practices through an interactive dashboard, conversational assistant, and downloadable HTML reports.

## 📚 Table of Contents

- [Features](#features)
- [Screenshots](#-screenshots)
- [Supported Inputs](#supported-inputs)
- [What the Reviewer Checks](#what-the-reviewer-checks)
- [Tech Stack](#tech-stack)
- [Installation](#quickstart--development--local-run)
- [Configuration](#configuration--api-keys)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)

  ## 🚀 Project Highlights

- 🤖 AI-powered code review using Google Gemini
- 📁 Analyze source files, ZIP projects, and GitHub repositories
- 📊 Interactive dashboard with quality metrics and visualizations
- 💬 Chat with your uploaded code using AI
- 📄 Download detailed HTML review reports
- 🎯 Supports multiple programming languages


## 📸 Screenshots

<p align="center">
  <img src="assets/home.png" width="48%">
  <img src="assets/dashboard.png" width="48%">
</p>

<p align="center">
  <img src="assets/analysis.png" width="48%">
  <img src="assets/recommendations.png" width="48%">
</p>

<p align="center">
  <img src="assets/chat.png" width="48%">
  <img src="assets/report.png" width="48%">
</p>
---

## Features

- Review single source files, pasted code, ZIP projects, and GitHub repositories.
- Powered by **Google Gemini** for deep code analysis and natural-language explanations.
- Interactive dashboard with overall score, radar chart, and per-category metrics.
- Detailed HTML report with strengths, weaknesses, recommendations, and a summary.
- Chat with your reviewed code: ask questions and get context-aware answers about the codebase.
- Export downloadable HTML reports.

---

## Supported Inputs

- Single source files (Python, C/C++, Java, JavaScript, TypeScript, Go, C#)
- Paste-in code via the UI
- ZIP archives containing full projects
- Public GitHub repository URLs

---

## What the Reviewer Checks

The reviewer analyzes and reports on multiple categories, producing a numeric score and commentary for each:

- Security vulnerabilities and insecure patterns
- Performance bottlenecks and inefficient constructs
- Code smells and anti-patterns
- Maintainability and modularity
- Readability and naming conventions
- Documentation and comment quality
- Complexity (cyclomatic complexity and code structure)
- Best practices and idiomatic usage
- Overall code score (aggregated)

---

## Tech Stack

- Python
- Streamlit (UI)
- Plotly (visualizations)
- Google Gemini API (AI model, configure your credentials in `reviewer/`)
- GitPython (optional — for cloning repositories)
- HTML/CSS for report generation

---

## Quickstart — Development / Local Run

1. Clone the repository and change into the project directory:

   ```bash
   git clone <this-repo-url>
   cd "D:\\Portfolio\\AI Code Reviewer"
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .\\.venv\\Scripts\\activate
   ```

3. Install dependencies. If a `requirements.txt` exists, run:

   ```bash
   pip install -r requirements.txt
   ```

   Otherwise, install minimum dependencies:

   ```bash
   pip install streamlit plotly
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL displayed by Streamlit (typically http://localhost:8501).

---

## Configuration & API Keys

- The AI integration is implemented inside the `reviewer/` package. Configure API keys or SDK credentials there.
- For Google credentials or environment variables, set them before launching Streamlit. Example (PowerShell):

  ```powershell
  $env:GOOGLE_API_KEY = "your-api-key"
  streamlit run app.py
  ```

---

## Report and Assets

- Generated HTML reports are saved by the `reviewer` package. The Streamlit UI offers a download button for reports.
- To add preview screenshots to this README, place images under `assets/` and reference them in the Preview section above.

---

## Future Improvements

Planned enhancements and ideas:

- Multi-file and cross-file dependency analysis
- CI/CD integration and automated PR comments
- Pull Request review mode (GitHub App or GitHub Actions)
- PDF report export in addition to HTML
- Custom review rules and configuration
- Support for multiple AI backends and model selection

---

This repository contains the Streamlit frontend and helper modules used to run the reviewer locally.

---

## Troubleshooting

- If Streamlit throws an error when starting, check your Python version and that required packages are installed.
- If the AI reviewer fails when generating reviews, check the `reviewer/` module configuration and any required environment variables or API credentials.
- If you see UI layout issues, try updating Streamlit to the latest stable release.

---

## Contributing

Contributions are welcome. Suggested workflow:

1. Fork the repository.
2. Create a feature branch (e.g., `fix/readme` or `feature/new-model`).
3. Make changes, run the app locally and verify behavior.
4. Open a pull request describing the change and why it's needed.

---

## Contact

For questions or help running the project, open an issue or contact the maintainer.
