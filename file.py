# import streamlit as st
# import numpy as np
# from PIL import Image
# import torch
# import torchvision.models as models
# import torchvision.transforms as transforms
# from sklearn.metrics.pairwise import cosine_similarity
# from sklearn.cluster import KMeans
# import requests
# from io import BytesIO
# # import concurrent.futures
# from typing import List, Dict

# class EnhancedVisualMatcher:
#     "Enhanced Visual Matching with color and shape analysis"

#     def __init__(self):
#         self.device = torch.device("cude" if torch.cuda.is_available() else "cpu")
#         self.model = self._load_model()
#         self.tranform = self._get_tranform()
    
#     def _load_model(self):
#         "Load pre-trained RestNet50"
#         model = models.resnet50(weights = models.ResNet50_Weights.DEFAULT)
#         model= torch.nn.Sequential(*list(model.children())[:-1])
#         model.eval()
#         return model

#     def _get_tranform(self):
#         return tranforms.Compose([
#             tranforms.Resize((224,224)),
#             tranforms.ToTensor(),
#             tranforms.Normalize(
#                 mean=[0.485, 0.456, 0.406],
#                 std = [0.229, 0.224, 0.225]
#             )
#         ])

#     def extract_features(self, image):
#         "Extract 2048-dimensional visual features from image"
#         if isinstance(image, str) and image.startswith("http"):
#             response = requests.get(image, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
#             image = Image.open(BytesIO(response.content)).convert("RGB")
#         elif not isinstance(image,Image.Image):
#             image = Image.open(image).convert("RGB")
#         else:
#             image = image.convert("RGB")

#         img_tensor = self.tranform(image).unsqueeze(0).to(self.device)

#         with torch.no_grad():
#             features = self.model(img_tensor)

#         return features.squeeze().cpu().numpy(), image

#     def get_color_pallete(self,image: Image.Image, num_colors=5):
#         "Extract dominant colors using K-means clustering"
#         img=image.resize((100,100))
#         pixels = np.array(img).reshape(-1,3)

#         kmeans= KMeans(n_cluster=num_colors, random_state=42, n_init=10)
#         kmeans.fit(pixels)

#         colors = kmeans.cluster_centers_.astype(int)
#         counts = np.bincount(kmeans.labels_)

#         sorted_indices = np.argsort(-counts)
#         return[tuple(colors[i]) for i in sorted_indices]

#     def cosine_similarity(self, colors1, colors2):
#         "Calculate color pallete similarity"
#         total_dist = 0
#         for c1 in colors1[:3]:
#             min_dist = min([np.linalg.norm(np.array(c1) -np.array(c2)) for c2 in colors2[:3]])
#             total_dist+=min_dist

#         max_dist = 255 * np.sqrt(3)*3
#         return 1 -(total_dist/ max_dist)

#     def analyze_match(self, query_image, candidate_url):
#         "Deep visual color analysis"

#         try:
#             query_features, query_img = self.extract_features(query_image)
#             candidate_features, candidate_img = self.extract_features(candidate_url)

#             #visual simialrity

#             query_features = query_features.reshape(1,-1)
#             candidate_features = candidate_features.reshape(1,-1)
#             visual_similarity = cosine_similarity(query_colors, candidate_features)[0][0]

#             #color similarity
#             query_colors = self.get_color_palette(query_img)
#             candidate_colors = self.get_color_palette(candidate_img)
#             color_sim = self.color_similarity(query_colors, candidate_colors)

#             #weighted overall score
#             overall_score = (visual_similarity *0.7)+  (color_sim *0.3)

#             return {
#                 "visual_similarity": visual_similarity,
#                 "color_similarity": color_sim,
#                 "overall_score": overall_score,
#                 "query_colors": query_colors,
#                 "candidate_colors": candidate_colors
#             }
#         except Exception as e:
#             return None

#     def compare_images(self, query_image, candidate_images: List[Dict]):
#         """Compare query image with candidates
#         Return List of (index, similarity, image_data) tuples
#         """
#         # query_features = self.extract_features(query_image).reshape(1,-1)

#         results = []
#         for idx, candidate in enumerate(candidate_images):
#             analysis = self.analyze_match(query_image, candidate["url"])
#             if analysis:
#             # try:
#             #     #extract features from candidate
#             #     candidate_features = self.extract_features(candidate["url"]).reshape(1,-1)

#             #     #calculate similarity
#             #     similarity = cosine_similarity(query_features, candidate_features)[0][0]
#                 results.append({
#                     "index":idx,
#                     # "similarity": similarity,
#                     "title": candidate["title"],
#                     "url": candidate["url"],
#                     "source": candidate.get("source", "web")
#                     "overall_score": analysis["overall_score"]
#                     "visual_similarity": analysis["visual_similarity"]
#                     "color_similarity": analysis["color_similarity"]
#                     "colors": analysis["candidate_colors"]
#                     "image": analysis["candidate_image"]
#                 })
#             # except Exception as e:
#             #     #skip failed images
#             #     continue 

#         results.sort(key = lambda x: x["overall_score"], reverse=True)
#         return results

# #web image search functions
# def search_web_images(query: str, num_results: int = 30) -> List[Dict]:
#     "Search multiple sources for diverse results"
#     results = []

#     #unsplash provides for images based on search terms
#     for i in range(num_results):
#         url = f"https://source.unsplash.com/800x800/?{query.replace(" ",",")}&sig={i}"
#         results.append({
#             "title": f"{query} - Result {i+1}",
#             "url": url,
#             "source": "Unsplash"
#         })
#     return results

# #streamlit app

# st.set_page_config(
#     page_title = "Enhanced  Visual Matcher",
#     layout = "wide"
# )

# @st.cache_resource
# def get_matcher():
#     return EnhancedVisualMatcher()

# def display_color_palette(colors):
#     "display color swatchers"
#     cols=st.columns(len(colors))
#     for i, color in enumerate(colors):
#         with cols[i]:
#             color_hex = "#{:02x}{:02x}{:02x}".format(*color)
#             st.markdown(
#                 f'<div style="background-color: {color_hex}; height: 40px; border-radius: 5px; border: 1px solid #ddd;"></div>',
#                 unsafe_allow_htmk=True
#             )

# def main():
#     st.title("Visual Product Manager")
#     st.markdown("**Better than Google:** Analyze actual visual similarity using AI, not just keywords")
    
#     matcher = get_matcher()

#     #sidebar
#     with st.sidebar:
#         st.header("Why Better than google?")
#         st.markdown(""" **Google Image Search:**
#         - Searches by text labels
#         - Keyword-based results
#         - Shows what's *tagged* similarly
        
#         **This Tool:**
#         - ✅ Deep learning visual analysis
#         - ✅ 2048-dimensional feature extraction
#         - ✅ Color palette matching
#         - ✅ Shape & pattern recognition
#         - ✅ Finds items that LOOK similar
#         - ✅ No labels needed
        
#         **Example:**
#         - Google: "red shoes" → All labeled red shoes
#         - This: Upload red Nike → Shoes that actually LOOK like yours
#         """)

#         st.markdown("---")
#         st.markdown(f"**Device:** {matcher.device}")
#         st.markdown("**Model:** RestNet50 (ImageNet)")

#         #Main UI
#         col1, col2 = st.columns ([1,1])

#         with col1:
#             st.subheader("Your Product Image")

#             upload_method = st.radio("How to uploaf: ", ["Upload File", "Image URL"], horizontal = True)

#             query_image=None

#             if upload_method == "Upload File":
#                 uploaded_file = st.file_upholder("Choos image", type=["jpg", "jpeg", "png", "webp"])
#                 if uploaded_file:
#                     query_image = Image.open(uploaded_file).convert("RGB")
#                 else:
#                     image_url = st.text_input("Paste image URL:", placeholder = "https://example.com/image.jpg")
#                     if image_url:
#                         try:
#                             response = requests.get(image_url,timeout = 10)
#                             query_image = Image.open(BytesIO(response.content)).convert("RGB")
#                         except:
#                             st.error("Could not load image from url")

#                     if query_image:
#                         st.image(query_image, use_container_width=True)

#                         with st.spinner("Analyzing colors...."):
#                             query_colors = matcher.get_color_palette(query_image)
#                             st.markdown("**Dominant Colors:**")
#                             display_color_palette(query_colors)

#                         with col2:
#                             st.subheader("Search Parameters")

#                             search_query = st.text_input(
#                                 "Product category (broad):",
#                                 placeholder = "e.g. , sneakers, watchers, bags, sunglasses",
#                                 help = "Enter general category - AI will find visual mathcers"
#                             )
#                             col_a, col_b = st.columns(2)
#                             with col_a:
#                                 num_Search = st.slider("Web reults to analyze:", 10,50,30)
#                             with col_b:
#                                 top_matches = st.slider("show top matchers:",3,10,5)

#                             search_btn = st.button("Find visual matchers", type= "primary", use_container_width = True)

#                             if search_btn and search_query:

#                                 with st.spinner(f"Searching web for '{search_query}'..."):
#                                     candidates = search_web_images(search_query, num_search)

#                                 st.success(f"Found {len(candidates)} candidates")

#                                 progress = st.progress(0)
#                                 status = st.empty()

#                                 with st.spinner("Running deep visual analysis (this beats Google!)..."):
#                                     status.text(f"Analyzing{len(candidates)} images with AI...")
#                                     matches = matcher.compare_images(query_image, candidates)
#                                     progress.progress(100)

#                                 progress.empty()
#                                 status.empty()

#                                 if matches:
#                                     st.markdown("---")
#                                     st.header(f"Top {min(top_matches, len(matches))} Visul Matches")

#                                     st.caption("*Ranked by visual similarity, not keywords*")

#                                     for i, match in enumerate(matches[:top_matches]):
#                                         with st.container():
#                                             st.markdown(f"### #{i+1} Match")

#                                             col_img, col_info = st.columns([1,1])

#                                             with col_img:
#                                                 st.image(match["image"], use_container_width= True)
#                                                 st.markdown("**Colors in this match:**")
#                                                 display_color_palette(match["colors"][:5])

#                                             with col_info:
#                                                 #Score
#                                                 st.metric("Overall Match Score", f"{match["overall_score"]:.1%}")

#                                                 #breakdown
#                                                 st.markdown("**Why it matched:**")
#                                                 st.progress(match["visual_similarity"], text = f"Visual Features: {match["visual_similarity"]:.1%}")
#                                                 st.progress(match["color_similarity"], text = f"Color Match: {match["color_similarity"]:.1%}")

#                                                 st.caption(f"Source: {match["source"]}")

#                                                 if match["overall_score"]>0.75:
#                                                     st.success("Excellent match!")
#                                                 elif match["overall_score"]>0.6:
#                                                     st.info("Good similarity")
#                                                 else:
#                                                     st.warning("Moderate match")

#                                             st.divider()
#                                     else:
#                                         st.error("No matches found")

#                                 elif search_btn:
#                                     if not query_image:
#                                         st.warning("Please upload an image first")
#                                     if not search_query:
#                                         st.warning("Please enter a search term")

#                                 #help section
#                                 with st.expander("How this beats google image search"):
#                                     col_a, col_b = st.columns(2)

#                                     with col_a:
#                                         st.markdown("###Google Approach")
#                                         st.markdown("""
#                                         1. Searches by text/keywords
#                                         2. OCR text in images
#                                         3. Image metadata/tags
#                                         4. Shows what's *labeled* similarly
#                                         5. Keyword matching
            
#                                         **Limitation:** Can't truly "see"
#                                         """
#                                         )

#                                     with col_b:
#                                         st.markdown("###This tool's Approach")
#                                         st.markdown("""
#                                         1. Deep CNN feature extraction
#                                         2. 2048-dimensional analysis
#                                         3. Color palette clustering
#                                         4. Cosine similarity matching
#                                         5. Visual appearance ranking
            
#                                         **Advantage:** Actually analyzes pixels
#                                         """
#                                         )

#                                     st.markdown("---")
#                                     st.markdown("###Real Examples")
#                                     st.narkdown("""
#                                     **Example 1: Unlabeled Product**
#                                     - Google: Needs brand name or description
#                                     - This: Just upload → Finds visually similar items
        
#                                     **Example 2: Exact Color Match**
#                                     - Google: "Navy blue watch" → All navy watches (various shades)
#                                     - This: Upload your watch → Matches exact color tone
        
#                                     **Example 3: Style Matching**
#                                     - Google: Need to describe style ("minimalist watch")
#                                     - This: Upload → Finds similar aesthetic automatically
#                                     """)

# if __name__ =="__main__":
#     main()