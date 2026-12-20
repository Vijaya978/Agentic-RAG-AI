# from fastapi import FastAPI

# from src.config.config import Config
# from src.ingestion.document_processor import DocumentProcessor
# from src.vectorstore.vectorstore import VectorStore
# from src.rag.rag_pipeline import RAGPipeline

# app = FastAPI()

# config = Config()

# doc_processor = DocumentProcessor(
#     chunk_size=config.CHUNK_SIZE,
#     chunk_overlap=config.CHUNK_OVERLAP
# )

# vector_store = VectorStore()

# rag_pipeline = None


# @app.get("/")
# def home():

#     return {"message": "Agentic RAG API running"}


# @app.post("/ingest")
# def ingest():

#     global rag_pipeline

#     docs = doc_processor.process_urls(config.DEFAULT_URLS)

#     vector_store.add_documents(docs)

#     retriever = vector_store.vectorstore.as_retriever()

#     llm = config.get_llm()

#     rag_pipeline = RAGPipeline(retriever, llm)

#     return {"message": "Documents indexed successfully"}


# @app.get("/ask")
# def ask(question: str):

#     if rag_pipeline is None:
#         return {"error": "Please run /ingest first to load documents"}

#     answer = rag_pipeline.generate_answer(question)

#     return {"answer": answer}


from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from src.config.config import Config
from src.ingestion.document_processor import DocumentProcessor
from src.vectorstore.vectorstore import VectorStore
from src.rag.rag_pipeline import RAGPipeline

app = FastAPI()

# static and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

config = Config()

doc_processor = DocumentProcessor(
    chunk_size=config.CHUNK_SIZE,
    chunk_overlap=config.CHUNK_OVERLAP
)

vector_store = VectorStore()

rag_pipeline = None


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/ingest")
def ingest():
    global rag_pipeline

    docs = doc_processor.process_urls(config.DEFAULT_URLS)

    vector_store.add_documents(docs)

    retriever = vector_store.vectorstore.as_retriever()

    llm = config.get_llm()

    rag_pipeline = RAGPipeline(retriever, llm)

    return {"message": "Documents indexed successfully"}


@app.get("/ask")
def ask(question: str):

    if rag_pipeline is None:
        return {"answer": "Please click INGEST first to load documents."}

    response = rag_pipeline.generate_answer(question)

    # return  {"answer": response.content}
    return {
        "answer": response.content.strip()
    }