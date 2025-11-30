import faiss
import numpy as np

class FaissIndex:
    def __init__(self, dimension):
        
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.text_data = []  

    def add(self, embeddings, texts):
        
        embeddings = np.array(embeddings).astype("float32")
        self.index.add(embeddings)

        
        self.text_data.extend(texts)

    def search(self, query_embedding, top_k=3):
        
        query_embedding = np.array(query_embedding).astype("float32").reshape(1, -1)
        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.text_data):
                results.append({
                    "text": self.text_data[idx],
                    "distance": float(distances[0][i])
                })

        return results
