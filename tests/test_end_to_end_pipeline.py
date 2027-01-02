import csv
import json
from pathlib import Path

from review_intelligence.extraction.html_parser import extract_reviews
from review_intelligence.preprocessing.pipeline import preprocess_reviews
from review_intelligence.persistence.csv_exporter import export_reviews_to_csv
from review_intelligence.persistence.json_exporter import export_reviews_to_json


def test_end_to_end_pipeline(tmp_path):
    fixture_path = (
        Path(__file__).parent / "fixtures" / "sample_reviews.html"
    )

    html = fixture_path.read_text(encoding="utf-8")

    reviews = extract_reviews(
        html=html,
        source="sample_html",
    )

    assert len(reviews) == 3

    result = preprocess_reviews(reviews)

    processed_reviews = result["reviews"]
    report = result["report"]

    assert len(processed_reviews) == 3
    assert report["input_count"] == 3
    assert report["output_count"] == 3
    assert report["identity_duplicates_removed"] == 0
    assert report["content_duplicate_groups"] == 0

    assert processed_reviews[0]["text"] == "Excellent storyline."
    assert processed_reviews[0]["cleaned_text"] == "Excellent storyline."
    assert processed_reviews[0]["rating"] == 5
    assert processed_reviews[0]["source"] == "sample_html"

    csv_path = tmp_path / "reviews.csv"
    json_path = tmp_path / "reviews.json"

    export_reviews_to_csv(processed_reviews, csv_path)
    export_reviews_to_json(processed_reviews, json_path)

    assert csv_path.exists()
    assert json_path.exists()

    with csv_path.open("r", encoding="utf-8", newline="") as file:
        csv_rows = list(csv.DictReader(file))

    assert len(csv_rows) == 3
    assert csv_rows[0]["rating"] == "5"
    assert csv_rows[0]["cleaned_text"] == "Excellent storyline."

    with json_path.open("r", encoding="utf-8") as file:
        json_data = json.load(file)

    assert json_data == processed_reviews