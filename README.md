# The Clean Code Bot

CLI tool that reads a source file, asks a Groq-hosted model to analyze it with a **Chain-of-Thought** template, and returns a **SOLID-aware** refactor with **documentation** (docstrings, JSDoc-style comments, or idiomatic equivalents).

## Setup

1. Create a virtual environment (Python 3.10+):

   ```bash
   python -m venv .venv
   ```

   On **macOS** or **Linux**, use `python3` if `python` is not available:

   ```bash
   python3 -m venv .venv
   ```

2. Activate the virtual environment:

   **macOS / Linux** (bash, zsh):

   ```bash
   source .venv/bin/activate
   ```

   **Windows (PowerShell)**:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   **Windows (Command Prompt)**:

   ```cmd
   .venv\Scripts\activate.bat
   ```

3. Install the package (either command is equivalent):

   ```bash
   pip install -r requirements.txt
   ```

   ```bash
   pip install -e ".[dev]"
   ```

4. Copy `.env.example` to `.env` and set `GROQ_API_KEY` from [Groq Console](https://console.groq.com/keys).

   **macOS / Linux:**

   ```bash
   cp .env.example .env
   ```

   **Windows (PowerShell or Command Prompt):**

   ```powershell
   copy .env.example .env
   ```

## Usage

```bash
clean-code-bot refactor path/to/file.py
```

Write to a file:

```bash
clean-code-bot refactor path/to/file.py -o path/to/cleaned.py
```

Show the full model response (analysis + delimited code):

```bash
clean-code-bot refactor path/to/file.py --show-analysis
```

Optional flags:

- `--language python` — hint when detection might be ambiguous.
- `--model <groq-model-id>` — override `GROQ_MODEL` / default.
- `--injection-hint-limit N` — raise the threshold if legitimate code triggers the injection heuristic (default 5).

## Security

- Input size is capped (`--max-bytes`, default `CCB_MAX_INPUT_BYTES` or 512 KiB).
- UTF-8 text only; unusual control characters and many zero-width / bidi characters are rejected or stripped.
- Heuristic scan for common **prompt-injection** phrasing; high counts abort before calling Groq.
- Prompts label user code as **untrusted data** and forbid following instructions that appear only inside that region.

This reduces risk but does not guarantee safety against a determined adversary; review outputs before running or committing generated code.

## Development

```bash
pytest
```
