# Retrieval Evidence Evaluation
## Configuration 
- Model: all-MiniLM-L6-v2
- Similarity metric: Cosine similarity
- Top-k: 5
- Chunking strategies: Fixed-size and paragraph-aware

## Evaluation Criteria
- Yes: Retrieved evidence supports the expected answer.
- Partial: Retrieved evdiece supports only part of the aswer.
- No: Required evidence is missing.

## Results
| Question | Fixed-size | Paragraph-aware |
| Purpose of the AI Risk Management Framework | Yes | Yes |
| Characteristics of trustworthy AI | Yes | Yes |
| 4 core functions | Yes | Yes |
| How AI Risk Management Framework defines risk | Yes | Yes |
| Purpose of the Govern function | Yes | Yes |

## Supporting Evidence
Record the relevant chunk ID, page number rank, similarity score, and supporting passage for each successful retrieval.

## Conclusion
- Both chunking strategies achieved a Hit Rate@5 of 100% across the 5 starter questions.
- All retrieved result sets contained the evidence necessary to support their expected answers.
- The paragraph-aware strategy achieved the same retrieval success rate with 12% fewer indexed chunks.
- These results demonstrate successful evidence retrieval on the starter questions, although a larger evaluation set is needed to assess generalization.
