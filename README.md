# Burmese AI Grade 5 Textbook Chatbot

A local AI-powered educational chatbot that helps students ask questions about Myanmar Grade 5 textbooks in Burmese and English.

The project uses OCR, multilingual semantic search, and a locally running language model to retrieve relevant textbook information and generate simple answers.

## Project Overview

The goal of this project is to make Myanmar Grade 5 textbook information easier to search and understand.

Students can ask questions, and the chatbot searches its textbook knowledge database before generating an answer using the retrieved information.

The project is built with Python and runs locally on a Windows computer.

## Features

- Supports questions in Burmese and English.
- Processes six Grade 5 textbooks.
- Extracts textbook content from PDF files using OCR.
- Stores textbook information in a searchable knowledge database.
- Uses multilingual embeddings for semantic search.
- Generates answers using a locally running AI model.
- Displays textbook subject and page references.
- Can respond when requested information cannot be found in the textbooks.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| Tesseract OCR | Extracting text from PDF pages |
| PyMuPDF | Reading PDF documents |
| Pytesseract | Connecting Python with Tesseract |
| Sentence Transformers | Creating text embeddings |
| paraphrase-multilingual-MiniLM-L12-v2 | Multilingual embedding model |
| NumPy | Storing and processing embeddings |
| Scikit-learn | Calculating cosine similarity |
| Ollama | Running AI models locally |
| Nemotron-SEA-LION-v5-E4B-GGUF | Burmese answer generation |
| Git and GitHub | Version control and project hosting |

## How It Works

This project uses a Retrieval-Augmented Generation (RAG) approach.

### 1. Text Extraction

The original Grade 5 PDF textbooks are processed using PyMuPDF and Tesseract OCR.

The extracted text is saved as text files.

### 2. Knowledge Database

The extracted text is divided into smaller chunks.

Each chunk contains metadata such as:

- Grade
- Subject
- Language
- Page number
- Text content

The database currently contains approximately 1,296 chunks.

### 3. Embedding Creation

Sentence Transformers converts each textbook chunk into a numerical representation called an embedding.

These embeddings help the system search for passages with similar meanings.

### 4. Semantic Search

When a student asks a question:

1. The question is converted into an embedding.
2. Cosine similarity compares it with textbook embeddings.
3. The most similar textbook passages are retrieved.

### 5. Answer Generation

The retrieved passages are sent to the local SEA-LION language model through Ollama.

The model generates an answer based on the provided textbook information.

### System Architecture

Student Question  
↓  
Semantic Search  
↓  
Textbook Knowledge Database  
↓  
Retrieve Relevant Passages  
↓  
SEA-LION Language Model (Ollama)  
↓  
Generated Answer and Textbook Sources

## Project Structure

```text
Burmese_AI_Project/
│
├── main.py
├── knowledge_database.py
├── search_knowledge.py
├── test_embeddings.py
├── create_embeddings.py
├── semantic_search.py
├── chatbot.py
├── .gitignore
│
├── textbooks/              # Original PDF textbooks (local only)
├── extracted_text/         # OCR text files (local only)
│
├── knowledge_database.json # Generated knowledge database
└── textbook_embeddings.npy # Generated embeddings
```

## Installation and Setup

### Requirements

- Windows
- Python 3.14
- Tesseract OCR
- Ollama
- Git

### 1. Clone the Repository

```powershell
git clone https://github.com/yinyinnwehl-mei/exp.git
cd exp/Burmese_AI_Project
```

### 2. Install Python Libraries

```powershell
py -3.14 -m pip install pymupdf pytesseract Pillow sentence-transformers numpy scikit-learn ollama
```

### 3. Install Ollama Model

Install Ollama, then download the language model:

```powershell
ollama run hf.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF:Q4_K_M
```

### 4. Prepare the Textbook Data

Place the original PDF textbooks in the `textbooks` folder.

Run the text extraction program:

```powershell
py -3.14 main.py
```

Then create the knowledge database:

```powershell
py -3.14 knowledge_database.py
```

### 5. Create Embeddings

```powershell
py -3.14 create_embeddings.py
```

### 6. Run the Chatbot

Make sure Ollama is running, then execute:

```powershell
py -3.14 chatbot.py
```

Ask a question when the program displays:

```text
Ask your textbook question:
```

## Example Questions

Burmese:

```text
အပင်များ ကြီးထွားရန် ဘာတွေလိုအပ်သလဲ။
```

English:

```text
What do plants need to grow?
```

## Current Limitations

This is an experimental first version. Some limitations remain:

- OCR may incorrectly recognize Burmese characters and words.
- Semantic search does not always retrieve the most relevant passage.
- The language model may not consistently answer in the same language as the question.
- Answer quality depends on the accuracy of the extracted textbook content.
- The system requires local computer resources to run the embedding and language models.

## Future Improvements

- Improve Burmese OCR accuracy.
- Improve semantic search and retrieval accuracy.
- Improve answer language consistency.
- Develop a simple graphical user interface.
- Expand support to additional textbook grades and subjects.

## What I Learned

Through this project, I gained practical experience with:

- Python programming and functions.
- PDF processing and OCR.
- Text preprocessing and chunking.
- Building a searchable knowledge database.
- Multilingual embeddings.
- Semantic search and cosine similarity.
- Local large language models.
- Retrieval-Augmented Generation (RAG).
- Git and GitHub version control.

## Project Goal

My long-term goal is to make educational technology more accessible to Myanmar students by developing AI tools that can explain school textbook information in simple Burmese.

---

**Status:** Working experimental version  
**Developer:** Personal learning project  
**Language support:** Burmese and English input
