import pickle
import numpy as np
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = pickle.load(open(os.path.join(BASE_DIR, "model.pkl"), "rb"))
le = pickle.load(open(os.path.join(BASE_DIR, "label_encoder.pkl"), "rb"))

from crop_info import CROP_MARKET_WEIGHTS

def get_top3(input_data):
    probs = model.predict_proba([input_data])[0]
    classes = le.inverse_transform(np.arange(len(probs)))
    
    weighted_probs = probs.copy()
    for i, crop in enumerate(classes):
        weight = CROP_MARKET_WEIGHTS.get(crop, 1.0)
        weighted_probs[i] *= weight
        
    top3_idx = np.argsort(weighted_probs)[-3:][::-1]
    
    crops = classes[top3_idx]
    scores = probs[top3_idx]
    return list(zip(crops, scores))