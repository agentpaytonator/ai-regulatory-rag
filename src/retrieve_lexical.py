# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read JSON data.
import json

# Import the regular expression library for text tokenization
import re

# Define the file paths for both chunking strategies
fixed_path = Path("data/processed/chunks_fixed.jsonl")
paragraph_path = Path("data/processed/chunks_paragraph.jsonl")

# Create a function to load chunks from a JSONL file.
def load_chunks(file_path):
    # Open the specified JSON file in read mode.
    with open(file_path, "r", encoding="utf-8") as f:
        # Convert each JSON line into a dictionary.
        return [json.loads(line) for line in f]

# Load the chunks from both chunking strategies.
fixed_chunks = load_chunks(fixed_path)
paragraph_chunks = load_chunks(paragraph_path)

# Display the number of loaded chunks for each strategy.
print("Fixed-size chunks loaded: ", len(fixed_chunks))
print("Paragraph-aware chunks loaded: ", len(paragraph_chunks))

# Create a function to split the text into lowercase word tokens.
def tokenize(text):
    # Convert the text to lowercase
    text = text.lower()

    # Extract words and numbers while excluding punctuation.
    tokens = re.findall(r"\b\w+\b", text)

    # Return the list of tokens
    return tokens


# Define a sample question for testing tokenization.
question = "What are the 4 core functions of the AI RMF?"

# Tokenize the sample question.
question_tokens = tokenize(question)

# Display the resulting tokens.
print("Question tokens: ", question_tokens)


# Create a function to calculate lexical relevance.
def lexical_score(question, chunk_text):
    # Tokenize the quetion and remove duplicate tokens.
    question_tokens = set(tokenize(question))

    # Tokenize the chunk and remove duplicate tokens.
    chunk_tokens = set(tokenize(chunk_text))

    # Find the tokens shared between the question and the chnk.
    shared_tokens = question_tokens.intersection(chunk_tokens)

    # Calculate the relevance score using the number of shared tokens.
    score = len(shared_tokens)

    # Return the relevance score.
    return score

# Define 2 sample chunks for texting lexical relevance.
sample_chunk_1 = "The core AI functions: Govern, Map, Measure, Manage."
sample_chunk_2 = "Organizations should establish risk management policies."

# Calculate the releance score of each sample chunk.
score_1 = lexical_score(question, sample_chunk_1)
score_2 = lexical_score(question, sample_chunk_2)

# Display the relevance scores.
print("Sample chunk 1 score: ", score_1)
print("Sample chunk 2 score: ", score_2)

# Create a function to rank chunks by lexical relevance.
def rank_chunks(question, chunks):
    # Create a list to store chunks and their relevance scores.
    scored_chunks = []

    # Loop through every chunk.
    for chunk in chunks:
        # Calculate the lexical relevance score.
        score = lexical_score(question, chunk["text"])

        # Store the chunk and its associated score.
        scored_chunks.append({
            "score": score,
            "chunk": chunk
        })

    # Sort the chunks by relevance score in descending order.
    scored_chunks.sort(key=lambda item: item["score"], reverse=True)

    # Return the ranked chunks.
    return scored_chunks

# Rank the fixed-size chunks by relevance.
ranked_fixed = rank_chunks(question, fixed_chunks)

# Rank the paragraph-aware chunks by relevance.
ranked_paragraph = rank_chunks(question, paragraph_chunks)

# Display the total number of ranked chunks.
print("Fixed-size chunks ranked: ", len(ranked_fixed))
print("Paragraph-aware chunks ranked: ", len(ranked_paragraph))

# Display the highest relevance score for each strategy.
print("Highest fixed-size score: ", ranked_fixed[0]["score"])
print("Highest paragraph-aware score: ", ranked_paragraph[0]["score"])


# Create a function to retrieve the top-k matching chunks.
def retrieve_top_k(question, chunks, k=5):
    # Rank all chunks by lexical relevance.
    ranked_chunks = rank_chunks(question, chunks)

    # Return the first k chunks from the ranked list.
    return ranked_chunks[:k]

    # Set the number of chunks to retrieve to 5.
    k = 5

    # Retrieve the top-k fixed-size chunks.
    top_fixed = retrieve_top_k(question, fixed_chunks, k)

    # Retrieve the top-k paragraph-aware chunks.
    top_paragraph = retrieve_top_k(question, paragraph, k)

# Create a function to display the retrieved chunks.
def display_results(results, strategy):
    # Display the retrieval strategy heading.
    print("\n" + "=" * 60)
    print("Strategy: ", strategy)

    # Loop through the retrieved chunks with their ranks.
    for rank, result in enumerate(results, start=1):
        # Extract the chunk and its relevance score.
        chunk = result["chunk"]
        score = result["score"]

        # Display the rank, score, and source metadata.
        print("\nRank: ", rank)
        print("Relevance score: ", score)
        print("Chunk ID: ", chunk["chunk_id"])
        print("Document: ", chunk["document_title"])
        print("Source: ", chunk["source"])
        print("Page: ", chunk["page"])

        # Display the full chunk text.
        print("Text: ", chunk["text"])


# Define sample questions to evaluate retrieval performance.
test_questions = [
    "What are the 4 core functions of the AI Risk Management Framework?",
    "What is the purpose of the AI Risk Management Framework?",
    "What are the characteristics of trustworthy AI?",
    "What is the purpose of the Govern function?",
    "How does the AI RMF define risk?"
]

# Loop through each test question.
for test_question in test_questions:
    # Display the current question.
    print("\n" + "=" * 60)
    print("Question: ", test_question)

    # Retrieve the top 5 fixed-size chunks.
    fixed_results = retrieve_top_k(test_question, fixed_chunks, k=5)

    # Retrieve the top 5 paragraph-aware chunks.
    paragraph_results = retrieve_top_k(test_question, paragraph_chunks, k=5)

    # Display the retrieval results for both strategies.
    display_results(fixed_results, "Fixed-size")
    display_results(paragraph_results, "Paragraph-aware")

