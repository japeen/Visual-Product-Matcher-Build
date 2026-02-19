
import requests
import os

# Use an image we know exists
image_path = os.path.join("data", "images", "001_sneakers.jpg")
url = "http://localhost:8000/search"

if os.path.exists(image_path):
    print(f"Testing with {image_path}...")
    try:
        with open(image_path, "rb") as f:
            files = {"file": f}
            response = requests.post(url, files=files)
            
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Success! Response JSON:")
            print(str(response.json())[:500] + "...")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Request Failed: {e}")
else:
    print(f"Image not found: {image_path}")
