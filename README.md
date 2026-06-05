# 🔍 Hybrid Search RAG System (BM25 + Vector Search)

🚀 Built as a beginner-friendly implementation of a **Hybrid Retrieval-Augmented Generation (RAG) system** using Python, FAISS, BM25, Hugging Face Embeddings, and Groq LLM

An educational AI project that demonstrates how modern search systems combine **keyword-based retrieval (BM25)** and **semantic search (vector embeddings)** to improve answer accuracy and relevance.

This project shows how real-world AI systems like enterprise search engines, ChatGPT-style assistants, and document QA systems go beyond simple vector search by combining multiple retrieval strategies.

---

## 📖 Project Overview

The Hybrid Search RAG project is designed to help beginners understand how  **advanced retrieval systems work in real-world AI applications** .

Traditional RAG systems use only vector similarity search, which understands meaning but sometimes misses exact keywords. On the other hand, keyword search (BM25) is good at exact matching but fails with semantic meaning.

This project combines both approaches:

➡️ **Vector Search (FAISS)** → understands meaning

➡️ **BM25 Search** → understands keywords

➡️ **Hybrid Search** → combines both results intelligently

The system compares all three methods to show how hybrid retrieval improves accuracy and reduces missing or irrelevant results.

This is exactly how modern search engines and enterprise AI systems achieve high-quality retrieval.

---

## ✨ Features

The project demonstrates the complete hybrid RAG pipeline including:

PDF document loading and text extraction

Text chunking using RecursiveCharacterTextSplitter

Vector embedding generation using Sentence Transformers

Keyword-based retrieval using BM25 algorithm

Vector similarity search using FAISS

Hybrid merging of retrieval results

LLM-based answer generation using Groq API

Comparison between retrieval methods

Top retrieved chunk visualization

Beginner-friendly AI search system

The system clearly shows how combining two retrieval techniques improves answer quality.

---

## 🧠 Technologies Used

This project combines Python, NLP, and Information Retrieval techniques.

### Main Technologies

* Python
* LangChain
* FAISS Vector Database
* BM25 (Rank-BM25)
* Hugging Face Embeddings
* Groq API (Llama 3.1 / Llama 3.3)
* Sentence Transformers
* PyPDFLoader

### Python Concepts Used

* File handling
* Text preprocessing
* Tokenization
* Ranking algorithms
* Vector similarity search
* Hybrid scoring logic
* API integration
* NLP pipeline design

---

## ⚙️ How the Project Works

The system first loads a PDF document and splits it into smaller chunks for processing.

Each chunk is used in two different retrieval systems:

### 1️⃣ Vector Search (FAISS)

* Converts text into embeddings
* Finds semantically similar chunks

### 2️⃣ BM25 Search

* Tokenizes text
* Finds keyword matches using frequency scoring

---

### 🔄 Hybrid Search Process

When a user asks a question:

1. Query is sent to both BM25 and FAISS
2. Both systems return top relevant chunks
3. Results are merged together
4. Duplicate chunks are removed
5. Final context is created
6. Context is sent to LLM (Groq)
7. Final answer is generated

---

### 🎯 Why Hybrid Search is Better

* Vector search understands meaning but may miss exact words
* BM25 catches exact keyword matches but misses context
* Hybrid search combines both → better accuracy

---

## 📥 Input

The system uses:

### PDF File

* `sample.pdf`

### Example Questions

| Question                         | Purpose                   |
| -------------------------------- | ------------------------- |
| What is AI?                      | Basic concept retrieval   |
| Explain machine learning         | Semantic + keyword search |
| What are key concepts mentioned? | Hybrid comparison         |

---

## 🗺️ Example Output

C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 4998.36it/s]

============================================================
METHOD: Fixed Chunking
======================

Question: What is AI?

Answer:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, education, transportation, finance, and
entertainment.

🤖 Machine Learning
-------------------

============================================================
METHOD: Sliding Window
======================

Question: What is AI?

Answer:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, education, transportation, finance, and
entertainment.

🤖 Machine Learning
-------------------

============================================================
METHOD: Paragraph Chunking
==========================

Question: What is AI?

Answer:
 AI stands for Artificial Intelligence, which is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence, such as learning from experience, understanding natural language, recognizing patterns, solving problems, and making decisions.

Top Retrieved Chunk:
🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, education, transportation, finance, and
entertainment.

🤖 Machine Learning
Machine Learning is a subset
----------------------------

============================================================
METHOD: Fixed Chunking
======================

Question: Explain the main idea of the document

Answer:
 The main idea of the document is to explain various concepts related to Artificial Intelligence (AI), its subsets, and their applications. It covers topics such as Deep Learning, Machine Learning, and their uses in real-world scenarios, including healthcare, education, transportation, finance, and entertainment.

Top Retrieved Chunk:
However, ethical concerns such as job displacement and data privacy must also be
considered.

🤖 WHY THIS CONTENT IS PERFECT
This PDF is ideal because:
✔ Has multiple sections
✔ Has paragraph structure
✔ Has repeated concepts in different forms
✔ Works well for chunking comparison
✔ Gives clear retrieval differences
------------------------------------

============================================================
METHOD: Sliding Window
======================

Question: Explain the main idea of the document

Answer:
 The main idea of the document is that Artificial Intelligence (AI) is a rapidly evolving field that has numerous applications and benefits, but also raises important ethical concerns, such as job displacement and data privacy.

Top Retrieved Chunk:
AI will continue to improve efficiency, reduce human workload, and create new job
opportunities.
However, ethical concerns such as job displacement and data privacy must also be
considered.

🤖 WHY THIS CONTENT IS PERFECT
This PDF is ideal because:
✔ Has multiple sections
✔ Has paragraph structure
✔ Has repeated concepts in different forms
✔ Works well for chunking comparison
✔ Gives clear retrieval differences
------------------------------------

============================================================
METHOD: Paragraph Chunking
==========================

Question: Explain the main idea of the document

Answer:
 The main idea of the document is to provide an overview of Artificial Intelligence (AI) and its various applications, types, and future developments. It explains the different branches of AI, such as Machine Learning and Deep Learning, and highlights their uses in various fields like healthcare, education, transportation, finance, and entertainment.

Top Retrieved Chunk:
In education, AI provides personalized learning experiences.
In finance, AI is used for fraud detection and risk analysis.
In transportation, AI powers self-driving vehicles and traffic prediction systems.

⚙️ Future of AI
The future of AI is expected to bring major advancements in automation, robotics, and
intelligent systems.
AI will continue to improve efficiency, reduce human workload, and create new job
opportunities.
However, ethical concerns such as job displacement and data priv
----------------------------------------------------------------

============================================================
METHOD: Fixed Chunking
======================

Question: What are key concepts mentioned?

Answer:
 The key concepts mentioned in the given context are:

1. Artificial Intelligence (AI)
2. Machine Learning
3. Deep Learning
4. Supervised Learning
5. Unsupervised Learning
6. Reinforcement Learning
7. Job displacement
8. Data privacy

Top Retrieved Chunk:
However, ethical concerns such as job displacement and data privacy must also be
considered.

🤖 WHY THIS CONTENT IS PERFECT
This PDF is ideal because:
✔ Has multiple sections
✔ Has paragraph structure
✔ Has repeated concepts in different forms
✔ Works well for chunking comparison
✔ Gives clear retrieval differences
------------------------------------

============================================================
METHOD: Sliding Window
======================

Question: What are key concepts mentioned?

Answer:
 The key concepts mentioned are:

1. Artificial Intelligence (AI)
2. Machine Learning
3. Deep Learning
4. Job displacement
5. Data privacy
6. Automation
7. Robotics
8. Intelligent systems

Top Retrieved Chunk:
AI will continue to improve efficiency, reduce human workload, and create new job
opportunities.
However, ethical concerns such as job displacement and data privacy must also be
considered.

🤖 WHY THIS CONTENT IS PERFECT
This PDF is ideal because:
✔ Has multiple sections
✔ Has paragraph structure
✔ Has repeated concepts in different forms
✔ Works well for chunking comparison
✔ Gives clear retrieval differences
------------------------------------

============================================================
METHOD: Paragraph Chunking
==========================

Question: What are key concepts mentioned?

Answer:
 The key concepts mentioned are:

1. Artificial Intelligence (AI)
2. Machine Learning
3. Deep Learning
4. Automation
5. Robotics
6. Intelligent Systems
7. Efficiency
8. Job opportunities
9. Job displacement
10. Data privacy

Top Retrieved Chunk:
In education, AI provides personalized learning experiences.
In finance, AI is used for fraud detection and risk analysis.
In transportation, AI powers self-driving vehicles and traffic prediction systems.

⚙️ Future of AI
The future of AI is expected to bring major advancements in automation, robotics, and
intelligent systems.
AI will continue to improve efficiency, reduce human workload, and create new job
opportunities.
However, ethical concerns such as job displacement and data priv
----------------------------------------------------------------

PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1> python app.py
C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2026.68it/s]

======================================================================
QUESTION: What is AI?

---

MODE: vector

Answer:
 A branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.
Traceback (most recent call last):
  File "C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py", line 173, in `<module>`
    print("\nTop Retrieved Chunk:\n", docs[0][:400])
                                      ~~~~~~~^^^^^^
TypeError: 'Document' object is not subscriptable
PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1> python app.py
C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2220.77it/s]

======================================================================
QUESTION: What is AI?

---

MODE: vector

Answer:
 A branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati

---

MODE: bm25
Traceback (most recent call last):
  File "C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py", line 169, in `<module>`
    answer, docs = ask(q, mode)
                   ~~~^^^^^^^^^
  File "C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py", line 132, in ask
    context = "\n\n".join(docs)
TypeError: sequence item 0: expected str instance, Document found
PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1> python app.py
C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1950.02it/s]

======================================================================
QUESTION: What is AI?

---

MODE: vector

Answer:
 A branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati

---

MODE: bm25
Traceback (most recent call last):
  File "C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py", line 169, in `<module>`
    answer, docs = ask(q, mode)
                   ~~~^^^^^^^^^
  File "C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py", line 132, in ask
    context = "\n\n".join(docs)
TypeError: sequence item 0: expected str instance, Document found
PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1> python app.py
C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 4068.15it/s]

======================================================================
QUESTION: What is AI?

---

MODE: vector

Answer:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati

---

MODE: bm25

Answer:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
 recognition.

🤖 Deep Learning
Deep Learning is a subset of Machine Learning that uses neural networks with multiple
layers.
It is inspired by the structure of the human brain.
Deep learning is used in applications such as speech recognition, self-driving cars, and
computer vision.

🤖 Applications of AI
AI has many real-world applications.
In healthcare, AI helps doctors diagnose disease

---

MODE: hybrid

Answer:
 AI (Artificial Intelligence) is a branch of computer science that focuses on building systems capable of performing tasks that normally require human intelligence.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati

======================================================================
QUESTION: Explain machine learning

---

MODE: vector

Answer:
 Machine Learning is a part of Artificial Intelligence that helps systems learn from data without being programmed. It works by training models using large datasets and gets better over time.

Top Retrieved Chunk:
 entertainment.

🤖 Machine Learning
Machine Learning is a subset of Artificial Intelligence that enables systems to learn from data
without being explicitly programmed.
It works by training models using large datasets and improving performance over time.
There are three main types of machine learning:
 Supervised Learning
 Unsupervised Learning
 Reinforcement Learning
Machine learni

---

MODE: bm25

Answer:
 Machine Learning is a part of Artificial Intelligence that allows systems to learn from data without being told exactly what to do. It works by training models using large datasets and getting better over time.

Top Retrieved Chunk:
 entertainment.

🤖 Machine Learning
Machine Learning is a subset of Artificial Intelligence that enables systems to learn from data
without being explicitly programmed.
It works by training models using large datasets and improving performance over time.
There are three main types of machine learning:
 Supervised Learning
 Unsupervised Learning
 Reinforcement Learning
Machine learni

---

MODE: hybrid

Answer:
 Machine Learning is a part of Artificial Intelligence that helps systems learn from data without being told exactly what to do. It uses large datasets to train models, which get better over time.

Top Retrieved Chunk:
 entertainment.

🤖 Machine Learning
Machine Learning is a subset of Artificial Intelligence that enables systems to learn from data
without being explicitly programmed.
It works by training models using large datasets and improving performance over time.
There are three main types of machine learning:
 Supervised Learning
 Unsupervised Learning
 Reinforcement Learning
Machine learni

======================================================================
QUESTION: What are applications of AI?

---

MODE: vector

Answer:
 AI has many real-world applications.

In healthcare, AI helps doctors diagnose diseases more accurately.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati

---

MODE: bm25

Answer:
 AI is widely used in many fields such as healthcare, education, transportation, finance, and entertainment.

Top Retrieved Chunk:
 recognition.

🤖 Deep Learning
Deep Learning is a subset of Machine Learning that uses neural networks with multiple
layers.
It is inspired by the structure of the human brain.
Deep learning is used in applications such as speech recognition, self-driving cars, and
computer vision.

🤖 Applications of AI
AI has many real-world applications.
In healthcare, AI helps doctors diagnose disease

---

MODE: hybrid

Answer:
 AI has many real-world applications.

In healthcare, AI helps doctors diagnose diseases more accurately.
In education, AI provides personalized learning experiences.
In finance, AI is used for fraud detection and risk analysis.
In transportation, AI powers self-driving vehicles and traffic prediction systems.
In entertainment, AI is used in various ways.

Top Retrieved Chunk:
 🧠 Artificial Intelligence (AI)
Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
capable of performing tasks that normally require human intelligence.
These tasks include learning from experience, understanding natural language, recognizing
patterns, solving problems, and making decisions.
AI is widely used in many fields such as healthcare, educati
PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1>


## 📸 Project Output Screenshot

![Chunking Output 2](output_screenshots/Chunking_Strategies_output1.png)

![Chunking Output 3](output_screenshots/Chunking_Strategies_output2.png)

![Chunking Output 4](output_screenshots/Chunking_Strategies_output3.png)

![Chunking Output 5](output_screenshots/Chunking_Strategies_output4.png)

![Chunking Output 6](output_screenshots/Chunking_Strategies_output5.png)



![Chunking Output 1](output_screenshots/Chunking_Strategies_output.png)![Chunking Output 7](output_screenshots/Chunking_Strategies_output6.png)

📁 RAG_ASSIGNMENT_2_HYBRID_SEARCH

RAG_ASSIGNMENT_2_CHUNKING_STRATEGIES/
│
├── 📁 output_screenshots/
│   ├── Chunking_Strategies_output.png
│   ├── Chunking_Strategies_output1.png
│   ├── Chunking_Strategies_output2.png
│   ├── Chunking_Strategies_output3.png
│   ├── Chunking_Strategies_output4.png
│   ├── Chunking_Strategies_output5.png
│   └── Chunking_Strategies_output6.png
│
├── 📁 src/
│   ├── app.py
│   ├── sample.pdf
│   └── sample.docx
│
├── .env
├── requirements.txt
└── README.md

---

## 📦 Installation

Install required dependencies:

<pre class="overflow-visible! px-0!" data-start="5113" data-end="5223"><div class="relative w-full mt-4 mb-1"><div class=""><div class="contents"><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>pip install langchain faiss-cpu sentence-transformers rank-bm25 pypdf python-dotenv langchain-groq</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class="h-full min-h-0 min-w-0"></div></div></div></div></div></div></pre>

---

## ▶️ Running the Project

Run the Python file using:

<pre class="overflow-visible! px-0!" data-start="5285" data-end="5310"><div class="relative w-full mt-4 mb-1"><div class=""><div class="contents"><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>python app.py</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class="h-full min-h-0 min-w-0"></div></div></div></div></div></div></pre>

The system will:

* Load PDF document
* Build BM25 index
* Build FAISS vector database
* Run vector search
* Run BM25 search
* Run hybrid search
* Compare all outputs

---

## 🎯 Learning Outcomes

This project helps in understanding:

* Keyword-based search (BM25)
* Semantic search (Vector embeddings)
* Hybrid retrieval systems
* Ranking and scoring techniques
* How search engines work internally
* RAG system improvements
* Real-world AI retrieval strategies

---

## 🧮 Core AI Concepts

### 🔎 BM25 (Keyword Search)

BM25 ranks documents based on:

* Term frequency
* Inverse document frequency
* Exact keyword matching

---

### 🧠 Vector Search

* Converts text into embeddings
* Finds semantic similarity
* Works even if words are different

---

### ⚡ Hybrid Search

Combines both:

✔ Keyword precision (BM25)

✔ Semantic understanding (Vector search)

This improves:

* Accuracy
* Recall
* Context relevance

---

## 🚨 Important Notes

* Vector search alone may miss exact keyword matches
* BM25 alone cannot understand meaning
* Hybrid search solves both problems
* Better chunking improves both systems

---

## 🔮 Future Improvements

This project can be extended with:

* Weighted hybrid scoring system
* Cross-encoder reranking
* Multi-language search support
* Web UI using Streamlit
* Real-time document upload
* Advanced ranking algorithms

---

## 👨‍💻 Conclusion

The Hybrid Search RAG system demonstrates how combining keyword-based and semantic search significantly improves retrieval quality.

It provides a strong foundation for understanding how modern AI search systems work in real-world applications like enterprise search engines, AI assistants, and knowledge systems.

---

## 👨‍💻 Author

Swan 🦢

BSc Computer Science Final Year
