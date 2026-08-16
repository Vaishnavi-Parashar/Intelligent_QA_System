# Intelligent QA System

An Intelligent Question Answering (QA) System designed for PDF document processing, text extraction, tokenization, chunking, and semantic vector embeddings.

## 📁 Repository Structure

```
Intelligent_QA_System/
├── data/
│   └── Vaishnavi_Parashar RESUME.pdf
├── modules/
│   ├── document_loader.py    # Extracts text from PDF files using PyPDF
│   ├── preprocessing.py      # Cleans, tokenizes, removes stopwords, and lemmatizes text
│   ├── chunking.py           # Splitting long text into manageable chunks
│   └── embeddings.py         # Generates sentence embeddings using SentenceTransformers
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### 1. Prerequisites
Ensure Python 3.8+ is installed on your system.

### 2. Installation
Clone the repository and install the dependencies:

```bash
git clone https://github.com/Vaishnavi-Parashar/Intelligent_QA_System.git
cd Intelligent_QA_System
pip install -r requirements.txt
```

### 3. Usage
Run any of the processing modules:

- **Extract document text:**
  ```bash
  python modules/document_loader.py
  ```
- **Preprocess & Lemmatize text:**
  ```bash
  python modules/preprocessing.py
  ```
- **Chunk document content:**
  ```bash
  python modules/chunking.py
  ```
- **Generate Embeddings:**
  ```bash
  python modules/embeddings.py
  ```
