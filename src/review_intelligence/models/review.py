from typing import NotRequired, TypedDict


class Review(TypedDict):
    text: str
    rating: int
    review_id: NotRequired[str]
    source: NotRequired[str]
    product_id: NotRequired[str]
    review_date: NotRequired[str]
    cleaned_text: NotRequired[str]
