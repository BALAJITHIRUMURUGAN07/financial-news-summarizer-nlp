# Financial News Summarizer

A small Flask web app that generates extractive summaries from financial news text.

## Run locally

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the app:

```bash
python app.py
```

5. Open in your browser:

http://127.0.0.1:5000

## How it works

- Paste a financial article or briefing into the text box.
- Choose the number of summary sentences.
- The app uses a simple extractive algorithm to rank sentences by keyword frequency and return the top-ranked summary.
