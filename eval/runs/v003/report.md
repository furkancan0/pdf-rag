# Evaluation v003: baseline
2026-12-28T17:53:51+00:00

| Dimension | Total / 40 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 38 | 1.9 | +10 vs v002 |
| correctness | 37 | 1.85 | +7 vs v002 |
| faithfulness | 35 | 1.75 | +10 vs v002 |
| citation | 34 | 1.7 | +10 vs v002 |

Answers without citations: 0. Expected page retrieved: 18/20.

## Changes per question since v002
- Q3: retrieval 0→2, correctness 1→2, faithfulness 1→2, citation 0→2
- Q4: retrieval 0→2, correctness 1→2, faithfulness 0→2, citation 0→2
- Q7: faithfulness 1→2, citation 1→0
- Q9: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2
- Q11: retrieval 0→2, correctness 0→2, faithfulness 0→1
- Q13: retrieval 1→2, faithfulness 1→2, citation 0→2
- Q14: retrieval 2→1, correctness 2→1, citation 1→2
- Q20: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2

## Configuration changes
{
  "answer_options": "{'num_predict': 700, 'repeat_penalty': 1.05, 'repeat_last_n': 256} → {'num_predict': 700, 'repeat_penalty': 1.1, 'repeat_last_n': 256}",
  "prompt_hash": "639c8d0c → 98ca90cf",
  "api_code": "3692d101 → 88df6db3"
}

## Questions scoring below 2
- Q5 (retrieval, correctness, faithfulness): The passages do contain the expected evidence, but the answer does not fully cover the expected points and is not entirely faithful to the passages. Citations are present and support the claims.
- Q7 (citation): The answer correctly identifies the use of flow-level QML classifiers for analyzing encrypted traffic without decrypting payloads, which is supported by the passages. However, it does not explicitly mention the use of flow-level statistics to detect anomalies while preserving privacy, which is a key point in the expected answer. The answer also lacks citations, which is noted.
- Q11 (faithfulness, citation): The answer correctly identifies a limitation of earlier QML cybersecurity studies, but it does not fully capture the expected points. The passage cited does not directly support the claim about scalability and broader cybersecurity coverage.
- Q14 (retrieval, correctness, faithfulness): The answer correctly identifies two privacy-related concepts from the passages: Local Differential Privacy (LDP) and Quantum feature mapping. However, it does not cover all the expected points and does not distinguish between the approaches as required.
- Q16 (correctness, faithfulness, citation): The answer covers more points than expected, and the passages do not support the claims made in the answer. The citations are not present in the provided passages.
