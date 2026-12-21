from pathlib import Path
from unittest.mock import patch

import pytest

from review_intelligence.extraction.collector import collect_reviews


def test_collect_reviews_success():
    """Verify that downloaded HTML becomes structured reviews."""

    html = """
    <div class="review">
        <p class="review-text">Excellent book.</p>
        <span class="rating">5</span>
    </div>
    """

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = html

        result = collect_reviews("https://example.com")

        expected = [{"text": "Excellent book.", "rating": 5}]

        assert result == expected

        mock_fetch.assert_called_once_with(
            url="https://example.com",
            timeout=10.0,
            max_attempts=3,
            base_delay=1.0,
        )


def test_collect_multiple_reviews():
    """Verify collection using our existing HTML fixture."""

    fixture_path = Path(__file__).parent / "fixtures" / "sample_reviews.html"

    html = fixture_path.read_text(encoding="utf-8")

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = html

        result = collect_reviews("https://example.com")

        expected = [
            {"text": "Excellent storyline.", "rating": 5},
            {"text": "Interesting characters.", "rating": 4},
            {"text": "Average book.", "rating": 3},
        ]

        assert result == expected


def test_collect_custom_selectors():
    """Verify that custom selectors reach the HTML parser."""

    html = """
    <div class="comment">
        <p class="content">Great storyline.</p>
        <span class="stars">4</span>
    </div>
    """

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = html

        result = collect_reviews(
            url="https://example.com",
            container_selector=".comment",
            text_selector=".content",
            rating_selector=".stars",
        )

        assert result == [{"text": "Great storyline.", "rating": 4}]


def test_collect_custom_http_parameters():
    """Verify that HTTP configuration reaches the HTTP client."""

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = "<html></html>"

        result = collect_reviews(
            url="https://example.com",
            timeout=5.0,
            max_attempts=2,
            base_delay=0.5,
        )

        assert result == []

        mock_fetch.assert_called_once_with(
            url="https://example.com",
            timeout=5.0,
            max_attempts=2,
            base_delay=0.5,
        )


def test_collect_no_reviews():
    """Verify that HTML without reviews returns an empty list."""

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = """
        <html>
            <body>
                <h1>No reviews available</h1>
            </body>
        </html>
        """

        result = collect_reviews("https://example.com")

        assert result == []


def test_collect_mixed_reviews():
    """Verify that invalid reviews do not prevent valid extraction."""

    html = """
    <div class="review">
        <p class="review-text">Excellent book.</p>
        <span class="rating">5</span>
    </div>

    <div class="review">
        <p class="review-text">Invalid rating.</p>
        <span class="rating">Unknown</span>
    </div>

    <div class="review">
        <p class="review-text">Average book.</p>
        <span class="rating">3</span>
    </div>
    """

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.return_value = html

        result = collect_reviews("https://example.com")

        assert result == [
            {"text": "Excellent book.", "rating": 5},
            {"text": "Average book.", "rating": 3},
        ]


def test_collect_connection_failure():
    """Verify that connection errors reach the caller."""

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.side_effect = ConnectionError("Network unavailable")

        with pytest.raises(ConnectionError):
            collect_reviews("https://example.com")


def test_collect_timeout_failure():
    """Verify that timeout errors reach the caller."""

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.side_effect = TimeoutError("Request timed out")

        with pytest.raises(TimeoutError):
            collect_reviews("https://example.com")


def test_collect_http_failure():
    """Verify that HTTP errors reach the caller."""

    with patch("review_intelligence.extraction.collector.fetch_html") as mock_fetch:
        mock_fetch.side_effect = RuntimeError("HTTP request failed")

        with pytest.raises(RuntimeError):
            collect_reviews("https://example.com")
