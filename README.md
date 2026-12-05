# python-ai-tools

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

A small Python toolkit for AI work — simple, readable utilities you can run and extend.

## Tools included

### 1. Text summariser demo (`summarizer.py`)

An extractive summariser that picks the most important sentences from a block of text by scoring word frequency. No external packages needed.

```bash
python summarizer.py
```

Paste or type text, then enter how many sentences you want in the summary.

### 2. Prompt template helper (`prompt_helper.py`)

Builds clean, reusable prompts for AI models from templates. Includes ready-made templates for summarising, explaining, rewriting and brainstorming, plus a function to fill your own template.

```bash
python prompt_helper.py
```

## How to run

Requires Python 3.10 or newer.

```bash
git clone https://github.com/shabdvyas/python-ai-tools.git
cd python-ai-tools
python summarizer.py
python prompt_helper.py
```

## Project structure

```text
python-ai-tools/
  summarizer.py     # extractive text summariser demo
  prompt_helper.py  # prompt template helper
  README.md         # this file
```

## Author

Shabd Vyas — Junior AI Engineer
- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
