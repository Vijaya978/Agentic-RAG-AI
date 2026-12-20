from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

class VectorStore:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = None


    def add_documents(self, docs):

        self.vectorstore = FAISS.from_documents(
            docs,
            self.embeddings
        )


    def similarity_search(self, query):

        return self.vectorstore.similarity_search(query)