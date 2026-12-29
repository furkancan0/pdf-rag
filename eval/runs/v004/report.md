# Evaluation v004: baseline
2026-12-29T12:10:07+00:00

| Dimension | Total / 40 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 35 | 1.75 | -3 vs v003 |
| correctness | 36 | 1.8 | -1 vs v003 |
| faithfulness | 34 | 1.7 | -1 vs v003 |
| citation | 25 | 1.25 | -9 vs v003 |

Answers without citations: 3. Expected page retrieved: 19/20.

## Changes per question since v003
- Q1: citation 2→0
- Q3: retrieval 2→1, correctness 2→1, faithfulness 2→1
- Q4: retrieval 2→0, correctness 2→1, faithfulness 2→1, citation 2→0
- Q5: retrieval 1→2, correctness 1→2, faithfulness 1→2
- Q7: citation 0→2
- Q8: faithfulness 2→1, citation 2→1
- Q11: retrieval 2→0, correctness 2→0, faithfulness 1→0
- Q12: citation 2→0
- Q14: retrieval 1→2, correctness 1→2, faithfulness 1→2
- Q16: correctness 1→2, faithfulness 0→2
- Q17: citation 2→0
- Q18: faithfulness 2→1, citation 2→0

## Configuration changes
{
  "top_k": "None → 8",
  "prompt_hash": "98ca90cf → 68bda10a",
  "api_code": "88df6db3 → e94ecb47"
}

## Questions scoring below 2
- Q1 (citation): The answer accurately covers the expected points and is supported by the passages. The passages cited as [n] support the claims they are attached to.
- Q3 (retrieval, correctness, faithfulness): The passages contain the expected evidence, the answer covers the expected points, and every claim in the answer is supported by the passages. The citations provided are correct and relevant.
- Q4 (retrieval, correctness, faithfulness, citation): The passages do not contain the expected evidence, but the answer covers the expected points and is faithful to the passages. However, there are no citations provided.
- Q8 (faithfulness, citation): The passages do contain the expected evidence, and the answer covers the expected points. However, the faithfulness is partially correct as it includes claims not directly supported by the passages, and the citations are not fully accurate.
- Q11 (retrieval, correctness, faithfulness, citation): The answer does not accurately reflect the passage's content. The passages indicate that the limitation is specifically the single-task focus, which limits broader cybersecurity coverage and generalizability, and the lack of hybrid designs or broader benchmarking. The answer incorrectly mentions scalability issues and practical benchmarks, which are not explicitly stated as limitations in the passages.
- Q12 (citation): The passages correctly report the accuracy and F1 score for the hybrid QGAN framework by Cirillo et al. on the NSL-KDD dataset. However, the citation [2] is not present in the provided passages.
- Q16 (citation): The answer covers the expected points and is supported by the passages. The passages cited as [n] support the claims they are attached to.
- Q17 (citation): The answer correctly identifies the reasons for recommending temporally ordered, streaming benchmarks, and these reasons are supported by the passages. The citations are accurate and relevant.
- Q18 (faithfulness, citation): The answer correctly identifies the adversarial scenarios recommended by the paper, but it does not fully cover the expected points, such as the focus on worst-case behavior and adaptive-adversary weaknesses. The citation is incorrect and incomplete.
