from sentence_transformers import SentenceTransformer
import json
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

with open("app/data/symptoms.json", "r") as f:
    symptoms = json.load(f)

texts = [s["description"] for s in symptoms]

embeddings = model.encode(texts)

def match_symptom(query):

    query_embedding = model.encode([query])[0]

    similarities = np.dot(embeddings, query_embedding)

    best_index = np.argmax(similarities)

    return symptoms[best_index]