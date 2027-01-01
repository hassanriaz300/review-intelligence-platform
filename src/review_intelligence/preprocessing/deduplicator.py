from review_intelligence.models.review import Review
from review_intelligence.preprocessing.text_cleaner import clean_text


def deduplicate_by_id(reviews: list[Review]) -> list[Review]:
    """Remove duplicate reviews based on their source and review ID."""

    unique_reviews: list[Review] = []
    seen: set[tuple[str, str]] = set()

    for review in reviews:
        source = review.get("source")
        review_id = review.get("review_id")
        if source and review_id:
            key = (source, review_id)
            if key in seen:
                continue    
            seen.add(key) 
        unique_reviews.append(review)
    return unique_reviews


def detect_content_duplicates(
    reviews: list[Review],
) -> dict[str, list[int]]:
    """Identify reviews with identical normalized text without removing them."""

    groups: dict[str, list[int]] = {}

    for index, review in enumerate(reviews):
        normalized_text = clean_text(review["text"])

        if not normalized_text:
            continue

        groups.setdefault(normalized_text, []).append(index)

    return {
        text: indexes
        for text, indexes in groups.items()
        if len(indexes) > 1
    }       