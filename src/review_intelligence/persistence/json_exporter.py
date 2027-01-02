import json
from pathlib import Path

from review_intelligence.models.review import Review


def export_reviews_to_json(
    reviews: list[Review],
    file_path: str | Path,
) -> None:
    """Export reviews to a UTF-8 encoded JSON file."""

    path = Path(file_path)

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            reviews,
            file,
            ensure_ascii=False,
            indent=4,
        )