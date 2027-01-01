CodeSage-AI 🔍

An AI-powered Python Security and Code Analyzer

CodeSage-AI is a beginner-friendly Python project that scans Python source code, detects common security problems, calculates a security risk score, and provides simple AI-powered explanations using a locally running Ollama model.

🚀 Features

- Security Scanning: Detects possible hardcoded passwords and API keys.
- Dangerous Function Detection: Identifies the use of "eval()" and "exec()".
- Risk Scoring: Calculates a security risk score from 0 to 100.
- Severity Classification: Displays HIGH, LOW, and ERROR findings.
- Code Analysis: Counts functions and estimates code complexity.
- Duplicate Line Detection: Identifies repeated non-empty code lines.
- AI Explanations: Uses Ollama to explain security warnings in simple English.
- Actionable Suggestions: Provides suggestions to help fix detected problems.

🛠️ Technologies Used

- Python
- Python AST Module
- Regular Expressions (Regex)
- Ollama
- Llama 3.2 (1B model)

📁 Project Structure

CodeSage-AI/
│
├── main.py
├── scanner.py
├── ai_explainer.py
├── sample.py
├── screenshots/
│   └── codesage-output.png
├── LICENSE
├── README.md
└── .gitignore

⚙️ Requirements

- Python 3.10 or later
- Ollama installed on your computer
- Llama 3.2 (1B) model

📥 Installation

1. Clone the repository

git clone https://github.com/Arunkarthik25/CodeSage-AI.git

2. Open the project folder

cd CodeSage-AI

3. Create a virtual environment

python -m venv .venv

4. Activate the virtual environment on Windows

.venv\Scripts\activate

5. Install Ollama

Download Ollama from:

https://ollama.com/

Then run:

ollama run llama3.2:1b

▶️ How to Run

Make sure Ollama is running.

Run the following command in the project folder:

python main.py

When asked for a Python filename, enter:

sample.py

CodeSage-AI will scan the file and display the security report, code analysis, and AI explanations.

📸 Project Output

Here is a screenshot of CodeSage-AI running its security analysis:

"CodeSage-AI Output" (screenshots/codesage-output.png)

📊 Example Analysis

The program displays:

- Total security issues
- High-risk issues
- Low-risk issues
- Syntax errors
- Security risk score
- Risk level
- Number of functions
- Code complexity estimate
- Duplicate lines
- AI-generated explanations

🎯 Project Goal

The goal of CodeSage-AI is to make basic Python code security analysis easier to understand, especially for beginners.

It combines rule-based security checks with local AI explanations to help developers understand potential problems in their code.

⚠️ Limitations

- This tool checks for selected common patterns, not every possible security vulnerability.
- Some findings may be false positives.
- Code complexity is a simple estimate, not a full complexity measurement.
- AI explanations may occasionally be inaccurate.
- This project is an educational tool and is not a replacement for a professional security audit.

🔮 Future Improvements

- Generate downloadable security reports.
- Add more security checks.
- Improve code complexity analysis.
- Add a graphical user interface.
- Improve AI-generated recommendations.

👨‍💻 Author

ARUN KARTHIK.K

GitHub: https://github.com/Arunkarthik25

Project Repository: https://github.com/Arunkarthik25/CodeSage-AI

📄 License

This project is licensed under the MIT License.

Copyright © 2027 Arunkarthik.

See the "LICENSE" file for the complete licence terms.

---

CodeSage-AI – Understand Your Code. Detect Risks. Improve Security.