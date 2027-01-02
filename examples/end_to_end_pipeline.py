from pathlib import Path

from review_intelligence.extraction.html_parser import extract_reviews
from review_intelligence.preprocessing.pipeline import preprocess_reviews
from review_intelligence.persistence.csv_exporter import export_reviews_to_csv
from review_intelligence.persistence.json_exporter import export_reviews_to_json


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]

    input_path = (
        project_root / "tests" / "fixtures" / "sample_reviews.html"
    )

    output_dir = project_root / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Extract
    print("Starting review ETL pipeline...")

    html = input_path.read_text(encoding="utf-8")

    reviews = extract_reviews(
        html=html,
        source="sample_html",
    )

    print(f"Extracted reviews: {len(reviews)}")

    # Transform
    result = preprocess_reviews(reviews)

    processed_reviews = result["reviews"]
    report = result["report"]

    print("\nData Quality Report")
    print("-" * 30)

    for name, value in report.items():
        print(f"{name}: {value}")

    # Load
    csv_path = output_dir / "reviews.csv"
    json_path = output_dir / "reviews.json"

    export_reviews_to_csv(processed_reviews, csv_path)
    export_reviews_to_json(processed_reviews, json_path)

    print("\nExport completed successfully.")
    print(f"CSV file: {csv_path}")
    print(f"JSON file: {json_path}")

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()