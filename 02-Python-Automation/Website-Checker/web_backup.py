import time
import requests

websites = [
    "https://google.com",
    "https://github.com",
    "https://example.com"
]

for url in websites:

    try:
        print(f"\nChecking: {url}")

        start = time.time()
        response = requests.get(url, timeout=10)
        elapsed = time.time() - start

        message = (
            f"URL: {url}\n"
            f"Status code: {response.status_code}\n"
            f"Response time: {elapsed:.2f} seconds\n"
            f"Reachable: {'Yes' if response.ok else 'No'}\n"
        )

        print(message)

        with open("website_check.log", "a") as file:
            file.write(message + "\n")

    except requests.RequestException as error:
        print(f"Website check failed: {error}")
