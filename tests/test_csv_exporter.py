import csv

from review_intelligence.models.review import Review
from review_intelligence.persistence.csv_exporter import (
    export_reviews_to_csv,
)
from copy import deepcopy


def test_export_reviews_to_csv(tmp_path):
    reviews: list[Review] = [
        {
            "review_id": "R001",
            "source": "demo",
            "product_id": "P001",
            "review_date": "2027-01-02",
            "rating": 5,
            "text": "Great book!",
            "cleaned_text": "Great book!",
        }
    ]

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    assert file_path.exists()

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["review_id"] == "R001"
    assert rows[0]["rating"] == "5"
    assert rows[0]["text"] == "Great book!"
    assert rows[0]["source"] == "demo"


def test_export_reviews_with_missing_optional_fields(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Good book.",
            "rating": 4,
        }
    ]

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["text"] == "Good book."
    assert rows[0]["rating"] == "4"

    assert rows[0]["review_id"] == ""
    assert rows[0]["source"] == ""
    assert rows[0]["product_id"] == ""
    assert rows[0]["review_date"] == ""
    assert rows[0]["cleaned_text"] == ""


def test_export_csv_column_order(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        assert reader.fieldnames == [
            "review_id",
            "source",
            "product_id",
            "review_date",
            "rating",
            "text",
            "cleaned_text",
        ]

def test_export_empty_reviews(tmp_path):
    reviews: list[Review] = []

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    assert file_path.exists()

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert reader.fieldnames is not None
    assert rows == []


def test_export_unicode_reviews(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Großartig! Très bien. بہترین کتاب 📚",
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert rows[0]["text"] == reviews[0]["text"]

def test_export_reviews_with_special_characters(tmp_path):
    reviews: list[Review] = [
        {
            "text": 'Great story, excellent characters.\nI said "Amazing!"',
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["text"] == reviews[0]["text"]
    assert rows[0]["rating"] == "5"

def test_export_does_not_modify_reviews(tmp_path):
    reviews: list[Review] = [
        {
            "review_id": "R001",
            "text": "Great book!",
            "rating": 5,
        },
        {
            "text": "Average book.",
            "rating": 3,
        },
    ]

    original_reviews = deepcopy(reviews)

    file_path = tmp_path / "reviews.csv"

    export_reviews_to_csv(reviews, file_path)

    assert reviews == original_reviews