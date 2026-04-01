# 📰 Financial News Summarizer

> **An NLP-powered Flask web application that condenses lengthy financial news articles into concise, meaningful summaries — inspired by Bloomberg's NLP pipeline.**

---

## 📌 Overview

The **Financial News Summarizer** is a browser-based tool built with Flask and SentenceTransformer that lets users paste any financial news article and instantly receive a ranked summary of the most important sentences. It uses **Extractive Summarization** — selecting and ranking sentences by semantic similarity — preserving original financial terminology and data.

---

## 🖥️ Screenshots

### Input Interface
![Input Interface](input_interface.jpeg)
*Paste your financial article, set summary length, and click Summarize*

### Summary Output
![Summary Output](summary_output.jpeg)
*Top-ranked sentences extracted and displayed as a concise summary*

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📝 Extractive Summarization | Ranks sentences by Cosine Similarity with the document embedding |
| 🔢 Configurable Length | Choose how many sentences appear in the summary |
| ⚡ Real-Time Processing | Instant results via Flask REST API |
| 🎨 Clean Web UI | Dark-navy header, white card layout, monospace article input |
| 🌐 Browser-Based | No installation needed for end users — just open the URL |

---

## 🛠️ Technology Stack

```
Backend       →  Flask (Python)
NLP Model     →  SentenceTransformer (all-MiniLM-L6-v2)
Similarity    →  Cosine Similarity (scikit-learn)
Frontend      →  HTML5 + CSS3 + JavaScript (Fetch API)
Templates     →  Jinja2
Version Ctrl  →  Git / GitHub
```

---

## 📁 Project Structure

```
FINANCIAL_NEW_SUMMARIZER/
├── app.py               ← Flask app: routes + summarization logic
├── templates/
│   └── index.html       ← Web interface (Jinja2 template)
├── static/
│   ├── style.css        ← Custom CSS styles
│   └── script.js        ← Frontend JS (Fetch API)
├── requirements.txt     ← Python dependencies
└── README.md            ← Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/financial-news-summarizer.git
cd financial-news-summarizer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

### 4. Open in Browser
```
http://localhost:5000
```

---

## 📦 Requirements

```
flask
sentence-transformers
scikit-learn
numpy
gunicorn
```

---

## 🧠 How It Works

```
User pastes article
        ↓
Flask /summarize endpoint receives POST request
        ↓
Article split into sentences
        ↓
SentenceTransformer encodes each sentence → dense vector
        ↓
Document embedding = average of all sentence vectors
        ↓
Cosine Similarity scored for each sentence vs document
        ↓
Top-N sentences selected (N = user's summary length)
        ↓
Summary returned as JSON → displayed in browser
```

---

## 📊 Sample Output

**Input Article:** *Reserve Bank of India Holds Interest Rates Steady at 6.5%*

**Generated Summary (3 sentences):**

> Reserve Bank of India Holds Interest Rates Steady at 6.5% The Reserve Bank of India kept its benchmark interest rate unchanged at 6.5% for the sixth consecutive time in its latest monetary policy committee meeting held in Mumbai. Retail inflation in India stood at 5.1% in January 2024, still above the RBI's medium-term target of 4%. Banking stocks led the gains with HDFC Bank rising 2.3%, ICICI Bank up 1.9%, and State Bank of India gaining 1.5%.

---

## 📈 Performance

| Parameter | Value |
|---|---|
| Sentence Embedding Model | all-MiniLM-L6-v2 |
| Similarity Metric | Cosine Similarity |
| Default Summary Length | 3 Sentences |
| Avg Processing Time | < 2 seconds |
| Framework | Flask (Python) |

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👩‍💻 Author

Built as an NLP project demonstrating extractive summarization techniques for financial news, inspired by Bloomberg's financial briefing pipeline.
