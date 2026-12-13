from bs4 import BeautifulSoup

html = """
<html>
    <body>
        <h1>Book Reviews</h1>

        <p>Welcome to our website.</p>

        <div class="review">
            <p class="review-text">I loved the storyline.</p>
            <span class="rating">5</span>
        </div>

        <div class="review">
            <p class="review-text">The ending was disappointing.</p>
            <span class="rating">3</span>
        </div>
        
        <div class="review">
            <p class="review-text">Average book, nothing special.</p>
            <span class="rating">4</span>
        </div>
    </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

reviews = soup.select(".review")

extracted_reviews = []
sum = 0
highest_rating = int(reviews[0].select_one(".rating").get_text(strip=True))
positive_reviews = []
for review in reviews:
    text = review.select_one(".review-text").get_text(strip=True)
    rating = int(review.select_one(".rating").get_text(strip=True))
    review_data = {"review_text": text, "rating": rating}
    extracted_reviews.append(review_data)
    sum += rating
    if rating > highest_rating:
        highest_rating = rating
    if rating >= 4:
        positive_reviews.append(review_data)


print(extracted_reviews)
print("Highest rating:", highest_rating)
print("Total reviews extracted:", len(extracted_reviews))
print("First review:", extracted_reviews[0]["review_text"])
print("Average rating:", sum / len(extracted_reviews))
print("2nd review rating:", extracted_reviews[1]["rating"])
print("3rd review text:", extracted_reviews[2]["review_text"])
