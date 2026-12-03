# Text and Emoji Sentiment Analysis

A small Python project that classifies comments as **positive**, **negative**, or **neutral** using VADER sentiment analysis. VADER recognizes many common English words and emojis.

## Run locally

Requires Python 3.8 or newer.

```bash
cd sentiment_analysis
python -m pip install -r requirements.txt
python main.py
```

Type a comment at the prompt. Press Enter on an empty line to exit.

## Analyze a CSV file

The CSV needs a header named `comment`. A sample file is included.

```bash
python main.py sample_comments.csv
```

## Run online

You can also run the project in Google Colab:

1. Open [colab.new](https://colab.new).
2. Run `!pip install vaderSentiment` in a cell.
3. Paste the code from `main.py` into another cell and run it.

## Note

VADER is primarily intended for English text. It may not accurately classify Tamil or other non-English comments, even if emojis are present.