# Technical Approach

## Architecture
The solution follows a decoupled **client-server architecture**:
- **Backend (FastAPI)**: Handles core logic, including image processing and similarity matching.
- **Frontend (React)**: Provides a responsive, interactive UI for image uploads and result visualization.

## Visual Matching Logic
I utilized a **content-based filtering** approach:
1.  **Feature Extraction**: A pre-trained **ResNet50** model (minus the classification layer) extracts a 2048-dimensional feature vector from each image, capturing high-level visual patterns (shapes, textures).
2.  **Color Analysis**: K-Means clustering extracts dominant color palettes to supplement visual features.
3.  **Similarity Seach**: When a user uploads an image, the system computes the **Cosine Similarity** between its feature vector and the pre-computed database vectors. This ensures matches are based on visual content, not just keywords.

## implementation Details
- **Data**: A script generates a test dataset of ~50 images.
- **Optimization**: Feature vectors are computed once on startup (or during data generation) to ensure <100ms search query performance.
- **UI/UX**: Tailwind CSS ensures mobile responsiveness and a clean aesthetic.
