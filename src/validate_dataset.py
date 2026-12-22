import json
import re
from pathlib import Path
from collections import Counter

# Define file paths.
CORPUS_PATH = Path("data/processed/chunks_paragraph.jsonl")
DATASET_PATH = Path("data/training/examples.jsonl")
TRAIN_PATH = Path("data/training/train.jsonl")
VALIDATION_PATH = Path("data/training/validation.jsonl")

INSUFFICIENT_EVIDENCE = (
    "Insufficient evidence in the retrieved passages."
)

# Load a JSONL file.
def load_jsonl(path):
    with open(path, "r", encoding='utf-8') as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]

# Load the corpus and datasets.
corpus = load_jsonl(CORPUS_PATH)
examples = load_jsonl(DATASET_PATH)
train_examples = load_jsonl(TRAIN_PATH)
validation_examples = load_jsonl(VALIDATION_PATH)

# Map source IDs to their original text.
chunk_lookup = {
    chunk["chunk_id"]: chunk["text"]
    for chunk in corpus
}

# Store validation errors.
errors = []


# Record the result of a validation check.
def check(condition, message):
    if not condition:
        errors.append(message)


# Extract and normalize a question.
def get_question(example):
    content = example["messages"][1]["content"]
    question = content.rsplit("\n\nQuestion:\n", 1)[1]

    return " ".join(question.lower().split())


# Extract the source IDs from the evidence.
def get_source_ids(example):
    content = example["messages"][1]["content"]
    evidence = content.rsplit("\n\nQuestion:\n", 1)[0]

    return set(
        re.findall(r"^Source ID: (\S+)$", evidence, re.MULTILINE)
    )

# Extract citation IDs from an answer.
def get_citations(answer):
    return set(
        re.findall(r"\[([^\[\]]+)\]", answer)
    )

# Check 1: Dataset sizes
check(len(examples) == 40, "Incorrect total dataset size.")
check(len(train_examples) == 32, "Incorrect training size.")
check(len(validation_examples) == 8, "Incorrect validation size.")


# Check 2: Message structure and content.
for index, example in enumerate(examples, start=1):
    messages = example.get("messages", [])
    roles = [
        message.get("role")
        for message in messages
    ]

    check(
        roles == ["system", "user", "assistant"],
        f"Example {index}: Incorrect message structure."
    )


# Stop if message structure is invalid.
if errors:
    for error in errors:
        print("FAIL: ", error)
    raise SystemExit(1)


# Check 3: Duplicate questions
questions = [
    get_question(example)
    for example in examples
]

check(
    len(questions) == len(set(questions)),
    "Duplicate questions detected."
)

# Check 4: Evidence and citation validity.
for index, example in enumerate(examples, start=1):
    content = example["messages"][1]["content"]
    answer = example["messages"][2]["content"]

    source_ids = get_source_ids(example)
    citations = get_citations(answer)

    check(
        bool(source_ids),
        f"Example {index}: Missing source ID."
    )

    check(
        source_ids.issubset(chunk_lookup),
        f"Example {index}: Invalid evidence source ID."
    )

    # Verify that the supplied evidence matches the corpus.
    evidence = content.rsplit("\n\nQuestion:\n", 1)[0]

    evidence = evidence.removeprefix("Evidence:\n")

    passages = evidence.split("\n\n---\n\n")

    for passage in passages:
        header, separator, passage_text = passage.partition("\nText: ")

        source_id = header.removeprefix("Source ID: ")

        check(
            bool(separator)
            and source_id in chunk_lookup
            and passage_text == chunk_lookup[source_id],
            f"Example {index}: Evidence does not match the corpus."        
        )

    # Check abstentions and grounded answers separately.
    if answer == INSUFFICIENT_EVIDENCE:
        check(
            not citations,
            f"Example {index}: Unexpected abstention citation."
        )

    else:
        check(
            bool(citations),
            f"Example {index}: Missing citations."
        )

        check(
            citations.issubset(chunk_lookup),
            f"Example {index}: Invalid citation ID."
        )

        check(
            citations.issubset(source_ids),
            f"Example {index}: Citations not found in evidence."
        )


# Check 5: Question leakage between splits.
train_questions = {
    get_question(example)
    for example in train_examples
}

validation_questions = {
    get_question(example)
    for example in validation_examples
}

question_overlap = train_questions & validation_questions

check(
    not question_overlap,
    f"Question leakage detected: {question_overlap}"
)


# Check 6: Evidence leakage between splits.
train_sources = set()
validation_sources = set()

for example in train_examples:
    train_sources.update(get_source_ids(example))

for example in validation_examples:
    validation_sources.update(get_source_ids(example))

source_overlap = train_sources & validation_sources

check(
    not source_overlap,
    f"Evidence leakage detected: {source_overlap}"
)


# Check 7: Split integrity.
def serialize(example):
    return json.dumps(example, sort_keys = True)

original_records = Counter(
    serialize(example)
    for example in examples
)

split_records = Counter(
    serialize(example)
    for example in train_examples + validation_examples
)

check(
    original_records == split_records,
    "The combined splits do not match the original dataset."
)


# Check 8: Abstention distribution.
def count_abstentions(dataset):
    return sum(
        example["messages"][2]["content"] == INSUFFICIENT_EVIDENCE
        for example in dataset
    )


total_abstentions = count_abstentions(examples)
train_abstentions = count_abstentions(train_examples)
validation_abstentions = count_abstentions(validation_examples)

check(total_abstentions == 8, "Incorrect total abstentions.")
check(train_abstentions == 6, "Incorrect training abstentions.")
check(validation_abstentions == 2, "Incorrect validation abstentions.")


# Display dataset statistics.
print("Total examples: ", len(examples))
print("Training examples: ", len(train_examples))
print("Validation examples: ", len(validation_examples))

print("\nTotal abstentions: ", total_abstentions)
print("Training abstentions: ", train_abstentions)
print("Validation abstentions: ", validation_abstentions)

print("\nDuplicate questions: ", len(questions) - len(set(questions)))
print("Question overlap: ", len(question_overlap))
print("Evidence overlap: ", len(source_overlap))


# Display final validation results.
if errors:
    print("\nDATASET VALIDATION FAILED")

    for error in errors:
        print("FAIL: ", error)

    raise SystemExit(1)

else:
    print("\nDATASET VALIDATION PASSED")
    print("All automated checks passed.")