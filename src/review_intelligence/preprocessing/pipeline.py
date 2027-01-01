from review_intelligence.models.review import Review
from review_intelligence.models.preprocessing import (
    PreprocessingReport,
    PreprocessingResult,
)
from review_intelligence.preprocessing.deduplicator import (
    deduplicate_by_id,
    detect_content_duplicates,
)
from review_intelligence.preprocessing.text_cleaner import clean_text


def preprocess_reviews(reviews: list[Review]) -> PreprocessingResult:
    """Preprocess reviews and generate a data quality report."""

    input_count = len(reviews)

    unique_reviews = deduplicate_by_id(reviews)

    processed_reviews: list[Review] = []

    for review in unique_reviews:
        processed_review = review.copy()
        processed_review["cleaned_text"] = clean_text(review["text"])
        processed_reviews.append(processed_review)

    content_duplicates = detect_content_duplicates(processed_reviews)

    report: PreprocessingReport = {
        "input_count": input_count,
        "output_count": len(processed_reviews),
        "identity_duplicates_removed": input_count - len(unique_reviews),
        "content_duplicate_groups": len(content_duplicates),
    }

    return {
        "reviews": processed_reviews,
        "report": report,
        "content_duplicates": content_duplicates,
    }