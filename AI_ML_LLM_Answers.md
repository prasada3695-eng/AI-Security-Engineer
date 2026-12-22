# Assignment 2

## 1. Self-assessment
Suggested ratings for a beginner transitioning into AI (confirm against your actual ability before submitting): LLM: B; Deep Learning: C; AI: B; ML: B. A means independent coding, B means coding under supervision, C means little or no understanding.

## 2. LLM chatbot architecture
A user interface sends questions to a backend. The backend authenticates users, validates input, and manages conversation context. For a knowledge chatbot, documents are extracted, chunked, embedded and indexed in a vector database. The question is embedded and relevant chunks retrieved. A prompt combines the question, context and instructions, then an LLM generates an answer with source references. The backend handles errors, rate limits, privacy, logging and evaluation. Test retrieval relevance, groundedness and latency before deployment. Treat retrieved content as untrusted data, not instructions.

## 3. Vector databases
A vector database stores numerical embeddings and supports similarity search, often with metadata filters. Semantically related text tends to have nearby embeddings. Cosine similarity is one common measure. For a small internal policy chatbot, I would choose Chroma because it supports local persistence, metadata and straightforward Python integration without requiring a managed service. For large multi-tenant deployments I would evaluate access controls, scale, backups and latency before choosing. Embeddings do not guarantee factual accuracy, so evaluate retrieval and cite sources.
