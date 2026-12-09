# Grounded Answer Generation Evaluation

## Configuration
- Language model: Qwenj2.5 7B
- Inference engine: Ollama
- Embedding model: all-MiniLM-L6-v2
- Chunking strategy: Paragraph-aware
- Retrieval method: Cosine similarity
- Top-k: 5
- Temperature: 0
- Answerable questions: 5
- Unaswerable questions: 3


## Evaluation Criteria
- Answer correctness: The generated answer matches the expected answer.
- Groundedness: The generated claims are supported by the retrieved evidence.
- Citation validity: The cited source IDs exist in the retrieved evidence.
- Citation correctness: The cited passages support the corresponding claims.
- Abstention: The model avoids unsupported answers when evidence is insufficient.


## Answerable Questions
### 4 Core Functions
- Correct: Yes
- Grounded: Likely
- Valid citations: Unverified
- Correct Citations: Unverified

### Goal of AI RMF
- Correct: Not tested
- Grounded: Not tested
- Valid citations: Not tested
- Correct Citations: Not tested

### Govern Function
- Correct: Yes
- Grounded: Likely
- Valid citations: Unverified
- Correct Citations: Unverified

### Surface Area of Cylinder
- Correct: Yes
- Grounded: Yes
- Valid citations: Inconclusive
- Correct Citations: Inconclusive

### Volume of Circle
- Correct: Yes
- Grounded: Yes
- Valid citations: Inconclusive
- Correct Citations: Inconclusive

### Mandatory financial penalty
- Correct: Yes
- Grounded: Yes
- Valid citations: Inconclusive
- Correct Citations: Inconclusive


## Limitations
- Small evaluation dataset.
- Manual assessment of answer correctness and groundedness.
- Automated citation validation checks source IDs but not factual support.
- Evidence sufficiency is determined by the language model.
- Results do no guarantee reliability on unseen questions.

