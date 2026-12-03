import argparse
import csv
from pathlib import Path

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def label_sentiment(score):
    if score >= 0.05:
        return "positive"
    if score <= -0.05:
        return "negative"
    return "neutral"


def analyze_comment(analyzer, comment):
    score = analyzer.polarity_scores(comment)["compound"]
    return label_sentiment(score), score


def analyze_csv(analyzer, file_path):
    with Path(file_path).open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or "comment" not in reader.fieldnames:
            raise ValueError('CSV must have a column named "comment".')

        for row in reader:
            comment = (row.get("comment") or "").strip()
            if comment:
                sentiment, score = analyze_comment(analyzer, comment)
                print(f"{sentiment:8} score={score: .3f}  {comment}")


def interactive_mode(analyzer):
    print("Enter a comment to analyze. Press Enter on a blank line to quit.")

    while True:
        comment = input("> ").strip()
        if not comment:
            break

        sentiment, score = analyze_comment(analyzer, comment)
        print(f"{sentiment} (score: {score:.3f})")


def main():
    parser = argparse.ArgumentParser(
        description="Analyze sentiment in comments containing text and emoji."
    )
    parser.add_argument(
        "csv_file",
        nargs="?",
        help='Optional CSV file with a column named "comment".',
    )
    args = parser.parse_args()

    analyzer = SentimentIntensityAnalyzer()

    try:
        if args.csv_file:
            analyze_csv(analyzer, args.csv_file)
        else:
            interactive_mode(analyzer)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()