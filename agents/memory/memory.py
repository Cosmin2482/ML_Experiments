from __future__ import annotations
from typing import List, Dict, Any
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import time

class VectorMemory:
    def __init__(self):
        self.store: List[Dict[str, Any]] = []
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = None

    def _rebuild(self):
        texts = [x["text"] for x in self.store] or [""]
        self.matrix = self.vectorizer.fit_transform(texts)

    def write(self, item: Dict[str, Any]) -> None:
        self.store.append(item)
        self._rebuild()

    def recall(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        if not self.store:
            return []
        q = self.vectorizer.transform([query])
        sims = (self.matrix @ q.T).toarray().ravel()
        recency = np.array([1.0 / (1.0 + (time.time() - x.get("ts", time.time()))) for x in self.store])
        scores = sims + 0.1 * recency
        idx = np.argsort(-scores)[:k]
        return [self.store[i] for i in idx.tolist()]
