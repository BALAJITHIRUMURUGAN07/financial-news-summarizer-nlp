from flask import Flask, render_template, request
import heapq
import re
from collections import Counter

app = Flask(__name__)

STOP_WORDS = {
    'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from', 'has',
    'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the', 'to', 'was',
    'were', 'will', 'with', 'this', 'these', 'those', 'their', 'or', 'but',
    'not', 'also', 'such', 'have', 'had', 'which', 'can', 'may', 'over',
    'out', 'up', 'about', 'after', 'before', 'between', 'other', 'than',
    'more', 'most', 'some', 'any', 'new', 'one', 'two', 'first', 'last'
}


def clean_text(text: str) -> str:
    text = text.replace('\n', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def split_into_sentences(text: str) -> list[str]:
    sentence_endings = re.compile(r'(?<=[.!?])\s+')
    sentences = sentence_endings.split(text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def tokenize(text: str) -> list[str]:
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    tokens = [token for token in text.split() if token and token not in STOP_WORDS]
    return tokens


def build_frequency_table(text: str) -> Counter[str]:
    tokens = tokenize(text)
    frequency = Counter(tokens)
    if not frequency:
        return frequency
    max_count = max(frequency.values())
    for word in frequency:
        frequency[word] /= max_count
    return frequency


def score_sentences(sentences: list[str], frequency: Counter[str]) -> dict[str, float]:
    sentence_scores: dict[str, float] = {}
    for sentence in sentences:
        tokens = tokenize(sentence)
        if not tokens:
            continue
        score = sum(frequency.get(token, 0.0) for token in tokens)
        sentence_scores[sentence] = score / len(tokens)
    return sentence_scores


def summarize_text(text: str, num_sentences: int = 3) -> str:
    cleaned = clean_text(text)
    sentences = split_into_sentences(cleaned)
    if len(sentences) <= num_sentences:
        return cleaned

    frequency_table = build_frequency_table(cleaned)
    sentence_scores = score_sentences(sentences, frequency_table)
    if not sentence_scores:
        return 'Unable to summarize the provided text. Try a longer article or more descriptive input.'

    top_sentences = set(heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get))
    summary = [sentence for sentence in sentences if sentence in top_sentences]
    return ' '.join(summary)


@app.route('/', methods=['GET', 'POST'])
def index():
    summary = None
    article = ''
    sentence_count = 3

    if request.method == 'POST':
        article = request.form.get('article', '').strip()
        sentence_count_text = request.form.get('sentence_count', '3')
        try:
            sentence_count = max(1, min(int(sentence_count_text), 6))
        except ValueError:
            sentence_count = 3

        if article:
            summary = summarize_text(article, sentence_count)

    return render_template(
        'index.html',
        article=article,
        summary=summary,
        sentence_count=sentence_count
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
