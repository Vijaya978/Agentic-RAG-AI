class RAGPipeline:

    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm

    def generate_answer(self, question):

        # retrieve documents
        docs = self.retriever.invoke(question)

        # combine retrieved context
        context = "\n".join([doc.page_content for doc in docs])

        # build prompt
        prompt = f"""
        Use the context to answer the question.
Context:
{context}

Question:
{question}

Instructions:
- Give a clear answer
- Maximum 5 sentences
- Do NOT generate code unless the question asks for code
"""

        # call LLM
        response = self.llm.invoke(prompt)

        return response