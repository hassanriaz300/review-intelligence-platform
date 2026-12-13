from bs4 import BeautifulSoup


def extract_reviews(
    html: str,
    container_selector: str = ".review",
    text_selector: str = ".review-text",
    rating_selector: str = ".rating",
) -> list[dict[str, str | int]]:

    extracted_reviews = []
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

        review_data = {"text": review_text, "rating": rating}

        extracted_reviews.append(review_data)

    return extracted_reviews
