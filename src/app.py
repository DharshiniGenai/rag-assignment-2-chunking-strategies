import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# =====================
# LOAD API KEY
# =====================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ API KEY not found in .env file")

# =====================
# LOAD PDF
# =====================
loader = PyPDFLoader("sample.pdf")
docs = loader.load()

# =====================
# EMBEDDINGS
# =====================
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# =====================
# 3 CHUNKING METHODS
# =====================

fixed_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0
)

sliding_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

paragraph_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0,
    separators=["\n\n", "\n", ".", " "]
)

fixed_chunks = fixed_splitter.split_documents(docs)
sliding_chunks = sliding_splitter.split_documents(docs)
para_chunks = paragraph_splitter.split_documents(docs)

# =====================
# LLM (GROQ)
# =====================
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.3
)

# =====================
# PROMPT
# =====================
prompt = ChatPromptTemplate.from_template("""
You are an AI assistant.
Answer ONLY using the context below.

Context:
{context}

Question:
{question}

Answer clearly:
""")

# =====================
# FORMAT DOCS
# =====================
def format_docs(docs):
    return "\n\n".join([d.page_content for d in docs])

# =====================
# RAG PIPELINE (NO create_retrieval_chain)
# =====================
def build_rag(chunks):
    db = FAISS.from_documents(chunks, embeddings)
    retriever = db.as_retriever()

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain, retriever

# =====================
# RUN TEST
# =====================
def run_method(name, chunks, question):

    print("\n" + "=" * 60)
    print(f"METHOD: {name}")
    print("=" * 60)

    rag_chain, retriever = build_rag(chunks)

    answer = rag_chain.invoke(question)
    docs = retriever.invoke(question)

    print("\nQuestion:", question)
    print("\nAnswer:\n", answer)

    print("\nTop Retrieved Chunk:")
    print(docs[0].page_content[:500])
    print("-" * 50)

# =====================
# QUESTIONS
# =====================
questions = [
    "What is AI?",
    "Explain the main idea of the document",
    "What are key concepts mentioned?"
]

# =====================
# EXECUTION
# =====================
for q in questions:
    run_method("Fixed Chunking", fixed_chunks, q)
    run_method("Sliding Window", sliding_chunks, q)
    run_method("Paragraph Chunking", para_chunks, q)