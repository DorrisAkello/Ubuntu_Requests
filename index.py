import os
import requests
from urllib.parse import urlparse

# Prompt user for image URL
url = input("Enter the image URL: ").strip()

# Directory to save images
save_dir = "Fetched_Images"
os.makedirs(save_dir, exist_ok=True)  # Create folder if it doesn’t exist

try:
    # Try to download the image
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raise an error for HTTP issues

    # Extract filename from URL, fallback to default
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
    filepath = os.path.join(save_dir, filename)

    # Save image to file
    with open(filepath, "wb") as f:
        f.write(response.content)

    print(f"✅ Image downloaded successfully: {filepath}")

except requests.exceptions.MissingSchema:
    print("❌ Invalid URL. Please include http:// or https://")
except requests.exceptions.RequestException as e:
    print(f"❌ Failed to download image: {e}")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
