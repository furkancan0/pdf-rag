# Evaluation v005: baseline
2026-12-29T13:37:29+00:00

| Dimension | Total / 40 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 37 | 1.85 | +2 vs v004 |
| correctness | 39 | 1.95 | +3 vs v004 |
| faithfulness | 38 | 1.9 | +4 vs v004 |
| citation | 37 | 1.85 | +12 vs v004 |

Answers without citations: 0. Expected page retrieved: 19/20.

## Changes per question since v004
- Q1: citation 0→2
- Q4: correctness 1→2, faithfulness 1→2
- Q8: faithfulness 1→2, citation 1→2
- Q10: faithfulness 2→1, citation 2→1
- Q11: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2
- Q12: citation 0→2
- Q16: citation 0→2
- Q17: citation 0→2
- Q18: faithfulness 1→2, citation 0→2

## Configuration changes
{
  "llm": "qwen2.5vl:3b → llama3.1:8b"
}

## Questions scoring below 2
- Q3 (retrieval, correctness, faithfulness): The passages do contain the expected evidence, the answer covers the expected points, and the claims in the answer are supported by the passages. The citations are correct and relevant.
- Q4 (retrieval, citation): The answer correctly identifies the encoding strategies (basis, angle, amplitude) as design choices that affect QML robustness and trainability. However, it does not explicitly mention the depth of the circuit, entangling topology, and readout observables, which are also expected points. Additionally, there are no citations provided, leading to a score of 0 for citation.
- Q10 (faithfulness, citation): The answer covers the expected points and is supported by the passages, but it includes some limitations that are not directly related to the practical hardware and algorithmic limitations for QML cybersecurity systems, such as high costs and unclear regulatory standards. The citations are mostly correct but some are not directly related to the limitations mentioned.
