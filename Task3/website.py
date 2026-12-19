import requests
import re
import html
from pathlib import Path

# Website URL
url = "https://example.com"

try:
    # Send request to website
    response = requests.get(url, timeout=10)

    # Check response
    response.raise_for_status()

    # Extract website title
    match = re.search(
        r"<title[^>]*>(.*?)</title>",
        response.text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        title = html.unescape(match.group(1)).strip()

        # Save title in the same folder
        folder = Path(__file__).resolve().parent
        output_file = folder / "title.txt"

        with open(output_file, "w", encoding="utf-8") as file:
            file.write(title)

        print("Website Title:", title)
        print("Title saved successfully!")

    else:
        print("Website title not found!")

except requests.RequestException as error:
    print("Error:", error)