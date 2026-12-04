# Import tools for handling file paths.
from pathlib import Path

# Import the JSON library to read JSON data.
import json

# Define the file paths for both chunking strategies.
fixed_path = Path("data/processed/chunks_fixed.jsonl")
paragraph_path = Path("data/processed/chunks_paragraph.jsonl")

# Define the path to the Markdown output file.
output_path = Path("results/chunk_samples.md")

# Create a function to load chunks from a JSONL file.
def load_chunks(file_path):
    # Open the specified JSONL file in read mode.
    with open(file_path, "r", encoding="utf-8") as f:
        # Convert each JSON line into a dictionary.
        return [json.loads(line) for line in f]

# Load the chunks from both chunking strategies.
fixed_chunks = load_chunks(fixed_path)
paragraph_chunks = load_chunks(paragraph_path)

# Display the number of loaded chunks for each strategy.
print("Fixed-size chunks loaded:", len(fixed_chunks))
print("Paragraph-aware chunks loaded:", len(paragraph_chunks))

# Create a function to select evenly spaced chunks.
def select_samples(chunks, num_samples):
    # Calculate evenly spaced indices across the chunk list.
    indices = [
        round(i * (len(chunks) - 1) / (num_samples - 1))
        for i in range(num_samples)
    ]

    # Return the chunks at the selected indices.
    return [chunks[index] for index in indices]

# Select 5 chunks from each chunking strategy.
fixed_samples = select_samples(fixed_chunks, 5)
paragraph_samples = select_samples(paragraph_chunks, 5)

# Combine the selected samples into one list.
samples = fixed_samples + paragraph_samples

# Display the total number of selected samples.
print("Total samples selected: ", len(samples))

# Display the ID of each selected chunk.
for chunk in samples:
    print(chunk["chunk_id"])


# Create a list to store the Markdown content.
markdown_lines = [
    "# Representative Chunk Sample",
    "",
    "Five fixed-size chunks and five paragraph-aware chunks.",
    ""
]

# Loop through the selected chunks, starting the numbering at 1.
for sample_number, chunk in enumerate(samples, start=1):
    # Add the sample heading.
    markdown_lines.append(f"### Sample {sample_number}")

    # Add the chunk metadata.
    markdown_lines.append(f"- **Chunk ID:** {chunk['chunk_id']}")
    markdown_lines.append(f"- **Document:** {chunk['document_title']}")
    markdown_lines.append(f"- **Source:** {chunk['source']}")
    markdown_lines.append(f"- **Page:** {chunk['page']}")
    markdown_lines.append(f"- **Strategy:** {chunk['strategy']}")
    markdown_lines.append(f"- **Length:** {len(chunk['text'])} characters")

    # Add a heading for the extracted text.
    markdown_lines.append("")
    markdown_lines.append("### Chunk Text")
    markdown_lines.append("")

    # Add the original chunk text without modifying it.
    markdown_lines.append(chunk["text"])

    # Add a horizontal separator (-) between samples.
    markdown_lines.append("")
    markdown_lines.append("---")
    markdown_lines.append("")

# Combine the Markdown lines into a single string.
markdown_content = "\n".join(markdown_lines)

# Display a preview of the Markdown content.
print(markdown_content[:1500])


# Create the output directory.
output_path.parent.mkdir(parents=True, exist_ok=True)
    
# Open the Markdown file in write mode.
with open(output_path, "w", encoding="utf-8") as f:
    # Write the formatted Markdown content to the file.
    f.write(markdown_content)

# Display the location of the saved Markdown file.
print("Chunk samples saved to: ", output_path)

# Display the total number of exported chunks.
print("Total samples exported: ", len(samples))