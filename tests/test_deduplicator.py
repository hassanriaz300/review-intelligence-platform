from review_intelligence.models.review import Review
from review_intelligence.preprocessing.deduplicator import (
    deduplicate_by_id,
    detect_content_duplicates,  
)   

def test_removes_duplicate_reviews():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 1
    assert result[0] == reviews[0]


def test_same_id_different_sources():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Interesting book.",
            "rating": 4,
            "source": "Amazon",
            "review_id": "101",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 2
    assert result == reviews

def test_preserves_reviews_without_id():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
        },
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 2
    assert result == reviews

def test_preserves_reviews_without_source():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "review_id": "101",
        },
        {
            "text": "Interesting storyline.",
            "rating": 4,
            "review_id": "101",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 2
    assert result == reviews

def test_same_text_different_ids():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "102",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 2
    assert result == reviews

def test_empty_reviews():
    result = deduplicate_by_id([])

    assert result == []

def test_mixed_unique_and_duplicate_reviews():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Interesting book.",
            "rating": 4,
            "source": "Goodreads",
            "review_id": "102",
        },
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Average book.",
            "rating": 3,
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 3
    assert result == [reviews[0], reviews[1], reviews[3]]

def test_preserves_first_occurrence():
    reviews: list[Review] = [
        {
            "text": "Original review.",
            "rating": 4,
            "source": "Goodreads",
            "review_id": "101",
        },
        {
            "text": "Updated review.",
            "rating": 5,
            "source": "Goodreads",
            "review_id": "101",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert len(result) == 1
    assert result[0] == reviews[0]



def test_preserves_reviews_with_empty_metadata():
    reviews: list[Review] = [
        {
            "text": "Excellent book.",
            "rating": 5,
            "source": "",
            "review_id": "",
        },
        {
            "text": "Interesting book.",
            "rating": 4,
            "source": "",
            "review_id": "",
        },
    ]

    result = deduplicate_by_id(reviews)

    assert result == reviews    

def test_deduplication_is_idempotent():
    review: Review = {
        "text": "Excellent book.",
        "rating": 5,
        "source": "Goodreads",
        "review_id": "101",
    }

    reviews = [review, review]

    first_result = deduplicate_by_id(reviews)
    second_result = deduplicate_by_id(first_result)

    assert first_result == second_result

def test_detect_identical_content():
    reviews = [
        {"text": "Great book!", "rating": 5},
        {"text": "Amazing story.", "rating": 4},
        {"text": "Great book!", "rating": 3},
    ]

    result = detect_content_duplicates(reviews)

    assert result == {"Great book!": [0, 2]}

def test_detect_whitespace_normalized_duplicates():
    reviews = [
        {"text": "Great book!", "rating": 5},
        {"text": "  Great   book!  ", "rating": 5},
    ]

    result = detect_content_duplicates(reviews)

    assert result == {"Great book!": [0, 1]}

def test_detect_unicode_normalized_duplicates():
    reviews = [
        {"text": "Café", "rating": 5},
        {"text": "Cafe\u0301", "rating": 4},
    ]

    result = detect_content_duplicates(reviews)

    assert result == {"Café": [0, 1]}

def test_no_content_duplicates():
    reviews = [
        {"text": "Great book!", "rating": 5},
        {"text": "Interesting story.", "rating": 4},
    ]

    assert detect_content_duplicates(reviews) == {}

def test_content_duplicates_empty_input():
    assert detect_content_duplicates([]) == {}

def test_multiple_content_duplicate_groups():
    reviews = [
        {"text": "Great book!", "rating": 5},
        {"text": "Amazing story.", "rating": 4},
        {"text": "Great book!", "rating": 5},
        {"text": "Amazing story.", "rating": 3},
        {"text": "Great book!", "rating": 4},
    ]

    result = detect_content_duplicates(reviews)

    assert result == {
        "Great book!": [0, 2, 4],
        "Amazing story.": [1, 3],
    }

def test_content_detection_preserves_reviews():
    reviews = [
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
            "review_id": "102",
        },
    ]

    original_reviews = [review.copy() for review in reviews]

    result = detect_content_duplicates(reviews)

    assert result == {"Great book!": [0, 1]}
    assert reviews == original_reviews

def test_content_detection_is_case_sensitive():
    reviews = [
        {"text": "Great book!", "rating": 5},
        {"text": "great book!", "rating": 5},
    ]

    assert detect_content_duplicates(reviews) == {}

def test_ignore_empty_content():
    reviews: list[Review] = [
        {"text": "", "rating": 5},
        {"text": "   ", "rating": 4},
    ]

    assert detect_content_duplicates(reviews) == {}