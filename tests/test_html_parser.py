from review_intelligence.extraction.html_parser import extract_reviews


def test_extract_valid_review():
    """Verify that a single valid review is extracted correctly."""

    html = """
    <div class="review">
        <p class="review-text">Excellent book.</p>
        <span class="rating">5</span>
    </div>
    """

    result = extract_reviews(html)
    expected = [{"text": "Excellent book.", "rating": 5}]

    assert result == expected


def test_extract_multiple_reviews():
    """Verify that multiple reviews are extracted in the correct order."""

    html = """
    <div class="review">
        <p class="review-text">Excellent book.</p>
        <span class="rating">5</span>
    </div>

    <div class="review">
        <p class="review-text">Average book.</p>
        <span class="rating">3</span>
    </div>
    """

    result = extract_reviews(html)

    expected = [
        {"text": "Excellent book.", "rating": 5},
        {"text": "Average book.", "rating": 3},
    ]

    assert result == expected


def test_missing_text():
    """Verify that reviews without a text element are skipped."""

    html = """
    <div class="review">
        <span class="rating">5</span>
    </div>
    """

    result = extract_reviews(html)

    assert result == []


def test_missing_rating():
    """Verify that reviews without a rating element are skipped."""

    html = """
    <div class="review">
        <p class="review-text">Excellent book.</p>
    </div>
    """

    result = extract_reviews(html)

    assert result == []


def test_invalid_rating():
    """Verify that non-numeric ratings are skipped."""

    html = """
    <div class="review">
        <p class="review-text">Interesting book.</p>
        <span class="rating">Unknown</span>
    </div>
    """

    result = extract_reviews(html)

    assert result == []


def test_rating_out_of_range():
    """Verify that ratings outside the range of 1 to 5 are skipped."""

    html = """
    <div class="review">
        <p class="review-text">Interesting book.</p>
        <span class="rating">9</span>
    </div>

    <div class="review">
        <p class="review-text">Disappointing book.</p>
        <span class="rating">0</span>
    </div>
    """

    result = extract_reviews(html)

    assert result == []


def test_empty_review_text():
    """Verify that empty or whitespace-only reviews are skipped."""

    html = """
    <div class="review">
        <p class="review-text"></p>
        <span class="rating">4</span>
    </div>

    <div class="review">
        <p class="review-text">   </p>
        <span class="rating">3</span>
    </div>
    """

    result = extract_reviews(html)

    assert result == []


def test_custom_selectors():
    """Verify that the parser supports different HTML structures."""

    html = """
    <div class="comment">
        <p class="content">Great storyline.</p>
        <span class="stars">4</span>
    </div>
    """

    result = extract_reviews(
        html,
        container_selector=".comment",
        text_selector=".content",
        rating_selector=".stars",
    )

    expected = [{"text": "Great storyline.", "rating": 4}]

    assert result == expected


def test_no_reviews():
    """Verify that HTML without review containers returns an empty list."""

    html = """
    <html>
        <body>
            <h1>Book Reviews</h1>
            <p>No reviews available.</p>
        </body>
    </html>
    """

    result = extract_reviews(html)

    assert result == []


def test_extract_review_metadata():
    html = """
    <div class="review" data-review-id="101">
        <p class="review-text">Excellent book!</p>
        <span class="rating">5</span>
    </div>
    """

    reviews = extract_reviews(
        html,
        review_id_attribute="data-review-id",
        source="goodreads",
    )

    assert reviews == [
        {
            "text": "Excellent book!",
            "rating": 5,
            "review_id": "101",
            "source": "goodreads",
        }
    ]


def test_empty_review_metadata():
    html = """
    <div class="review" data-review-id=" ">
        <p class="review-text">Good book!</p>
        <span class="rating">4</span>
    </div>
    """

    reviews = extract_reviews(
        html,
        review_id_attribute="data-review-id",
        source=" ",
    )

    assert len(reviews) == 1
    assert "review_id" not in reviews[0]
    assert "source" not in reviews[0]


def test_missing_review_id():
    html = """
    <div class="review">
        <p class="review-text">Good book!</p>
        <span class="rating">4</span>
    </div>
    """

    reviews = extract_reviews(
        html,
        review_id_attribute="data-review-id",
        source="goodreads",
    )

    assert len(reviews) == 1
    assert "review_id" not in reviews[0]
    assert reviews[0]["source"] == "goodreads"
