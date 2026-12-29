# Evaluation v002: baseline
2026-12-28T16:59:32+00:00

| Dimension | Total / 40 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 28 | 1.4 | -1 vs v001 |
| correctness | 30 | 1.5 | -3 vs v001 |
| faithfulness | 25 | 1.25 | +0 vs v001 |
| citation | 24 | 1.2 | +6 vs v001 |

Answers without citations: 1. Expected page retrieved: 18/20.

## Changes per question since v001
- Q1: citation 0→2
- Q3: retrieval 1→0
- Q4: correctness 0→1
- Q5: retrieval 2→1, correctness 2→1, citation 0→2
- Q7: faithfulness 2→1, citation 2→1
- Q8: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2
- Q9: retrieval 2→0, correctness 2→0, faithfulness 1→0, citation 1→0
- Q10: retrieval 1→2, correctness 1→2, faithfulness 0→2, citation 0→2
- Q11: retrieval 2→0, correctness 2→0, faithfulness 1→0, citation 1→0
- Q12: retrieval 0→2
- Q13: retrieval 2→1, faithfulness 2→1
- Q14: faithfulness 2→1, citation 2→1
- Q15: faithfulness 1→2, citation 1→2
- Q16: retrieval 1→2, correctness 2→1, faithfulness 1→0
- Q18: retrieval 0→2, correctness 1→2, faithfulness 0→2, citation 0→2
- Q20: retrieval 2→0, correctness 2→0, faithfulness 1→0, citation 1→0

## Configuration changes
{
  "retriever": "pgvector+fts RRF → pgvector+fts RRF, no bibliography",
  "reranker": "none → cross-encoder/ms-marco-MiniLM-L-6-v2",
  "answer_options": "{'num_predict': 700, 'repeat_penalty': 1.15, 'repeat_last_n': 256} → {'num_predict': 700, 'repeat_penalty': 1.05, 'repeat_last_n': 256}",
  "prompt_hash": "7f7cd3eb → 639c8d0c",
  "api_code": "ce4264d8 → 3692d101",
  "quality_code": "None → b2dc5e0d"
}

## Questions scoring below 2
- Q3 (retrieval, correctness, faithfulness, citation): The answer correctly identifies the four QML model families but does not fully cover their roles as expected. The roles are partially covered but not as detailed as the expected points.
- Q4 (retrieval, correctness, faithfulness, citation): The answer correctly identifies the encoding strategy (basis, angle, amplitude) as a design parameter affecting QML robustness and trainability. However, it omits the other parameters (circuit depth, entangling topology, and readout observables) mentioned in the expected points. The passages do not explicitly state the effects of these parameters, leading to a partial correctness score. Additionally, the answer does not cite any specific passages, resulting in a score of 0 for citation.
- Q5 (retrieval, correctness, faithfulness): The passages do contain the expected evidence, the answer covers the expected points, and the claims in the answer are supported by the passages. The citations are present and relevant.
- Q7 (faithfulness, citation): The passages support the answer's claims about using flow-level statistics to detect anomalies without decrypting payloads. However, the answer does not explicitly mention 'flow-level QML classifiers' as stated in the question. The citation [3] is relevant but not directly supporting the claims.
- Q9 (retrieval, correctness, faithfulness, citation): The answer does not provide the security or operational optimization tasks for which QML may be useful as expected. Instead, it lists examples of tasks where QML has been applied, such as intrusion and anomaly detection, and botnet classification. The expected points include key-rotation scheduling, attack-graph path forecasting, and timely allocation of defense resources. These are not mentioned in the answer.
- Q11 (retrieval, correctness, faithfulness, citation): The answer does not address the expected points and is not supported by the passages. The passages discuss limitations of earlier QML studies, such as a single-task focus and lack of broader cybersecurity coverage, rather than the model detecting anomalies.
- Q13 (retrieval, faithfulness, citation): The answer correctly identifies QM-MUP as Quantum Machine Learning-based Malicious User Prediction and its purpose, but it incorrectly cites [1] as the source, which does not contain the relevant information. The passages [2] and [3] are more relevant to the answer.
- Q14 (faithfulness, citation): The passages correctly mention privacy-preserving techniques, specifically Local Differential Privacy (LDP), but do not cover other expected points like differential privacy, encrypted/secure circuit execution, quantum homomorphic encryption, or payload-free encrypted-traffic analytics. The answer is partially correct and supported by the passages, but lacks the expected breadth of privacy-related approaches.
- Q16 (correctness, faithfulness, citation): The answer is overly repetitive and contains many irrelevant claims. The retrieval is 2 because the expected points are mentioned, but the answer is not concise and contains many redundant claims. The correctness is 1 because the expected points are partially covered, but the answer is not accurate and contains many irrelevant claims. The faithfulness is 0 because the answer does not accurately reflect the passages. The citation is 0 because there are no citations provided.
- Q20 (retrieval, correctness, faithfulness, citation): The answer does not address the question about why RAG should avoid treating QML results as directly comparable without context. It also does not reference any of the provided passages.
