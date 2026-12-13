from review_intelligence.extraction.http_client import fetch_html
from review_intelligence.extraction.html_parser import extract_reviews


def collect_reviews(
    url: str,
    container_selector: str = ".review",
    text_selector: str = ".review-text",
    rating_selector: str = ".rating",
    timeout: float = 10.0,
    max_attempts: int = 3,
    base_delay: float = 1.0,
) -> list[dict[str, str | int]]:
    """Download HTML and extract structured review records."""

    html = fetch_html(
        url=url,
        timeout=timeout,
        max_attempts=max_attempts,
        base_delay=base_delay,
    )

    reviews = extract_reviews(
        html=html,
        container_selector=container_selector,
        text_selector=text_selector,
        rating_selector=rating_selector,
    )

    return reviews
