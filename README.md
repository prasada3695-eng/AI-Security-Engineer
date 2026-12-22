# Python, Database and AI/ML Technical Assignment

## Project Overview

This repository contains three technical assignments focused on Python programming, database management, data analysis, Artificial Intelligence, Machine Learning and practical application development.

The main objective of this repository is to demonstrate the implementation of programming concepts through practical business use cases, including API integration, data storage, data processing, SQL reporting and application development.

## Assignment 1 – Python Programming and Database Management

### 1. REST API Data Retrieval and Storage

This program retrieves book information from an external REST API in JSON format. The retrieved information, including book title, author and publication year, is processed and stored in a local SQLite database.

Key functionalities:

- REST API integration using Python.
- JSON response parsing.
- SQLite database connectivity.
- Database table creation.
- Data insertion and retrieval.
- Exception handling.
- Displaying stored book information.

### 2. Student Score Analysis and Visualization

This program demonstrates how student test scores can be processed to calculate average performance and generate graphical reports.

Key functionalities:

- Student data processing.
- Average score calculation.
- Individual student performance analysis.
- Bar chart generation using Matplotlib.
- Graphical representation of test scores.

Demonstration data is used where a dedicated student scores API is unavailable.

### 3. CSV Data Import into SQLite

This program reads user information from a CSV file and inserts the records into a SQLite database.

The application handles basic user information such as name and email address.

Key functionalities:

- CSV file reading.
- Data validation.
- Database connectivity.
- Parameterized SQL queries.
- Record insertion and retrieval.
- Error handling.

### 4. Python Code Sample

The Personal Expense Tracker demonstrates multiple Python programming concepts, including functions, modular programming, database integration, exception handling, data validation and report generation.

### 5. Database Code Sample

The SQL scripts demonstrate database management and analytical reporting concepts.

SQL concepts covered:

- SELECT, INSERT, UPDATE and DELETE operations.
- Aggregate functions.
- GROUP BY and ORDER BY.
- Common Table Expressions (CTEs).
- Window functions.
- Monthly and category-wise expense analysis.

  

## Assignment 2 – Artificial Intelligence and Machine Learning

### Technical Self-Assessment

| Technology | Rating |
|---|---|
| Large Language Models | B |
| Deep Learning | C |
| Artificial Intelligence | B |
| Machine Learning | B |

Rating criteria:

- A – Can code independently.
- B – Can code under supervision.
- C – Have limited understanding and require further learning.

### LLM-Based Chatbot Architecture

An LLM-based chatbot consists of multiple architectural components that work together to understand user queries and generate relevant responses.

The major components include:

1. User interface.
2. Backend application and API layer.
3. Large Language Model.
4. Embedding model.
5. Vector database.
6. Retrieval-Augmented Generation (RAG).
7. Prompt management.
8. Conversation history.
9. Security and access management.
10. Monitoring and response evaluation.

The chatbot receives a user query, converts it into a suitable representation, retrieves relevant information from available knowledge sources and provides the retrieved context to the language model for response generation.

### Vector Database

A vector database is a specialized database designed to store and retrieve numerical representations of information known as embeddings.

Unlike traditional keyword-based searching, vector databases support similarity-based searching, which helps identify information based on its semantic meaning.

Popular vector database solutions include:

- Qdrant
- Pinecone
- ChromaDB
- Weaviate
- Milvus

### Hypothetical Use Case – AI-Based IT Support Chatbot

The proposed application is an intelligent IT support chatbot that assists employees in resolving common technical issues using existing technical documentation, troubleshooting guides and frequently asked questions.

Qdrant would be a suitable vector database for this application because of its open-source availability, similarity search capabilities, metadata filtering, Python integration and support for self-hosted deployment.

The application could retrieve relevant technical documentation and provide it to an LLM to generate context-based troubleshooting responses.




## Assignment 3 – Personal Expense Tracker

### Project Description

The Personal Expense Tracker is a Python-based application designed to help users record, organize and analyze their daily financial expenses.

The application uses SQLite for persistent data storage and Matplotlib for graphical reporting.

Its objective is to simplify expense management and provide meaningful insights into spending patterns.

### Key Features

- Add daily expenses.
- Store transaction details.
- Categorize expenses.
- Generate monthly expense reports.
- Calculate total expenditure.
- Analyze category-wise spending.
- Generate graphical reports.
- Validate user inputs.
- Maintain persistent database records.

### Technical Challenges

1. Designing a reliable database structure and handling financial transactions accurately while maintaining data consistency.
2. Implementing SQL queries for monthly reports, category-wise analysis and meaningful financial insights.
3. Integrating Python application logic, SQLite database operations, input validation and graphical visualization into a single application.

## Technologies Used

- Python
- SQLite
- SQL
- REST API
- JSON
- CSV
- Requests
- Matplotlib
- Artificial Intelligence
- Machine Learning
- Large Language Models
- Git and GitHub

## Installation and Execution

Clone the repository and install the required Python dependencies.

```bash
pip install -r requirements.txt
```

Execute the respective Python scripts to explore each assignment.

## Future Enhancements

- Develop a web-based user interface using Streamlit.
- Implement user authentication.
- Add budget planning and expense alerts.
- Introduce machine learning for expense prediction.
- Integrate an AI-based financial assistant.
- Deploy the application on a cloud platform.

## Conclusion

This repository demonstrates practical implementation of Python programming, database management, API integration, data visualization and fundamental AI/ML concepts.

The assignments provide a foundation for developing data-driven applications and exploring more advanced Artificial Intelligence and Generative AI solutions.
