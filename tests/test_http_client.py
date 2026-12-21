from unittest.mock import Mock, patch, call

import pytest
import requests

from review_intelligence.extraction.http_client import fetch_html


def test_fetch_html_success():
    """Verify that a successful request returns HTML."""

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = "<html>Sample HTML</html>"

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        mock_get.return_value = mock_response

        result = fetch_html("https://example.com")

        assert result == "<html>Sample HTML</html>"

        mock_get.assert_called_once_with(
            "https://example.com",
            timeout=10.0,
        )

        mock_response.raise_for_status.assert_called_once()


def test_custom_timeout():
    """Verify that a custom timeout is passed to Requests."""

    mock_response = Mock()
    mock_response.text = "<html>Success</html>"

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        mock_get.return_value = mock_response

        result = fetch_html(
            "https://example.com",
            timeout=5.0,
        )

        assert result == "<html>Success</html>"

        mock_get.assert_called_once_with(
            "https://example.com",
            timeout=5.0,
        )


def test_connection_failure():
    """Verify that connection failures raise ConnectionError."""

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.ConnectionError(
            "Network unavailable"
        )

        with pytest.raises(ConnectionError):
            fetch_html(
                "https://example.com",
                max_attempts=1,
            )

        assert mock_get.call_count == 1


def test_timeout_failure():
    """Verify that request timeouts raise TimeoutError."""

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.Timeout("Request timed out")

        with pytest.raises(TimeoutError):
            fetch_html(
                "https://example.com",
                timeout=1.0,
                max_attempts=1,
            )

        assert mock_get.call_count == 1


def test_retry_then_success():
    """Verify recovery from a temporary connection failure."""

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = "<html>Success</html>"

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.side_effect = [
                requests.exceptions.ConnectionError("Temporary network failure"),
                mock_response,
            ]

            result = fetch_html(
                "https://example.com",
                max_attempts=3,
                base_delay=1.0,
            )

            assert result == "<html>Success</html>"
            assert mock_get.call_count == 2

            mock_sleep.assert_called_once_with(1.0)


def test_max_attempts_and_backoff():
    """Verify retry limits and exponential backoff delays."""

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.side_effect = requests.exceptions.ConnectionError(
                "Network unavailable"
            )

            with pytest.raises(ConnectionError):
                fetch_html(
                    "https://example.com",
                    max_attempts=4,
                    base_delay=1.0,
                )

            assert mock_get.call_count == 4
            assert mock_sleep.call_count == 3

            assert mock_sleep.call_args_list == [
                call(1.0),
                call(2.0),
                call(4.0),
            ]


def test_http_404_no_retry():
    """Verify that HTTP 404 responses are not retried."""

    mock_response = Mock()
    mock_response.status_code = 404

    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "404 Not Found"
    )

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.return_value = mock_response

            with pytest.raises(RuntimeError):
                fetch_html("https://example.com")

            assert mock_get.call_count == 1
            mock_sleep.assert_not_called()


def test_http_403_no_retry():
    """Verify that HTTP 403 responses are not retried."""

    mock_response = Mock()
    mock_response.status_code = 403

    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "403 Forbidden"
    )

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.return_value = mock_response

            with pytest.raises(RuntimeError):
                fetch_html("https://example.com")

            assert mock_get.call_count == 1
            mock_sleep.assert_not_called()


def test_http_503_retry():
    """Verify recovery from HTTP 503 Service Unavailable."""

    failed_response = Mock()
    failed_response.status_code = 503

    failed_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "503 Service Unavailable"
    )

    successful_response = Mock()
    successful_response.status_code = 200
    successful_response.text = "<html>Success</html>"

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.side_effect = [
                failed_response,
                successful_response,
            ]

            result = fetch_html("https://example.com")

            assert result == "<html>Success</html>"
            assert mock_get.call_count == 2

            mock_sleep.assert_called_once_with(1.0)


def test_invalid_max_attempts():
    """Verify that zero attempts are rejected."""

    with pytest.raises(ValueError):
        fetch_html(
            "https://example.com",
            max_attempts=0,
        )


def test_invalid_timeout():
    """Verify that a non-positive timeout is rejected."""

    with pytest.raises(ValueError):
        fetch_html(
            "https://example.com",
            timeout=0,
        )


def test_invalid_base_delay():
    """Verify that a negative retry delay is rejected."""

    with pytest.raises(ValueError):
        fetch_html(
            "https://example.com",
            base_delay=-1.0,
        )


def test_ssl_error_no_retry():
    """Verify that SSL errors are not retried."""

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.side_effect = requests.exceptions.SSLError(
                "Certificate verification failed"
            )

            with pytest.raises(ConnectionError):
                fetch_html("https://example.com")

            assert mock_get.call_count == 1
            mock_sleep.assert_not_called()


def test_http_429_no_retry():
    """Verify that rate-limited requests are not retried."""

    mock_response = Mock()
    mock_response.status_code = 429

    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "429 Too Many Requests"
    )

    with patch("review_intelligence.extraction.http_client.requests.get") as mock_get:
        with patch(
            "review_intelligence.extraction.http_client.time.sleep"
        ) as mock_sleep:
            mock_get.return_value = mock_response

            with pytest.raises(RuntimeError):
                fetch_html("https://example.com")

            assert mock_get.call_count == 1
            mock_sleep.assert_not_called()
