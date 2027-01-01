from typing import TypedDict

from review_intelligence.models.review import Review


class PreprocessingReport(TypedDict):
    input_count: int
    output_count: int
    identity_duplicates_removed: int
    content_duplicate_groups: int


class PreprocessingResult(TypedDict):
    reviews: list[Review]
    report: PreprocessingReport
    content_duplicates: dict[str, list[int]]