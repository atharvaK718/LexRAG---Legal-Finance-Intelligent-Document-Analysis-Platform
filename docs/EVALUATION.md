# Continuous Evaluation Framework

In Agentic AI, testing goes beyond unit tests. We must ensure that changes to prompts, chunking strategies, or model versions do not degrade the accuracy of the system.

## Evaluation Metrics

We run the following automated metrics on every Pull Request that modifies prompts or the generation pipeline:

1. **Faithfulness**: Measures if the generated answer can be entirely deduced from the retrieved context. Prevents hallucinations.
2. **Answer Relevance**: Measures how well the generated answer addresses the user's original query. Prevents evasive or generic answers.
3. **Context Precision**: Measures whether the hybrid retriever placed the most relevant chunks at the top of the context window.

## Running the Evaluation Suite

The evaluation suite uses a golden dataset of Legal and Financial QA pairs.

```bash
make eval
```

This will output a scorecard summarizing the performance. If the score drops below the defined `SIMILARITY_THRESHOLD` (e.g., 0.85), the CI pipeline will fail.
