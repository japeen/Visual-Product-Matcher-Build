
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import shutil
import os
import uvicorn
from contextlib import asynccontextmanager
from PIL import Image
from io import BytesIO

# Import our matcher
# We need to ensure we can import from the same directory
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from matcher import ProductMatcher

# Initialize matcher globally
matcher = ProductMatcher()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load data on startup
    print("Loading product database...")
    import json
    
    # Adjust paths - we are in backend/, data is in ../data/
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    images_dir = os.path.join(data_dir, "images")
    metadata_file = os.path.join(data_dir, "metadata.json")
    
    if os.path.exists(metadata_file):
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
            
        print(f"Found {len(metadata)} items in metadata.")
        
        for item in metadata:
            image_path = os.path.join(images_dir, item["filename"])
            if os.path.exists(image_path):
                try:
                    product_id = str(item["id"])
                    # Use the matcher instance to add product
                    # This computes features on startup - might be slow but safe for 50 items
                    matcher.add_product(product_id, image_path, item)
                except Exception as e:
                    print(f"Error loading {item['filename']}: {e}")
            else:
                print(f"Image not found: {image_path}")
        
    print(f"Database loaded with {len(matcher.products)} products.")
    yield
    print("Shutting down...")

app = FastAPI(title="Visual Product Matcher API", lifespan=lifespan)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
# We need absolute path for safety
static_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "images")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)
app.mount("/images", StaticFiles(directory=static_dir), name="images")

@app.get("/")
def read_root():
    return {"message": "Visual Product Matcher API is running"}

@app.post("/search")
async def search_products(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(BytesIO(contents)).convert("RGB")
        
        # We need to make sure the matcher is populated.
        # Since we skipped loading in lifespan for now, let's just populate if empty?
        # A better way for this assignment:
        # Load features from disk if available, else compute.
        # Let's add a populate method to Matcher.
        
        results = matcher.search(image, top_k=10)
        
        # Format results
        formatted_results = []
        for res in results:
            product = res["product"]
            formatted_results.append({
                "id": product["id"],
                "score": res["score"],
                "title": product["metadata"]["title"],
                "category": product["metadata"]["category"],
                "image_url": f"http://localhost:8000/images/{product['metadata']['filename']}",
                "color_palette": product["palette"]
            })
            
        return {"results": formatted_results}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def start():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    start()
