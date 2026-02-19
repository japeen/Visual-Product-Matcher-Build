
import os
import requests
import json
import random
from PIL import Image
from io import BytesIO
import time

# Constants
DATA_DIR = "data"
IMAGES_DIR = os.path.join(DATA_DIR, "images")
METADATA_FILE = os.path.join(DATA_DIR, "metadata.json")

CATEGORIES = ["sneakers", "watches", "backpacks", "sunglasses", "tshirts"]
IMAGES_PER_CATEGORY = 10

def setup_dirs():
    if not os.path.exists(IMAGES_DIR):
        os.makedirs(IMAGES_DIR)

def download_image(url, filename):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            image = Image.open(BytesIO(response.content)).convert("RGB")
            image.save(os.path.join(IMAGES_DIR, filename))
            return True
    except Exception as e:
        print(f"Failed to download {url}: {e}")
    return False

def generate_data():
    setup_dirs()
    metadata = []
    
    print("Downloading images...")
    
    # We will use Lorem Picsum or similar for reliability if Unsplash is tricky, 
    # but for "products" specific search is better. 
    # Let's try to use a rigorous unrelated image source or just placeholder logic if external network is restricted?
    # The user has internet access.
    # Let's use a simple list of hardcoded reliable URLs or a search API if available.
    # Since I don't have a Bing API key, I'll use a public placeholder service that supports keywords 
    # OR better: use the `file.py` logic but make it robust.
    # Actually, `file.py` used source.unsplash.com which is deprecated.
    # I will use `https://loremflickr.com/` which is good for keywords.
    
    image_id = 1
    
    for category in CATEGORIES:
        print(f"Processing category: {category}")
        for i in range(IMAGES_PER_CATEGORY):
            # loremflickr allows /width/height/keyword
            # We add a random parameter to avoid caching
            url = f"https://loremflickr.com/400/400/{category}?random={image_id}"
            filename = f"{image_id:03d}_{category}.jpg"
            
            if download_image(url, filename):
                metadata.append({
                    "id": image_id,
                    "filename": filename,
                    "category": category,
                    "title": f"Stylish {category.capitalize()} #{i+1}",
                    "url": f"/images/{filename}" # Relative path for frontend
                })
                print(f"  Downloaded {filename}")
                image_id += 1
                time.sleep(1) # Be nice to the server
            else:
                print(f"  Skipped {filename}")

    with open(METADATA_FILE, 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print(f"Done! Generated {len(metadata)} items.")

if __name__ == "__main__":
    generate_data()
