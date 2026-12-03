## Version-One Scope

- Input: A question about NIST AI Risk Management Framework (AI RMF 1.0)
- Output: An answer with the supporting source passage
- Interface: Command line
- Not included: User accounts, cloud deployment, elaborate UI, or a large document corpus


## Inspect Before Indexing

Inspection Performed
- The pages have been inspected from the beginning, middle, and end of the document.
- Made sure there are no broken words, repeated headers, and blank pages.
- Made sure the text is readable and in order.
- Searched for section headings to evaluate section boundaries.

Known Extraction Defects
- No broken words, repeated headers and footers, blank pages, nor lost section boundaries.

Current Limitations
- Page numbers correpsond to the physical PDF pages rather than matching the printed page numbers.
- Section headings are not stored as separate metadata fields.
- Text extraction quality may be differ across pages.
- No automated text-cleaning process has been implemeneted yet.


## Implement Two Chunking Strategies

Strategy A: Fixed-Size Chunking
- Chunk size: 1000 characters
- Overlap: 200 characters
- Stride: 800 characters
- Total chunks generated: 150 chunks

Strategy B: Paragraph-Aware Chunking
- Maximum chunk size: 1000 characters
- Paragraph boundries identified using blank lines.
- Consecutive paragraphs combined when they fit within the size ceiling.
- Oversized paragraphs split using fixed-size chunking without overlap.
- Total chunks generated: 132 chunks

Metadata
- Each chunk contains
    - Chunk identifier
    - Document title
    - Source filename
    - PDF page number
    - Chunking strategy
    - Extracted text

Known Limitations
- Fixed-size chunking may split words and sentences.
- Paragraph-aware chunking depends on the quality of the extracted paragraph boundries.
- Oversized paragraphs may still be split in the middle of words of sentences.
- Neighbor strategy combines text across page boundries.
- Chunk sizes are measured in characters rather than tokens.

Observations
- Paragraph-aware chunking generated 18 fewer chunks than fixed-size chunking. This represents a 12% reduction.
- Retrieval evaluation will be needed to determine which strategy produces more relevant results.


## Automated Testing

Known Limitations
- Tests currently depend on previously generated JSONL files.
- Chunk ID stability testing regenerates and overwrites the processed chunk files.
- Expected phrase testing verifies selected phrases rather than the entire document.
- Metadata testing verifies field prescence and basic validity, but not exact source passage alignment.
- Chunk sizes are measured in characters rather than tokens.

Conclusion
- All 6 automated tests passed, satisfying the extraction and chunking testing requirements. These tests give a basis for detecting regression when modifying the ingestion and chunking pipeline.