



# Visual Product Matcher

A full-stack web application that allows users to find visually similar products using AI-powered image analysis.

## 🚀 Features

- **Visual Search**: Upload any product image to find visually similar items.
- **AI-Powered**: Uses **ResNet50** (a deep learning model) to extract 2048-dimensional feature vectors.
- **Color Analysis**: Extracts and matches dominant color palettes.
- **Fast Performance**: Pre-computed feature embeddings for instant search results.
- **Modern UI**: Responsive design built with React and Tailwind CSS.

## 🛠️ Tech Stack

- **Backend**: Python, FastAPI, PyTorch, Scikit-learn
- **Frontend**: React (Vite), Tailwind CSS, Lucide React
- **Data**: Simulated database of ~50 products (auto-generated)

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 18+

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
# Starts the API at http://localhost:8000
python -m uvicorn main:app --reload
```
*Note: The first run will verify/download the product dataset.*

### 2. Frontend Setup
```bash
cd frontend
npm install
# Starts the UI at http://localhost:5173
npm run dev
```

### 3. Quick Start (Windows)
Simply double-click the **`start_app.bat`** script in the root directory to launch both servers.

## 📂 Project Structure

- `backend/`: FastAPI application and AI logic (`matcher.py`).
- `frontend/`: React source code.
- `data/`: Product images and metadata (`metadata.json`).
- `scripts/`: Utilities for data generation.



## �📝 License
MIT License
