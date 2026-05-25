from sentence_transformers import SentenceTransformer
import json
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

with open("app/data/medicines.json", "r") as f:
    medicines = json.load(f)

texts = [m["description"] for m in medicines]

embeddings = model.encode(texts)

def search_medicine(query):

    query_embedding = model.encode([query])[0]

    similarities = np.dot(embeddings, query_embedding)

    best_index = np.argmax(similarities)

    return medicines[best_index]