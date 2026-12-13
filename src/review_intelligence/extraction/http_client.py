import time

import requests


def fetch_html(
    url: str,
    timeout: float = 10.0,
    max_attempts: int = 3,
    base_delay: float = 1.0,
) -> str:
    """Fetch HTML with timeout handling and automatic retries."""

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    if timeout <= 0 or base_delay < 0:
        raise ValueError("Invalid timeout or delay")

    for attempt in range(max_attempts):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()

            return response.text

        except requests.exceptions.SSLError as error:
            raise ConnectionError(f"SSL verification failed: {url}") from error

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError,
        ) as error:
            if attempt == max_attempts - 1:
                if isinstance(error, requests.exceptions.Timeout):
                    raise TimeoutError(f"Request timed out: {url}") from error

                raise ConnectionError(f"Unable to connect: {url}") from error

            delay = base_delay * (2**attempt)
            time.sleep(delay)

        except requests.exceptions.HTTPError as error:
            status_code = response.status_code

            if status_code not in (500, 502, 503, 504) or attempt == max_attempts - 1:
                raise RuntimeError(f"HTTP request failed: {error}") from error

            delay = base_delay * (2**attempt)
            time.sleep(delay)

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Request failed: {error}") from error
