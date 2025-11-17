"""
Embeddings estáticos (Word2Vec) con gensim.
"""
from typing import List, Iterable
from gensim.models import Word2Vec

def train_word2vec(tokenized_texts: Iterable[List[str]],
                   vector_size: int = 100,
                   window: int = 5,
                   min_count: int = 5,
                   workers: int = 4,
                   sg: int = 1) -> Word2Vec:
    model = Word2Vec(
        sentences=tokenized_texts,
        vector_size=vector_size,
        window=window,
        min_count=min_count,
        workers=workers,
        sg=sg,
        epochs=5,
    )
    return model

def oov_rate(model: Word2Vec, tokens: List[str]) -> float:
    vocab = set(model.wv.index_to_key)
    if not tokens:
        return 0.0
    oov = sum(1 for t in tokens if t not in vocab)
    return oov / len(tokens)
