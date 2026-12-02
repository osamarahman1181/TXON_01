# TXON_01 — AI Text Summarizer API

**TXON AI Engineer Internship • Week 01, Task 01**

A clean, command-line Python application that processes raw user text or local `.txt` documents and leverages an OpenAI-compatible Large Language Model (LLM) API to generate structured summaries with **3 key bullet-point takeaways**.

---

## Key Features

- **Dual Input Modes:** Accepts direct multi-line text pasted in the terminal or reads automatically from local `.txt` files (such as `article.txt`).
- **Role-Based Prompt Engineering:** Uses dedicated `system` and `user` prompts with low temperature (`0.3`) to enforce factual accuracy and a consistent 2-sentence overview plus 3-bullet format.
- **Automated File Output:** Displays the formatted summary in the terminal and exports it cleanly to `summary_output.txt`.
- **Secure Credential Handling:** Loads API keys via environment variables (`python-dotenv`) and excludes sensitive credentials from version control using `.gitignore`.

---

## Tech Stack

- **Language:** Python 3.10+
- **AI SDK:** `openai` (configured for OpenAI-compatible inference endpoints)
- **Environment Management:** `python-dotenv`
- **File Handling:** Native Python File I/O (`utf-8`)

---

## Project Structure

```text
TXON_01/
├── summarizer.py       # Main Python application and API integration logic
├── article.txt         # Sample input document for summarization
├── summary_output.txt  # Auto-generated output file containing the summary
├── .gitignore          # Excludes .env and virtual environment from Git
└── README.md           # Project documentation and setup instructions
```
