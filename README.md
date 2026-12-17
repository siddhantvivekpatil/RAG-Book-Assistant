![image alt](https://github.com/siddhantvivekpatil/RAG-Book-Assistant/blob/749b019fbc4e47e70c95be6e9d15c8fb1783c314/Screenshot%202026-12-17%20102331.png)

![image alt](https://github.com/siddhantvivekpatil/RAG-Book-Assistant/blob/2a8c3bf57cc1a49d999af92537aed197fbcab4ba/Screenshot%202026-12-17%20102355.png)

![image alt](https://github.com/siddhantvivekpatil/RAG-Book-Assistant/blob/4cf0f2ed21de9d8c51a3161c6f4c4cd5074cb61a/Screenshot%202026-12-17%20103938.png)

![image alt](https://github.com/siddhantvivekpatil/RAG-Book-Assistant/blob/34d8cdca92b496b1f117b1da25271ee0cf5c0db4/Screenshot%202026-12-17%20105734.png)

#  RAG Assisted Book

RAG Assisted Book is a Retrieval-Augmented Generation (RAG) application built using Python and Streamlit. It allows users to upload PDF documents and interact with their content through an LLM-powered question-answering system.

The application processes uploaded documents, splits the text into smaller chunks, generates vector embeddings, and stores them in a vector database. When a user submits a query, the retriever searches the vector database for relevant information and passes the retrieved context along with the user's query to the LLM. The LLM then generates a relevant, context-aware response based on the uploaded document.

##  Key Features

- **PDF Upload:** Upload PDF documents through the Streamlit user interface.
- **Document Loading:** Extract and load text from uploaded documents.
- **Text Splitting:** Split documents into smaller chunks for efficient processing and retrieval.
- **Vector Embeddings:** Convert text chunks into numerical vector representations.
- **Vector Database:** Store and manage document embeddings for efficient similarity search.
- **Information Retrieval:** Retrieve relevant document content based on user queries.
- **LLM Integration:** Generate context-aware answers using retrieved information and user queries.
- **Interactive UI:** User-friendly interface developed with Streamlit.

##  RAG Workflow

1. User uploads a PDF document.
2. The application loads and extracts document text.
3. The text splitter divides the content into smaller chunks.
4. Vector embeddings are generated for each chunk.
5. Embeddings and associated text are stored in the vector database.
6. The retriever fetches relevant information based on the user's query.
7. Retrieved context and the user's query are passed to the LLM.
8. The LLM generates a context-aware answer and displays it to the user.

##  Technologies Used

- Python
- Streamlit
- LangChain
- Vector Embeddings
- Vector Database
- Text Splitters
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)

##  Project Objective

To build a document-based question-answering application that enables users to interact with PDF documents and obtain relevant, context-aware answers using Retrieval-Augmented Generation.


