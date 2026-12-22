import json
from pathlib import Path

# Define the dataset path.
DATASET_PATH = Path("data/training/examples.jsonl")

# Load the dataset.
with open(DATASET_PATH, "r", encoding='utf-8') as file:
    examples = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

# Display each example in a readable format.
for index, example in enumerate(examples, start=1):
    messages = example["messages"]
    print("=" * 80)
    print(f"EXAMPLE {index}")
    print("=" * 80)

    # Display the evidence and question.
    print(messages[1]["content"])

    # Display the expected answer.
    print("\nExpected Answer: ")
    print(messages[2]["content"])
    print()

    # Display the total number of examples.
    print("Total examples reviewed: ", len(examples))