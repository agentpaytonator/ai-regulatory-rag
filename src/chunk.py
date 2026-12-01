# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read and write JSON data.
import json

# Define the path to the extracted PDF pages.
input_path = Path("data/processed/pages.jsonl")

# Create a list to store the extracted pages.
pages = []

# Open the JSONL file in read mode.
with open(input_path, "r", encoding="utf-8") as f:
    # Loop through each line in the JSONL file.
    for line in f:
        # Convert the JSON string into a Python dictionary.
        page = json.loads(line)

        # Add the page dictionary to the list.
        pages.append(page)

# Display the total number of loaded pages.
print("Pages loaded: ", len(pages))


# Define the maximum number of characters in each chunk.
chunk_size = 1000

# Define the number of characters shared between consecutive chunks.
overlap = 200

# Define a function to split text into overlapping fixed-size chunks.
def fixed_size_chunking(text, chunk_size, overlap):
    # Create a list to store the chunks.
    chunks = []
  
    # Set the starting character index.
    start = 0

    # Continue until all the text has been processed.
    while start < len(text):
        # Calculate the ending character index.
        end = start + chunk_size

        # Extract the text between the starting and ending indices.
        chunk = text[start:end]

        # Add the extracted chunk to the list.
        chunks.append(chunk)

        # Stop if the chunk reaches the end of the text.
        if end >= len(text):
            break

        # Advance the starting index while preserving overlap.
        start = end - overlap
    # Return the list of chunks.
    return chunks
    
# Select the text from the 5th PDF page.
sample_text = pages[4]["text"]

# Split the sample text into overlapping chunks.
sample_chunks = fixed_size_chunking(sample_text, chunk_size, overlap)

# Display the number of generated chunks.
print("Number of chunks:", len(sample_chunks))

# Display the first generated chunk.
print(sample_chunks[0])


# Define the title of the source document.
document_title = "NIST AI Risk Management Framework (AI RMF 1.0)"

# Create a list to store all fixed-size chunks with metadata.
fixed_chunks = []

# Loop through every extracted page.
for page in pages:
    # Split the page text into overlapping chunks.
    page_chunks = fixed_size_chunking(
        page["text"], chunk_size, overlap
    )
    # Loop through each chunk, starting the numbering at 1.
    for chunk_number, chunk in enumerate(page_chunks, start=1):
        # Store the chunk text and its associated metadata.
        fixed_chunks.append({
            "chunk_id": f"fixed_{page['page']}_{chunk_number}",
            "document_title": document_title,
            "source": page["source"],
            "page": page["page"],
            "strategy": "fixed",
            "text": chunk
        })

# Display the total number of generated fixed-size chunks.
print("Total fixed-size chunks: ", len(fixed_chunks))

# Display the first chunk and its metadata.
print(fixed_chunks[0])

# Define the output file path for fixed-size chunks.
fixed_output_path = Path("data/processed/chunks_fixed.jsonl")

# Open the output file in write mode.
with open(fixed_output_path, "w", encoding="utf-8") as f:
    # Loop through every fixed-size chunk.
    for chunk in fixed_chunks:
        # Convert the chunk dictionary into a JSON string and write it on a separate line.
        f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

# Display the location of the saved fixed-size chunks.
print("Saved fixed-size chunks to: ", fixed_output_path)

# Define the maximum number of characters in a paragraph-aware chunk.
max_chunk_size = 1000

# Define a function to split text into paragraph-aware chunks.
def paragraph_chunking(text, max_chunk_size):
    # Split the text into paragraphs using blank lines.
    paragraphs = text.split("\n\n")

    # Remove surrounding whitespace and exclude empty paragraphs.
    paragraphs = [
        paragraph.strip()
        for paragraph in paragraphs
        if paragraph.strip()
    ]

    # Create a list to store the generated chunks.
    chunks = []

    # Initialize an empty string to accumulate paragraphs.
    current_chunk = ""

    # Loop through each extracted paragraph.
    for paragraph in paragraphs:

        # Check if an individual paragraph exceeds the size ceiling.
        if len(paragraph) > max_chunk_size:

            # Save the accumulated chunk before splitting the large paragraph.
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            # Split the oversized paragraph into smaller chunks without overlap.
            chunks.extend(
                fixed_size_chunking(paragraph, max_chunk_size, 0)
            )

            # Move on to the next paragraph.
            continue

        # Combine the current chunk and the next paragraph.
        candidate = (current_chunk + "\n\n" + paragraph).strip()

        # Check if the combined text fits within the size ceiling.
        if len(candidate) <= max_chunk_size:
            current_chunk = candidate

        # Otherwise, save the current chunk and start a new one.
        else:
            chunks.append(current_chunk)
            current_chunk = paragraph

    # Save the final accumulated chunk if it is not empty.
    if current_chunk:
        chunks.append(current_chunk)

    # Return the list of generated chunks.
    return chunks


# Create a list to store all paragraph-aware chunks with metadata.
paragraph_chunks = []

# Loop through every extracted page.
for page in pages:
    # Split the page text into paragraph-aware chunks.
    page_chunks = paragraph_chunking(
        page["text"], max_chunk_size
    )

    # Loop through each chunk, starting the numbering at 1.
    for chunk_number, chunk in enumerate(page_chunks, start=1):
        # Store the chunk text and its associated metadata.
        paragraph_chunks.append({
            "chunk_id": f"paragraph_{page['page']}_{chunk_number}",
            "document_title": document_title,
            "source": page["source"],
            "page": page["page"],
            "strategy": "paragraph",
            "text": chunk
        })

# Display the total number of generated paragraph-aware chunks.
print("Total paragraph-aware chunks: ", len(paragraph_chunks))

# Display the first paragraph-aware chunk and its metadata.
print(paragraph_chunks[0])

# Display the maximum paragraph-aware chunk length.
print("Maximum paragraph-aware chunk length: ", max(len(chunk["text"]) for chunk in paragraph_chunks))


# Define the output file path for paragraph-aware chunks.
paragraph_output_path = Path("data/processed/chunks_paragraph.jsonl")

# Open the output file in write mode.
with open(paragraph_output_path, "w", encoding="utf-8") as f:
    # Loop through every paragraph-aware chunk.
    for chunk in paragraph_chunks:
        # Convert the chunk dictionary into a JSON string and write it on a separate line.
        f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

# Display the location of the saved paragraph-aware chunks.
print("Saved paragraph-aware chunks to: ", paragraph_output_path)


# Display a separator for the chunking comparison.
print("\n" + "=" * 60)
print("CHUNKING STRATEGY COMPARISON")

# Loop through both chunking strategies.
for strategy, chunks in [
    ("Fixed-size", fixed_chunks),
    ("Paragraph-aware", paragraph_chunks)
]:
    # Create a list containing the character length of each chunk.
    lengths = [len(chunk["text"]) for chunk in chunks]

    # Display the name of the chunking strategy.
    print("\nStrategy:", strategy)

    # Display the total number of chunks.
    print("Total chunks: ", len(chunks))

    # Display the shortest chunk length.
    print("Minimum chunk length: ", min(lengths))

    # Display the longest chunk length.
    print("Maximum chunk length:", max(lengths))

    # Calculate and displayu the average chunk length.
    print("Average chunk length: ", sum(lengths) / len(lengths))

    # Identify chunks that contain no meaningful text.
    empty_chunks = [
        chunk for chunk in chunks
        if not chunk["text"].strip()
    ]

    # Display the number of empty chunks.
    print("Empty chunks: ", len(empty_chunks))

    # Create a list of all chunk identifiers.
    chunk_ids = [chunk["chunk_id"] for chunk in chunks]

    # Calculate the number of duplicate chunk identifiers.
    duplicate_ids = len(chunk_ids) - len(set(chunk_ids))

    # Display the number of duplicate chunk identifiers.
    print("Duplicate chunk IDs: ", duplicate_ids)

    # Identify chunks that exceed the size ceiling.
    oversized_chunks = [
        chunk for chunk in chunks
        if len(chunk["text"]) > 1000
    ]

    # Display the number of oversized chunks.
    print("Oversized chunks:", len(oversized_chunks))

    # Define the required metadata fields for every chunk.
    required_fields = [
        "chunk_id",
        "document_title",
        "source",
        "page",
        "strategy",
        "text"
    ]

    # Identify chunks with missing or empty required fields.
    incomplete_chunks = [
        chunk for chunk in chunks
        if any(not chunk.get(field) for field in required_fields)
    ]

    # Display the number of chunks with incomplete metadata.
    print("Incomplete chunks: ", len(incomplete_chunks))


# Select a PDF page for comparing chunk boundries.
sample_page_number = 10

# Select fixed-size chunks from the sample page.
sample_fixed = [
    chunk for chunk in fixed_chunks
    if chunk["page"] == sample_page_number
]

# Select paragraph-aware chunks from the same page.
sample_paragraph = [
    chunk for chunk in paragraph_chunks
    if chunk["page"] == sample_page_number
]

# Loop through both chunking strategies for the selected page. 
for strategy, chunks in [
    ("Fixed-size", sample_fixed),
    ("Paragraph-aware", sample_paragraph)
]:
    # Display the strategy name and page number.
    print("\n" + "=" * 60)
    print("Strategy:", strategy)
    print("Page:", sample_page_number)

    # Loop through each chunk on the selected page.
    for chunk in chunks:
        # Display the chunk identifier and character length.
        print("\nChunk ID:", chunk["chunk_id"])
        print("Length:", len(chunk["text"]))

        # Display the first 100 characters of the chunk.
        print("Beginning:", chunk["text"][:100])

        # Display the last 100 characters of the chunk.
        print("Ending:", chunk["text"][-100:])