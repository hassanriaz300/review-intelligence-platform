import json
from copy import deepcopy

from review_intelligence.models.review import Review
from review_intelligence.persistence.json_exporter import (
    export_reviews_to_json,
)


def test_export_reviews_to_json(tmp_path):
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

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    assert file_path.exists()

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == reviews


def test_export_json_preserves_data_types(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert isinstance(data[0]["rating"], int)
    assert isinstance(data[0]["text"], str)
    assert data[0]["rating"] == 5


def test_export_json_with_missing_optional_fields(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Good book.",
            "rating": 4,
        }
    ]

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == reviews
    assert "review_id" not in data[0]
    assert "source" not in data[0]
    assert "product_id" not in data[0]
    assert "review_date" not in data[0]
    assert "cleaned_text" not in data[0]


def test_export_empty_reviews_to_json(tmp_path):
    reviews: list[Review] = []

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    assert file_path.exists()

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == []


def test_export_unicode_reviews_to_json(tmp_path):
    reviews: list[Review] = [
        {
            "text": "Großartig! Très bien. بہترین کتاب 📚",
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == reviews
    assert reviews[0]["text"] in file_path.read_text(
        encoding="utf-8"
    )


def test_export_json_with_special_characters(tmp_path):
    reviews: list[Review] = [
        {
            "text": 'Great story, excellent characters.\nI said "Amazing!"',
            "rating": 5,
        }
    ]

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == reviews


def test_json_export_does_not_modify_reviews(tmp_path):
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

    file_path = tmp_path / "reviews.json"

    export_reviews_to_json(reviews, file_path)

    assert reviews == original_reviews