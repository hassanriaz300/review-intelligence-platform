from review_intelligence.models.review import Review


review1: Review = {
    "text": "Excellent book.",
    "rating": 5,
}

review2: Review = {
    "review_id": "R101",
    "source": "example_website",
    "product_id": "B501",
    "text": "Excellent book.",
    "rating": 5,
    "review_date": "2026-12-30",
}

print(review1)
print(review2)
print(review2.get("review_id"))
print(review1.get("review_id"))
