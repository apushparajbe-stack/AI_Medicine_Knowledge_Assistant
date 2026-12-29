from pathlib import Path
import json
from sentence_transformers import SentenceTransformer
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "chunks.json"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

class MedicineKnowledgeBase:
    def __init__(self):
        if not DATA_PATH.exists():
            raise FileNotFoundError("Knowledge base not built. Run: python -m app.ingest")
        self.chunks = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        self.model = SentenceTransformer(MODEL_NAME)
        texts = [item["text"] for item in self.chunks]
        self.embeddings = self.model.encode(texts, normalize_embeddings=True, show_progress_bar=False)

    def search(self, query: str, top_k: int = 5):
        query_vector = self.model.encode([query], normalize_embeddings=True)[0]
        scores = np.dot(self.embeddings, query_vector)
        indices = np.argsort(scores)[::-1][:top_k]
        return [{**self.chunks[int(i)], "score": float(scores[int(i)])} for i in indices]
