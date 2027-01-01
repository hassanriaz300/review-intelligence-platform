from review_intelligence.models.review import Review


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

       