"""
Vectorización TF-IDF con scikit-learn.
"""
from typing import List, Tuple
import scipy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

def build_tfidf(texts: List[str],
                ngram_range=(1,2),
                min_df=3,
                max_df=0.9,
                lowercase=True,
                max_features=None) -> Tuple[Pipeline, "scipy.sparse.csr_matrix"]:
    vect = TfidfVectorizer(ngram_range=ngram_range,
                           min_df=min_df,
                           max_df=max_df,
                           lowercase=lowercase,
                           max_features=max_features)
    X = vect.fit_transform(texts)
    return vect, X
