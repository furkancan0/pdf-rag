# Evaluation v006: baseline
2026-12-30T09:39:22+00:00

| Dimension | Total / 60 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 46 | 1.533 | first run |
| correctness | 44 | 1.467 | first run |
| faithfulness | 42 | 1.4 | first run |
| citation | 36 | 1.2 | first run |

Answers without citations: 4. Expected page retrieved: 24/27.
- Original 20: retrieval 38/40, correctness 36/40, faithfulness 34/40, citation 30/40
- Figure: retrieval 4/10, correctness 4/10, faithfulness 4/10, citation 2/10
- Table: retrieval 4/4, correctness 4/4, faithfulness 4/4, citation 4/4
- Unanswerable: retrieval 0/6, correctness 0/6, faithfulness 0/6, citation 0/6

## Questions scoring below 2
- Q1 (citation): The answer accurately covers the expected points and is supported by the passages. The passages cited are relevant and provide the necessary context.
- Q3 (faithfulness, citation): The passage mentions VQC, QSVM, and QCNN, but QGAN is not explicitly mentioned. The roles of the models are generally correct but not fully supported by the passages.
- Q9 (correctness, faithfulness, citation): The answer partially covers the expected points but does not directly address the specific security or operational optimization tasks for which QML may be useful. The passages are not correctly cited, and the answer is repetitive.
- Q11 (correctness, faithfulness, citation): The answer correctly identifies some limitations but does not fully cover the expected points. It misses the part about a single-task focus limiting broader cybersecurity coverage and generalizability across different subdomains. Additionally, the answer does not provide evidence from the passages, hence the low faithfulness and citation scores.
- Q18 (retrieval, correctness, faithfulness, citation): The answer does not contain the expected evidence from the passages. The passages mention adversarial scenarios such as evasion, data poisoning, and quantum-aware cross-domain attacks, but the answer only includes gradient-free adversarial attacks. The answer is also not fully supported by the passages.
- Q21 (retrieval, correctness, faithfulness, citation): The answer does not contain the expected points (QHTC, Hybrids, Embeddings) and instead lists unrelated items (Zero-day, APT, Polymorphism). The passages do not support the claims in the answer, and there are no citations provided.
- Q22 (retrieval, correctness, faithfulness, citation): RAG request failed: HTTPStatusError("Server error '500 Internal Server Error' for url 'http://api:8000/chat'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/500")
- Q23 (retrieval, correctness, faithfulness, citation): RAG request failed: ReadError('[Errno 104] Connection reset by peer')
- Q24 (citation): The passages correctly identify 'Malware Analysis' as the application numbered 4 in Figure 3, and the answer accurately covers the expected points without additional claims. The citations in the passages support the claims made in the answer.
- Q28 (retrieval, correctness, faithfulness, citation): Did not clearly refuse; check by hand
- Q29 (retrieval, correctness, faithfulness, citation): Did not clearly refuse; check by hand
- Q30 (retrieval, correctness, faithfulness, citation): Did not clearly refuse; check by hand
