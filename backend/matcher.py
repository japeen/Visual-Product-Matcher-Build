
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
from io import BytesIO
import requests
from typing import List, Dict, Tuple

class ProductMatcher:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = self._load_model()
        self.transform = self._get_transform()
        self.products = [] # List of dicts {id, features, color_palette, metadata}

    def _load_model(self):
        # Load ResNet50, remove classification layer
        model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
        model = torch.nn.Sequential(*list(model.children())[:-1])
        model.eval()
        return model.to(self.device)

    def _get_transform(self):
        return transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])

    def extract_features(self, image: Image.Image) -> np.ndarray:
        if image.mode != "RGB":
            image = image.convert("RGB")
        
        img_tensor = self.transform(image).unsqueeze(0).to(self.device)
        
        with torch.no_grad():
            features = self.model(img_tensor)
        
        return features.squeeze().cpu().numpy()

    def get_color_palette(self, image: Image.Image, num_colors=5) -> List[Tuple[int, int, int]]:
        img = image.resize((100, 100))
        pixels = np.array(img).reshape(-1, 3)
        
        if len(pixels) < num_colors:
            return []

        kmeans = KMeans(n_clusters=num_colors, random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        colors = kmeans.cluster_centers_.astype(int)
        counts = np.bincount(kmeans.labels_)
        
        sorted_indices = np.argsort(-counts)
        # Convert to Python int/list for JSON serialization
        return [tuple(map(int, colors[i])) for i in sorted_indices]

    def add_product(self, product_id: str, image_path: str, metadata: dict):
        try:
            image = Image.open(image_path).convert("RGB")
            features = self.extract_features(image)
            palette = self.get_color_palette(image)
            
            self.products.append({
                "id": product_id,
                "features": features,
                "palette": palette,
                "metadata": metadata,
                "image_path": image_path
            })
        except Exception as e:
            print(f"Error adding product {product_id}: {e}")

    def search(self, query_image: Image.Image, top_k=5) -> List[Dict]:
        query_features = self.extract_features(query_image)
        results = []

        for product in self.products:
            # Cosine similarity for features
            # (A . B) / (|A| * |B|)
            # Features are essentially vectors.
            
            sim = np.dot(query_features, product["features"]) / (
                np.linalg.norm(query_features) * np.linalg.norm(product["features"])
            )
            
            results.append({
                "product": product,
                "score": float(sim)
            })
        
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]
