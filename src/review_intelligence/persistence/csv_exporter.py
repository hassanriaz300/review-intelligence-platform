import csv
from pathlib import Path

from review_intelligence.models.review import Review


CSV_FIELDS = (
    "review_id",
    "source",
    "product_id",
    "review_date",
    "rating",
    "text",
    "cleaned_text",
)


def export_reviews_to_csv(
    reviews: list[Review],
    file_path: str | Path,
) -> None:
    """Export reviews to a UTF-8 encoded CSV file."""

    path = Path(file_path)

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)

        writer.writeheader()
        writer.writerows(reviews)