from review_intelligence.extraction.http_client import fetch_html


try:
    html = fetch_html(
        url="https://nonexistent.invalid",
        timeout=1.0,
        max_attempts=3,
        base_delay=1.0,
    )

    print(html)

except Exception as error:
    print(f"Error: {error}")
