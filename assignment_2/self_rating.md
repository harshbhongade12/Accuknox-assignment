# Assignment 2

## Q1. Self-Rating

| Technology | Rating | Reason |
|---|---|---|
| LLM |  A | I can independently work on LLM-based applications. I independently worked on my Society Notebook (SNB) project. |
| Deep Learning | B | I worked on a CNN-based project during my internship and can work on deep learning tasks under supervision. |
| AI | A | I can independently develop and implement AI-based solutions. |
| Machine Learning | B | I have practical exposure to machine learning and can work on ML tasks under supervision. |

## Q2. Key Architecture Components of an LLM-Based Chatbot

A high-level LLM chatbot architecture contains the following components:

1. **User Interface:** The user enters a question through a web or mobile application.
2. **Backend API:** The backend receives the question and processes the request.
3. **Embedding Model:** The question is converted into a numerical vector.
4. **Vector Database:** The system searches for relevant information using similarity search.
5. **LLM:** The retrieved information and user question are sent to the LLM to generate an answer.
6. **Memory and History:** Previous conversations can be stored and used when required.
7. **Response:** The generated answer is returned to the user through the interface.

In my SNB project, I worked with a RAG-based architecture, FAISS for vector similarity search, an LLM through Amazon Bedrock, and SurrealDB for conversation history.

## Q3. Vector Database: Problem Definition and Selection

A vector database stores numerical representations of text, documents, or other data. These numerical representations are called embeddings.

When a user asks a question, the question is converted into an embedding. The system compares it with stored embeddings and retrieves the most similar information using similarity search.

**Hypothetical Problem:**

Suppose we are building a chatbot for a housing society. It needs to search thousands of society documents, notices, and other information and provide relevant answers to residents.

**My Selection: FAISS**

I would choose FAISS for this problem because it supports efficient similarity search over vector data. It provides similarity-search methods, including inner-product search, which can be used for cosine similarity when vectors are normalized.

I have also worked with FAISS in my SNB project, so I have practical experience using it for retrieving relevant information.

One limitation is that FAISS mainly handles vector indexing and search. Additional storage may be needed for document details and metadata.