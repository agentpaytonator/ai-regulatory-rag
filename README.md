# This repository contains the source code and files for the AI Engineering Project.

## What This Project Does
This project is a Python-based AI engineering project that demonstrates fundamental concepts and practices for building, testing, and running Python applications.

## Python version
Python 3.14

## Setup .venv
### Create the virtual environment
Create a Python virtual environment named '.venv'.
In GitBash, enter the command: 'python -m venv .venv'.
### Clone the repository.
In GitBash, enter the commands 'cd ~/Desktop', then 'pwd', then git clone 'https://github.com/username/repository-name.git'.
### Activate the virtual environment
In GitBash, change to the project directory, then enter the commands: 'python -m venv .venv', then 'source .venv/Scripts/activate'.

## Install requirements
Create a text file called 'requirements.txt'.
In GitBash, enter the commands 'pip install -r requirements.txt', then 'python -m pip freeze > requirements.txt', then 'python -m pytest'.

## Run the Program
From the project root directory, run:
In GitBash, enter the command 'python src/hello.py'.

## Run the tests
In GitBash, enter the command 'python -m pytest'.

## Source
The regulatory documents used by this project are sourced from publicly available regulatory materials. These documents are used as the source material for the RAG system.


## Embedding Model and Vector Index
### Embedding Configuration
- Library: Sentence Transformers
- Model: sentence-transformers/all-MiniLM-L6-v2
- Embedding dimensions: 384
- Normalization: True
- Vecotr data type: float32

### Vector Index Configuration
- Index type: NumPy-based flat vector index
- Storage: Local, in-memory
- Similarity metric: Cosine similarity
- Search method: Exact exhaustive search
- Fixed-size indexed vectors: 150
- Paragraph-aware indexed vectors: 132
- Default top-k: 5

### Workflow
Document chunks -> Embeddings -> Vector index -> Question embedding -> Cosine similarity -> Top-k relevant chunks

### Design Rationale
- The all-MiniLM-L6-v2 model provides lightweight semantic embeddings suitable for local retrieval.
- A NumPy-based flat vector index was selected because the document collection is small. This keeps the implementation simple and avoids unnecessary vector database dependencies.
- The vecotr indexes are rebuild in memory each time the retrieval script runs.

### Run Semantic Retrieval
From the repository root: python src/retrieve_semantic.py


## Local Model Experiment
- Gemma 3 4B was evaluated locally using Ollama on an NVIDIA RTX 4070 with 8 GB of VRAM.
- The experiment measured model specifications, quantization, memory consumption, cold-start latency, warm-start latency, and token generation speed.
- Detailed results are available in Local Model Benchmark.

### Reproducing the experiment using GitBash
- ollama ps
- ollama run gemma3:4b --verbose "Explain the difference between dense and sparse retrieval in 3 sentences."
- ollama ps
- ollama stop gemma3:4b
- ollama ps
- ollama run gemma3:4b --verbose "Explain the difference between dense and sparse retrieval in 3 sentences."


## Training Dataset Preparation
A small supervised fine-tuning dataset was constructed from the NIST AI Risk Management Framework.
- Total examples: 40
- Training examples: 32
- Validation examples: 8
- Grounded answer examples: 32
- Abstention examples: 8
- Format: Conversational JSONL
- Automated validation: Passed
- Duplicate questions: 0
- Cross-split question overlap: 0
- Cross-split source ID overlap: 0

The data set is designed to support grounded question answering, source citation, and appropriate abstention.

See docs/training_dataset.md for dataset construction validation results, and limitations.

Dataset preparation is complete. Actual model fine-tuning is outside the scope of this step.


## Conditional LoRA Fine-Tuning
A proposed LoRA fine-tuniing experiment was designed using Gemma 3 1B IT and the prepared training dataset.
- Training examples: 32
- Validation examples: 8
- Proposed LoRA rank: 8
- Proposed LoRA alpha: 16
- Proposed epochs: 3
- Expected optimizer updates: 24
- Fine-tuning status: Not performed
- Evaluation status: Not measured

Google Colab GPU availability could not be verified.

See `docs/fine_tuning_experiment.md` for the proposed training procedure, evaluation methodolgy, environment blocker, and limitations.