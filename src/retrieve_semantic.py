# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read JSON data.
import json

# Import NumPy as np for numerical computations and vector operations.
import numpy as np

# Import the SenetenceTransformer class.
from sentence_transformers import SentenceTransformer

# Load the pretrained embedding model.
model = SentenceTransformer("all-MiniLM-L6-v2")

# Display a message confirming the model was loaded.
print("Embedding model loaded successfully.")

# Display the number of dimensions in each embedding.
print("Embedding dimensions: ", model.get_sentence_embedding_dimension())

# Define the paths to both chunking strategies.
fixed_path = Path("data/processed/chunks_fixed.jsonl")
paragraph_path = Path("data/processed/chunks_paragraph.jsonl")

# Create a function to load chunks from a JSONL file.
def load_chunks(file_path):
    with open(file_path, "r", encoding='utf-8') as f:
        return [json.loads(line) for line in f]

# Load both sets of document chunks.
fixed_chunks = load_chunks(fixed_path)
paragraph_chunks = load_chunks(paragraph_path)

# Display the number of chunks loaded.
print("Fixed-size chunks loaded: ", len(fixed_chunks))
print("Paragraph-aware chunks loaded: ", len(paragraph_chunks))


# Extract the text from each document chunk.
fixed_texts = [chunk["text"] for chunk in fixed_chunks]
paragraph_texts = [chunk["text"] for chunk in paragraph_chunks]

# Convert fixed-size chunks into embedding vectors.
fixed_embeddings = model.encode(
    fixed_texts,
    show_progress_bar=True,
    normalize_embeddings=True
)

# Convert paragraph-aware chunks into embedding vectors.
paragraph_embeddings = model.encode(
    paragraph_texts,
    show_progress_bar=True,
    normalize_embeddings=True
)

# Display the dimensions for both embedding matrices.
print("Fixed-size embedding shape: ", fixed_embeddings.shape)
print("Paragraph-aware embedding shape: ", paragraph_embeddings.shape)


# Create a function to build a vector index.
def build_vector_index(embeddings, chunks):
    # Store the embedding matrix and corresponding chunks.
    index = {
        "embeddings": np.asarray(embeddings, dtype=np.float32),
        "chunks": chunks
    }

    # Return the vector index.
    return index

# Build the fixed-size vector index.
fixed_index = build_vector_index(fixed_embeddings, fixed_chunks)

# Build the poaragraph-aware vector index.
paragraph_index = build_vector_index(paragraph_embeddings, paragraph_chunks)

# Display the number of indexed vectors.
print("Fixed-size indexed vectors: ", len(fixed_index["embeddings"]))
print("Paragraph-aware indexed vectors: ", len(paragraph_index["embeddings"]))


# Create a function to retrieve the top-k semantically relevant chunks.
def retrieve_semantic(question, index, k=5):
    # Convert the question into a normalized embedding vector.
    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Calculate the cosine similarity using matrix-vector multiplication.
    scores = index["embeddings"] @ question_embedding

    # Sort chunk indices by similarity score in descending order.
    top_indices = np.argsort(-scores)[:k]

    # Create a list to store the retrieved results.
    results = []

    # Retrieve the highest-ranking chunks and thier scores.
    for i in top_indices:
        results.append({
            "score": float(scores[i]),
            "chunk": index["chunks"][i]
        })

    # Return the top-k matching chunks.
    return results


# Define a sample question.
question = "What are the 4 core functions of the AI Risk Management Framework?"

# Retrieve the top 5 fixed-size chunks.
top_fixed = retrieve_semantic(question, fixed_index, k=5)

# Retrieve the top 5 paragraph-aware chunks.
top_paragraph = retrieve_semantic(question, paragraph_index, k=5)

# Display the number of retrieved chunks.
print("Fixed-size results: ", len(top_fixed))
print("Paragraph-aware results: ", len(top_paragraph))

# Display the highest similarity scores.
print("Highest fixed-size similarity: ", top_fixed[0]["score"])
print("Highest paragraph-aware similarity: ", top_paragraph[0]["score"])


# Create a fucntion to display semantic retrieval results.
def display_results(results, strategy):
    # Display the chunking strategy.
    print("\n" + "=" * 60)
    print("Strategy: ", strategy)

    # Loop through the retrieved chunks in ranked order.
    for rank, result in enumerate(results, start=1):
        # Extract the chunk and its similarity score.
        chunk = result["chunk"]
        score = result["score"]

        # Display the similarity score, metadata, and text.
        print("\nRank: ", rank)
        print("Similarity score: ", round(score, 4))
        print("Chunk ID: ", chunk["chunk_id"])
        print("Document: ", chunk["document_title"])
        print("Source: ", chunk["source"])
        print("Page: ", chunk["page"])
        print("Text: ", chunk["text"])
        print("-" * 60)

# Define the same 5 questions used for lexical retrieval.
test_questions = [
    "What is the goal of the AI Risk Management Framework?"
    "What are the characteristics of trustworthy AI systems?"
    "What are the 4 functions of the AI Risk Management Framework Core?"
    "Is the AI Risk Management Framework mandatory?"
    "What does the Govern function do?"
]

# Evaluate semantic retrieval for each question.
for test_question in test_questions:
    # Display the current question.
    print("\n" + "=" * 60)
    print("Question: ", test_question)

    # Retrieve the top 5 fixed-size chunks from each vector index.
    fixed_results = retrieve_semantic(
        test_question, fixed_index, k=5
    )

    # Retrieve the top 5 paragraph-aware chunks from each vector index.
    paragraph_results = retrieve_semantic(
        test_question, paragraph_index, k=5
    )

    # Display the results for both chunking strategies.
    display_results(fixed_results, "Fixed-size")
    display_results(paragraph_results, "Paragraph-aware")
    