from review_intelligence.extraction.collector import collect_reviews


url = "http://127.0.0.1:8000/sample_reviews.html"

try:
    reviews = collect_reviews(url)

    print("Total reviews:", len(reviews))

    for review in reviews:
        print(review)

except (ConnectionError, TimeoutError, RuntimeError) as error:
    print(f"Collection failed: {error}")
