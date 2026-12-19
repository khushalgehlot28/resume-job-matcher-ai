"""TF-IDF vectorizer + cosine similarity, implemented from scratch (stdlib only)."""
import math
from collections import Counter
from .text import tokenize
class TfidfVectorizer:
    """Smoothed IDF: idf = ln((1+N)/(1+df)) + 1. Vectors are L2-normalized dicts."""
    def __init__(self): self.idf={}; self.vocabulary=set()
    def fit(self,documents):
        docs=[tokenize(d) for d in documents]
        if not docs: raise ValueError("at least one document is required")
        df=Counter()
        for tokens in docs: df.update(set(tokens))
        n=len(docs)
        self.idf={t:math.log((1+n)/(1+c))+1.0 for t,c in df.items()}
        self.vocabulary=set(self.idf); return self
    def transform_one(self,document):
        tokens=tokenize(document)
        if not tokens: return {}
        counts=Counter(t for t in tokens if t in self.idf)
        vec={t:(c/len(tokens))*self.idf[t] for t,c in counts.items()}
        norm=math.sqrt(sum(v*v for v in vec.values()))
        return {t:v/norm for t,v in vec.items()} if norm else {}
    def fit_transform(self,documents):
        docs=list(documents); self.fit(docs); return [self.transform_one(d) for d in docs]
def cosine_similarity(a,b):
    """Cosine of two sparse dict vectors; 0.0 if either is empty."""
    if not a or not b: return 0.0
    if len(a)>len(b): a,b=b,a
    dot=sum(v*b.get(t,0.0) for t,v in a.items())
    na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return max(0.0,min(1.0,dot/(na*nb))) if na and nb else 0.0
