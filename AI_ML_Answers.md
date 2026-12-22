# AI and ML questions

## 1. Self assessment
Suggested starting ratings (confirm against your actual abilities before submitting):

- LLM: B
- Deep Learning: C
- AI: B
- ML: B

## 2. LLM chatbot architecture
The user interface sends a question to a backend API. The backend validates the request and manages conversation history. For a chatbot using company documents, documents are split into chunks and converted into embeddings. A vector database retrieves relevant chunks for the question. The backend combines those chunks, instructions and conversation context into a prompt and sends it to the LLM. The response is returned to the user with source references where available. Authentication, access control, logging, evaluation and safeguards are also important. Retrieval augmented generation (RAG) helps ground answers but does not guarantee correctness.

## 3. Vector database
A vector database stores numerical representations of text or other data and supports similarity search, often using cosine similarity or distance. For example, an internal IT support chatbot could retrieve troubleshooting notes even when the user describes an issue using different words.

I would choose Qdrant for this hypothetical project because it supports metadata filters, approximate nearest neighbor search and local deployment. I would store each document chunk with its embedding, source and access metadata. I would apply access filters during retrieval and evaluate retrieval quality on sample support questions. For a very small dataset, a simple exact search or PostgreSQL with pgvector could also be sufficient.
