import os
import requests

# Make folder for images
os.makedirs("Fetched_Images", exist_ok=True)

# Ask the user for an image URL
url = input("Enter an image URL: ")

try:
    # Download the image
    response = requests.get(url)
    response.raise_for_status()  # check for HTTP errors

    # Get filename from the URL (last part after /)
    filename = url.split("/")[-1]
    if filename == "":
        filename = "downloaded_image.jpg"

    # Save the file inside Fetched_Images
    filepath = os.path.join("Fetched_Images", filename)

    with open(filepath, "wb") as f:
        f.write(response.content)

    print("Image saved to:", filepath)

except Exception as e:
    print("Error fetching image:", e)
