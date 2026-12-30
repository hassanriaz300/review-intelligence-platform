from bs4 import BeautifulSoup
from review_intelligence.models.review import Review


def extract_reviews(
    html: str,
    container_selector: str = ".review",
    text_selector: str = ".review-text",
    rating_selector: str = ".rating",
    *,
    review_id_attribute: str | None = None,
    source: str | None = None,
) -> list[Review]:

    extracted_reviews: list[Review] = []
    soup = BeautifulSoup(html, "html.parser")
    review_containers = soup.select(container_selector)

    for review in review_containers:
        text_element = review.select_one(text_selector)
        rating_element = review.select_one(rating_selector)

        if text_element is None or rating_element is None:
            continue

        review_text = text_element.get_text(strip=True)

        if not review_text:
            continue

        try:
            rating = int(rating_element.get_text(strip=True))
        except ValueError:
            continue

        if not 1 <= rating <= 5:
            continue

        review_data: Review = {"text": review_text, "rating": rating}

        if review_id_attribute is not None:
            review_id = review.get(review_id_attribute)
            if isinstance(review_id, str) and review_id.strip():
                review_data["review_id"] = review_id.strip()
        if source is not None and source.strip():
            review_data["source"] = source.strip()

        extracted_reviews.append(review_data)

    return extracted_reviews
