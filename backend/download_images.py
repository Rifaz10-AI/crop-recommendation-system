import os
import requests
import time

CROP_WIKI_MAP = {
    'apple': 'Apple',
    'banana': 'Banana',
    'blackgram': 'Vigna_mungo',
    'chickpea': 'Chickpea',
    'coconut': 'Coconut',
    'coffee': 'Coffee_bean',
    'cotton': 'Cotton',
    'grapes': 'Grape',
    'jute': 'Jute',
    'kidneybeans': 'Kidney_bean',
    'lentil': 'Lentil',
    'maize': 'Maize',
    'mango': 'Mango',
    'mothbeans': 'Vigna_aconitifolia',
    'mungbean': 'Mung_bean',
    'muskmelon': 'Muskmelon',
    'orange': 'Orange_(fruit)',
    'papaya': 'Papaya',
    'pigeonpeas': 'Pigeon_pea',
    'pomegranate': 'Pomegranate',
    'rice': 'Rice',
    'watermelon': 'Watermelon'
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, '../frontend/static/images/crops')

if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)

print("Starting to download Wikipedia main images...")

for crop, wiki_title in CROP_WIKI_MAP.items():
    file_path = os.path.join(IMAGE_DIR, f"{crop}.jpg")
    
    # Skip if already exists
    if os.path.exists(file_path):
        print(f"[{crop}] Already exists.")
        continue
        
    try:
        url = f"https://en.wikipedia.org/w/api.php?action=query&prop=pageimages&format=json&piprop=original&titles={wiki_title}"
        headers = {'User-Agent': 'CropApp/1.0 (https://localhost; python-requests)'}
        res = requests.get(url, headers=headers, timeout=10).json()
        
        pages = res.get("query", {}).get("pages", {})
        found = False
        for k, v in pages.items():
            if "original" in v:
                img_url = v["original"]["source"]
                img_data = requests.get(img_url, headers=headers, timeout=10).content
                with open(file_path, "wb") as f:
                    f.write(img_data)
                print(f"[{crop}] Downloaded successfully from {img_url}")
                found = True
                break
        
        if not found:
            print(f"[{crop}] WARNING: No original image found for title {wiki_title}.")
            
    except Exception as e:
        print(f"[{crop}] ERROR: {e}")
        
    time.sleep(0.5) 

print("Done downloading images!")
