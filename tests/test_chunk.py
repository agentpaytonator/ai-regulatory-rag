# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read JSON data.
import json

# Import subprocess to execute the chunking script.
import subprocess

# Import sys to access the current Python interpreter.
import sys


# Define the file paths for both chunking dictionaries.
fixed_path = Path("data/processed/chunks_fixed.jsonl")
paragraph_path = Path("data/processed/chunks_paragraph.jsonl")


# Create a function to load chunks from a JSONL file.
def load_chunks(file_path):
    # Open the specified JSONL file in read mode.
    with open(file_path, "r", encoding='utf-8') as f:
        # Convert each JSON line into a dictionary and return a list of chunks.
        return [json.loads(line) for line in f]


# Test that neither chunking strategy produces empty chunks.
def test_no_empty_chunks():
    # Loop through the output files of both chunking strategies.
    for file_path in [fixed_path, paragraph_path]:
        # Load the chunks from the current JSONL file.
        chunks = load_chunks(file_path)

        # Verify that the file contains at least one chunk.
        assert len(chunks) > 0, f"No chunks found in {file_path}"

        # Loop through every chunk.
        for chunk in chunks:
            # Verify that the chunk contains nonempty text after removing whitespace.
            assert chunk["text"].strip(), f"Empty chunk: {chunk['chunk_id']}"


# Test that every chunk has a nonempty and unique ID.
def test_chunk_ids():
    # Loop through both chunking strategies.
    for file_path in [fixed_path, paragraph_path]:
        # Load the chunks from the current JSONL file.
        chunks = load_chunks(file_path)

        # Extract the ID of every chunk.
        chunk_ids = [chunk["chunk_id"] for chunk in chunks]

        # Verify that every chunk ID is a nonempty string.
        assert all(
            isinstance(chunk_id, str) and chunk_id.strip()
            for chunk_id in chunk_ids
        ), "Invalid chunk ID"

        # Verify that no two chunks share the same ID.
        assert len(chunk_ids) == len(set(chunk_ids)), "Duplicate chunk IDs"


# Test that chunk IDs remain stable across repeated executions.
def test_chunk_id_stability():
    # Store the original chunk IDs for both strategies.
    original_ids = {
        file_path: [chunk["chunk_id"] for chunk in load_chunks(file_path)]
        for file_path in [fixed_path, paragraph_path]
    }

    # Rerun the chunking script using the current Python interpreter.
    subprocess.run([sys.executable, "src/chunk.py"], check=True)

    # Loop through both chunking strategies.
    for file_path in [fixed_path, paragraph_path]:
        # Load the regenerated chunk IDs.
        new_ids = [
            chunk["chunk_id"]
            for chunk in load_chunks(file_path)
        ]

    # Verify that the regenerated IDs match the original IDs.
    assert original_ids[file_path] == new_ids, f"Unstable IDs in {file_path}"


# Test that every chunk contains valid source metadata.
def test_chunk_metadata():
    # Define the required metadata fields.
    required_fields= [
        "chunk_id",
        "document_title",
        "source",
        "page",
        "strategy"
    ]

    # Loop through both chunking strategies.
    for file_path in [fixed_path, paragraph_path]:
        # Load the chunks from the current JSONL file.
        chunks = load_chunks(file_path)

        # Loop through every chunk.
        for chunk in chunks:
            # Verify that every required metadata field exists and is nonempty.
            for field in required_fields:
                assert chunk.get(field), f"Missing metadata: {field}"

            # Verify that the source filename is correct
            assert chunk["source"] == "nist-ai-rmf.pdf"

            # Verify that the page number is a positive integer.
            assert isinstance(chunk["page"], int)
            assert chunk["page"] > 0

            # Verify that the chunking strategy matches the file.
            expected_strategy = "fixed" if file_path == fixed_path else "paragraph"
            assert chunk["strategy"] == expected_strategy


# Test that all chunks remain within the intended size bounds.
def test_chunk_size_bounds():
    # Define the maximum allowed chunk size in characters.
    max_chunk_size = 1000

    # Loop through both chunking strategies.
    for file_path in [fixed_path, paragraph_path]:
        # Load the chunks from the current JSONL file.
        chunks = load_chunks(file_path)

        # Loop through every chunk.
        for chunk in chunks:
            # Calculate the number of characters in the chunk.
            chunk_length = len(chunk["text"])

            # Verify that the chunk length is within the allowed bounds.
            assert 0 < chunk_length <= max_chunk_size, (
                f"Invalid chunk size: {chunk['chunk_id']} ({chunk_length} characters)"
            )