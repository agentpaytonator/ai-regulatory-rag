import json
import random
from pathlib import Path

# Define file paths.
DATASET_PATH = Path("data/training/examples.jsonl")
TRAIN_PATH = Path("data/training/train.jsonl")
VALIDATION_PATH = Path("data/training/validation.jsonl")

# Load all examples.
with open(DATASET_PATH, "r", encoding='utf-8') as file:
    examples = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

# Ensure the dataset has the expected number of examples.
assert len(examples) == 40

# Select validation examples using one-based numbering
validation_numbers = {
    4, # Purpose and scope
    11, # Trustworthy AI
    17, # GOVERN
    21, # MAP
    26, # MEASURE
    31, # MANAGE
    35, # Insufficient evidence
    39  # Insufficient evidence
}

train_examples = []
validation_examples = []

# Assign each example to its corresponding split.
for index, example in enumerate(examples, start=1):
    if index in validation_numbers:
        validation_examples.append(example)
    else:
        train_examples.append(example)

# Set a random seed for reproducibility.
random.seed(42)

# Shuffle the order within each split.
random.shuffle(train_examples)
random.shuffle(validation_examples)

# Save the training dataset.
with open(TRAIN_PATH, "w", encoding='utf-8') as file:
    for example in train_examples:
        file.write(
            json.dumps(example, ensure_ascii = False) + "\n"
        )

# Save the validation dataset.
with open(VALIDATION_PATH, "w", encoding='utf-8') as file:
    for example in validation_examples:
        file.write(
            json.dumps(example, ensure_ascii = False) + "\n"
        )

# Display dataset statistics.
print("Total examples: ", len(examples))
print("Training examples: ", len(train_examples))
print("Validation examples: ", len(validation_examples))

print("Training dataset saved to: ", TRAIN_PATH)
print("Validation dataset saved to: ", VALIDATION_PATH)