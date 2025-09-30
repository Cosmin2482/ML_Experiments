from typing import Dict, Any, List
import os, glob
from sklearn.feature_extraction.text import TfidfVectorizer

class LocalRetriever:
    def __init__(self, root: str):
        self.files = sorted(glob.glob(os.path.join(root, "*.txt")))
        self.docs = []
        for fp in self.files:
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                self.docs.append(f.read())
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.docs) if self.docs else None

    def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        if not self.docs:
            return []
        q = self.vectorizer.transform([query])
        sims = (self.matrix @ q.T).toarray().ravel()
        idx = sims.argsort()[::-1][:k]
        res = []
        for i in idx:
            res.append({"path": self.files[i], "score": float(sims[i])})
        return res
