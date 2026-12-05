"""Extractive text summariser demo.

Scores sentences by word frequency and returns the top sentences
in their original order. No external packages needed.

Run: python summarizer.py
"""

import re
from collections import Counter

STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else", "when",
    "at", "by", "for", "with", "about", "into", "through", "after", "over",
    "between", "out", "against", "during", "without", "before", "under",
    "around", "among", "is", "am", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "shall",
    "should", "can", "could", "may", "might", "must", "i", "you", "he", "she",
    "it", "we", "they", "this", "that", "these", "those", "of", "to", "in",
    "on", "as", "so", "than", "too", "very",
}


def split_sentences(text):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if s.strip()]


def summarise(text, num_sentences=2):
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return " ".join(sentences)
    words = re.findall(r"[a-zA-Z]+", text.lower())
    frequencies = Counter(w for w in words if w not in STOP_WORDS)
    if not frequencies:
        return " ".join(sentences[:num_sentences])
    max_freq = max(frequencies.values())
    scores = {}
    for index, sentence in enumerate(sentences):
        sentence_words = re.findall(r"[a-zA-Z]+", sentence.lower())
        score = sum(frequencies.get(w, 0) / max_freq for w in sentence_words if w not in STOP_WORDS)
        scores[index] = score / max(len(sentence_words), 1)
    top = sorted(scores, key=scores.get, reverse=True)[:num_sentences]
    return " ".join(sentences[i] for i in sorted(top))


def main():
    print("Text Summariser Demo — by Shabd Vyas, AI Engineer")
    print("Paste your text (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if not line.strip() and lines:
            break
        lines.append(line)
    text = " ".join(lines)
    if not text.strip():
        print("No text provided.")
        return
    try:
        count = int(input("How many sentences in the summary? [2]: ") or "2")
    except ValueError:
        count = 2
    print("\nSummary:")
    print(summarise(text, count))


if __name__ == "__main__":
    main()
