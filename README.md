# Week 1: Gemini Study Assistant (Terminal Chatbot)

A beginner-friendly Python terminal chatbot built using the official Google GenAI SDK (`google-genai`) as part of the **SkillMe Generative AI Engineering Internship (Week 1 – Your First LLM API Call)**.

## Features
- Connects to Google's **Gemini API** (`gemini-3.1-flash-lite` free tier) using the `google-genai` Python SDK.
- Uses a fixed **study assistant system instruction** for clear, student-friendly answers.
- **Subject Selector (Stretch Goal):** Choose **Python**, **DBMS**, **Artificial Intelligence**, or **General** at startup to keep responses focused.
- Continuous terminal conversation loop with clean exit on `quit`.
- Graceful error handling for invalid API keys, quota/rate limits, and network/timeout issues.
- Secure API key management using `.env` and `python-dotenv`.

## Tech Stack
- Python 3.10+
- `google-genai` (Official Google GenAI Python SDK)
- `python-dotenv`

## Project Structure
```text
Week1_LLM_API/
├── main.py
├── .env              # Local only (ignored by Git)
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd Week1_LLM_API
   ```

2. **Create and activate a virtual environment (Windows PowerShell):**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Gemini API Key:**
   - Get a free-tier API key from [Google AI Studio](https://aistudio.google.com/api-keys).
   - Create a `.env` file in the project root:
     ```env
     GEMINI_API_KEY=your_api_key_here
     ```
   - **Never** commit `.env` or share your API key publicly. If a key is ever exposed, revoke/delete it immediately in Google AI Studio and generate a new one.

## Usage
Run the chatbot:
```bash
python main.py
```

### Sample Output
```text
=== SkillMe Week 1: Gemini Study Assistant ===
Select a study subject (or press Enter for General):
1. Python
2. DBMS
3. Artificial Intelligence
4. General (All subjects)
Enter choice (1-4): 1
Subject set to: Python

Type your question below, or type 'quit' to exit.

You: What is a Python list in one sentence?

Gemini: A Python list is a built-in, mutable, and ordered collection that can store multiple items of any data type within square brackets.

You: quit
Chatbot closed. Goodbye!
```

## Screenshots
<img width="1917" height="930" alt="image" src="https://github.com/user-attachments/assets/da7ea72b-47b5-4b70-a2a7-169f9fe3fee0" />

<img width="1628" height="897" alt="image" src="https://github.com/user-attachments/assets/48724ee9-3ced-41ac-9c46-21792a4ff700" />


## Author
**Badimala Guru Charan**  
B.E. Electronics and Communication Engineering, Saveetha Engineering College  
SkillMe Generative AI Engineering Intern
