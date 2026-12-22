# Training Dataset

## Objective
- Create a small, high-quality supervised fine-tuning dataset based on the NIST AI Risk Management Framework.
- The dataset is designed to teach grounded question answering, source citation, and appropriate abstention.

## Configuration
- Source: NIST AI RMF 1.0
- Target examples: 40
- Training examples: 8
- Split ratio: 80/20
- Format: conversational JSONL

## Quality Requirements
- No duplicate or near-duplicate examples.
- No unsupported answers.
- No invented source identifiers.
- No leakage between training and validation sets.
- Consistent abstention when evidence is insufficient.

## Scope
- This step focuses on dataset preparatiion and validation rather than fine-tuning a model.
- Dataset quality is prioritized over dataset size.


## Final Data Statistics
### Category: Total, Training, Validation
- Purpose and Scope: 5, 4, 1
- Trustworthy AI: 7, 6, 1
- GOVERN: 5, 4, 1
- MAP: 5, 4, 1
- MEASURE: 5, 4, 1
- MANAGE: 5, 4, 1
- Insufficient Evidence: 8, 6, 2
- Total: 40, 32, 8


# Dataset Construction
The dataset was constructed using paragraph-aware chunks extracted from the NIST AI Risk Management Framework (AI RMF 1.0).

Each example contains 3 messages:
- System: Grounded answering, citation, and abstention instructions.
- User: Supporting evdience and a question.
- Assistant: Expected grounded answer or abstention response.

Supporting passages are obtained directly from the original corpus rather than manually reconstructed.


## Dataset Splitting
- A manually stratified 80/20 split was used to preserve representation across all 7 categories.
- Examples sharing the same source chunk were assigned to the same split. The order of examples within each split was shuffled using a fixed random seed of 42 for reproducibility.


## Validation Results
All automated dataset validation checks passed.
### Validation Metric: Result
- Total examples: 40
- Training examples: 32
- Validation examples: 8
- Duplicate questions: 0
- Invalid citation IDs: 0
- Evidence integrity errors: 0
- Question overlap between splits: 0
- Source ID overlap between splits: 0
- Message structure errors: 0
- Split integrity: Passed
- Abstention distribution: Passed


## Reproducibility
The dataset can be regenerated, split, and validated using the following commands
- python src/create_dataset.py
- python src/split_dataset.py
- python src/validate_dataset.py


# Limitations
- The dataset contains only 40 examples from a single regulatory framework.
- The small validation set limits the statistical reliability of future model evaluations.
- Most answerable examples use a single supporting passage.
- Automated validation cannot guarantee semantic correctness or detect every unsupported claim.
- Exact duplicate detection does not guarantee the absence of semantic near-duplicates.
- Different source IDs may contain related or overlapping information.
- Some questions overlap with earlier RAG evaluation questions, limiting their usefulness as independent test questions.
- The abstention examples use deliberately selected evidence rather than naturally occurring retrieval failures.
- No actual model fine-tuning has been performed.


# Conclusion
- A Small structured dataset containing 40 examples was created and divided into 32 training examples and 8 validation examples.
- The dataset prioritizes grounded question answering, accurate source citation, appropriate abstention, and reproducibility over dataset size.
- All automated validation checks passed. The dataset is prepared for future supervised fine-tuning experiments, subject to the limiations described above.

