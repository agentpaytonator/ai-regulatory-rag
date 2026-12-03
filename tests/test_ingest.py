# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read JSON data.
import json

# Define the path to the extracted PDF pages.
pages_path = Path("data/processed/pages.jsonl")

# Create a function to load the extracted pages.
def load_pages():
    # Open the JSONL file in read mode.
    with open(pages_path, "r", encoding='utf-8') as f:
        # Convert each JSON line into a dictionary and return a list of pages.
        return [json.loads(line) for line in f]


# Test that expected phrases from the source PDF survive extraction.
def test_expected_phrases():
    # Load the extracted PDF pages.
    pages = load_pages()

    # Combine the extracted text from all pages.
    full_text = " ".join(page["text"] for page in pages)

    # Normalize whitespace and convert the text to lowercase.
    full_text = " ".join(full_text.split()).lower()

    # Define important phrases expected in the source document.
    expected_phrases = [
        "AI Risk Management Framework",
        "Framing Risk",
        "Govern",
        "Map",
        "Measure",
        "Manage"
    ]

    # Verify that every expected phrase appears in the extracted text.
    for phrase in expected_phrases:
        assert phrase.lower() in full_text, f"Missing phrase: {phrase}"