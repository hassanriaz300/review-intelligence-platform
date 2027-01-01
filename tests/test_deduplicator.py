from review_intelligence.models.review import Review
from review_intelligence.preprocessing.deduplicator import deduplicate_by_id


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