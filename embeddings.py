#  # utils/embeddings.py
# from sentence_transformers import SentenceTransformer, util

# class EmbeddingService:
#     def __init__(self, model_name="all-MiniLM-L6-v2"):
#         self.model = SentenceTransformer(model_name)

#     def embed(self, texts):
#         return self.model.encode(texts, convert_to_tensor=True)

#     def semantic_similarity(self, text_a, text_b):
#         # Returns cosine in [-1,1]
#         a = self.model.encode([text_a], convert_to_tensor=True)
#         b = self.model.encode([text_b], convert_to_tensor=True)
#         cos = util.cos_sim(a, b).item()
#         return cos

# utils/embeddings.py
from sentence_transformers import SentenceTransformer, util

class EmbeddingService:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        """
        Encode a list of texts into embeddings (tensor).
        """
        return self.model.encode(texts, convert_to_tensor=True)

    def semantic_similarity(self, text_a, text_b, normalize=False):
        """
        Compute cosine similarity between two texts.
        
        Args:
            text_a (str): first text
            text_b (str): second text
            normalize (bool): if True, convert cosine from [-1,1] to [0,1]
        
        Returns:
            float: cosine similarity (raw or normalized)
        """
        a = self.model.encode([text_a], convert_to_tensor=True)
        b = self.model.encode([text_b], convert_to_tensor=True)
        cos = util.cos_sim(a, b).item()  # in [-1, 1]

        if normalize:
            return max((cos + 1.0) / 2.0, 0.0)  # ensures non-negative
        return cos

