import pandas as pd
import numpy as np
import pickle
from lime.lime_tabular import LimeTabularExplainer
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "../../Crop_recommendation.csv"))
MODEL_PATH = os.path.abspath(os.path.join(BASE_DIR, "../models/model.pkl"))
LE_PATH = os.path.abspath(os.path.join(BASE_DIR, "../models/label_encoder.pkl"))

df = pd.read_csv(CSV_PATH)

X = df.drop("label", axis=1)

model = pickle.load(open(MODEL_PATH, "rb"))
le = pickle.load(open(LE_PATH, "rb"))

explainer = LimeTabularExplainer(
    training_data=X.values,
    feature_names=X.columns.tolist(),
    class_names=le.classes_.tolist(),
    mode="classification"
)

def explain_predictions(input_data, top_n=3):
    exp = explainer.explain_instance(
        np.array(input_data),
        model.predict_proba,
        num_features=5,
        top_labels=top_n
    )
    
    explanations = {}
    for label_idx in exp.top_labels:
        crop_name = le.inverse_transform([label_idx])[0]
        exps = exp.as_list(label=label_idx)
        explanations[crop_name] = [(rule, round(float(weight), 3)) for rule, weight in exps]
        
    return explanations