from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

class DocumentProcessor:

    def __init__(self, chunk_size=500, chunk_overlap=50):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def process_urls(self, urls):

        docs = []

        for url in urls:
            loader = WebBaseLoader(url)
            docs.extend(loader.load())

        split_docs = self.splitter.split_documents(docs)

        return split_docs