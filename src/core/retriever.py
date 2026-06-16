from src.core.embeddings import embedding_model


class Retriever:

    def __init__(self, vector_store):
        self.vector_store = vector_store

    def retrieve(self, query, k=3):

        query_embedding = embedding_model.encode(query)

        results = self.vector_store.search(
            query_embedding,
            k
        )

        return results