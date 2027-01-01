from review_intelligence.models.review import Review
from review_intelligence.preprocessing.pipeline import preprocess_reviews

def test_pipeline_cleans_text():
    reviews: list[Review] = [
        {"text": "  Amazing   book!  ", "rating": 5},
    ]

    result = preprocess_reviews(reviews)

    assert result["reviews"][0]["cleaned_text"] == "Amazing book!"
    assert result["reviews"][0]["text"] == "  Amazing   book!  "


def test_pipeline_removes_identity_duplicates():
    reviews: list[Review] = [
        {
            "text": "Great book!",
            "rating": 5,
            "source": "example",
            "review_id": "101",
        },
        {
            "text": "Great book!",
            "rating": 5,
            "source": "example",
            "review_id": "101",
        },
    ]

    result = preprocess_reviews(reviews)

    assert len(result["reviews"]) == 1
    assert result["report"]["identity_duplicates_removed"] == 1


def test_pipeline_preserves_content_duplicates():
    reviews: list[Review] = [
        {"text": "Great book!", "rating": 5},
        {"text": "Great   book!", "rating": 4},
    ]

    result = preprocess_reviews(reviews)

    assert len(result["reviews"]) == 2
    assert result["content_duplicates"] == {
        "Great book!": [0, 1]
    }
    assert result["report"]["content_duplicate_groups"] == 1

def test_pipeline_does_not_modify_input():
    reviews: list[Review] = [
        {"text": "  Great book!  ", "rating": 5},
    ]

    original_reviews = [review.copy() for review in reviews]

    result = preprocess_reviews(reviews)

    assert reviews == original_reviews
    assert "cleaned_text" not in reviews[0]
    assert result["reviews"][0] is not reviews[0]


def test_pipeline_empty_input():
    result = preprocess_reviews([])

    assert result == {
        "reviews": [],
        "report": {
            "input_count": 0,
            "output_count": 0,
            "identity_duplicates_removed": 0,
            "content_duplicate_groups": 0,
        },
        "content_duplicates": {},
    }



def test_pipeline_complete_workflow():
    reviews: list[Review] = [
        {
            "text": "Great book!",
            "rating": 5,
            "source": "example",
            "review_id": "101",
        },
        {
            "text": "Great book!",
            "rating": 5,
            "source": "example",
            "review_id": "101",
        },
        {
            "text": "  Great   book!  ",
            "rating": 4,
            "source": "example",
            "review_id": "102",
        },
        {
            "text": "Interesting storyline.",
            "rating": 3,
            "source": "example",
            "review_id": "103",
        },
    ]

    result = preprocess_reviews(reviews)

    assert result["report"] == {
        "input_count": 4,
        "output_count": 3,
        "identity_duplicates_removed": 1,
        "content_duplicate_groups": 1,
    }

    assert result["content_duplicates"] == {
        "Great book!": [0, 1]
    }

    assert len(result["reviews"]) == 3
    assert result["reviews"][1]["cleaned_text"] == "Great book!"