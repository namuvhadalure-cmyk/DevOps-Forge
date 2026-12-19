
import requests
import logging
import time
import csv
import os
import argparse

from datetime import datetime
from urllib.parse import urlparse


# Logging configuration
logging.basicConfig(
    filename="website_check.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Save results into CSV file
def save_to_csv(url, status_code, response_time, result):

    file_exists = os.path.isfile("results.csv")

    with open("results.csv", "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize("results.csv") == 0:
            writer.writerow([
                "Timestamp",
                "URL",
                "Status Code",
                "Response Time",
                "Result"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            url,
            status_code,
            f"{response_time:.2f}",
            result
        ])


# Check one website
def check_website(url):

    parsed_url = urlparse(url)

    # Validate URL
    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:

        print(f"\nInvalid URL: {url}")

        logging.warning("Invalid URL: %s", url)

        save_to_csv(url, "N/A", 0, "INVALID URL")

        return

    print(f"\nChecking: {url}")

    start_time = time.perf_counter()

    try:

        response = requests.get(url, timeout=10)

        elapsed = time.perf_counter() - start_time

        if 200 <= response.status_code < 400:
            result = "AVAILABLE"
        else:
            result = "HTTP ERROR"

        print(f"Result: {result}")
        print(f"Status code: {response.status_code}")
        print(f"Response time: {elapsed:.2f} seconds")

        logging.info(
            "URL=%s | Result=%s | Status=%s | Time=%.2fs",
            url,
            result,
            response.status_code,
            elapsed
        )

        save_to_csv(
            url,
            response.status_code,
            elapsed,
            result
        )

    except requests.exceptions.Timeout:

        elapsed = time.perf_counter() - start_time

        result = "TIMEOUT"

        print("ERROR: Request timed out.")

        logging.error("Timeout: %s", url)

        save_to_csv(url, "N/A", elapsed, result)

    except requests.exceptions.ConnectionError:

        elapsed = time.perf_counter() - start_time

        result = "CONNECTION ERROR"

        print("ERROR: Connection failed.")

        logging.error("Connection failed: %s", url)

        save_to_csv(url, "N/A", elapsed, result)

    except requests.exceptions.RequestException as error:

        elapsed = time.perf_counter() - start_time

        result = "REQUEST ERROR"

        print("ERROR: Website request failed.")

        logging.error("Request failed for %s: %s", url, error)

        save_to_csv(url, "N/A", elapsed, result)


# Read multiple URLs from file
def check_urls_from_file():

    try:

        with open("urls.txt", "r", encoding="utf-8") as file:

            urls = [
                line.strip()
                for line in file
                if line.strip() and not line.lstrip().startswith("#")
            ]

    except FileNotFoundError:

        print("urls.txt not found. Create the file first.")

        logging.error("urls.txt file not found")

        return

    if not urls:

        print("No website URLs found in urls.txt.")

        return

    print(f"\nChecking {len(urls)} websites...")

    for url in urls:

        check_website(url)

    print("\nAll website checks completed.")


# Main function
def main():

    parser = argparse.ArgumentParser(
        description="Python Website Checker"
    )

    parser.add_argument(
        "--file",
        action="store_true",
        help="Check all websites from urls.txt"
    )

    args = parser.parse_args()

    # Automatic mode for Cron
    if args.file:

        check_urls_from_file()

        return

    # Manual mode
    print("\n===== WEBSITE CHECKER =====")

    print("1. Check one website")
    print("2. Check websites from urls.txt")
    print("3. Generate Monitoring Summary")

    choice = input("\nChoose an option (1 or 2): ").strip()

    if choice == "1":

        url = input("Enter website URL: ").strip()

        check_website(url)

    elif choice == "2":

        check_urls_from_file()
    elif choice == "3":
        generate_summary()

    else:

        print("Invalid choice. Enter 1 or 2.")

    print("\nProgram finished.")

def generate_summary():
    total = 0
    available = 0
    failed = 0

    try:
        with open("results.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                total += 1

                if row["Result"] == "AVAILABLE":
                    available += 1
                else:
                    failed += 1

        percentage = (available / total * 100) if total > 0 else 0

        print("\n===== WEBSITE MONITORING SUMMARY =====")
        print("Total Websites Checked:", total)
        print("Available Websites:", available)
        print("Failed Websites:", failed)
        print(f"Availability: {percentage:.2f}%")

    except FileNotFoundError:
        print("results.csv file not found.")

if __name__ == "__main__":

    main()

