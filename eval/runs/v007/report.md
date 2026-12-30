# Evaluation v007: crash-refusal-figure
2026-12-30T10:28:54+00:00

| Dimension | Total / 60 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 44 | 1.467 | -2 vs v006 |
| correctness | 45 | 1.5 | +1 vs v006 |
| faithfulness | 45 | 1.5 | +3 vs v006 |
| citation | 23 | 0.767 | -13 vs v006 |

Answers without citations: 17. Expected page retrieved: 26/27.
- Original 20: retrieval 32/40, correctness 33/40, faithfulness 34/40, citation 14/40
- Figure: retrieval 4/10, correctness 4/10, faithfulness 3/10, citation 1/10
- Table: retrieval 2/4, correctness 2/4, faithfulness 2/4, citation 2/4
- Unanswerable: retrieval 6/6, correctness 6/6, faithfulness 6/6, citation 6/6

## Changes per question since v006
- Q2: citation 2→0
- Q3: faithfulness 1→2
- Q4: retrieval 2→0, correctness 2→0, faithfulness 2→0, citation 2→0
- Q5: citation 2→0
- Q7: citation 2→0
- Q8: citation 2→0
- Q9: correctness 1→2, faithfulness 1→2, citation 0→2
- Q10: citation 2→0
- Q11: retrieval 2→0, correctness 1→0
- Q16: citation 2→0
- Q17: citation 2→0
- Q19: retrieval 2→0, correctness 2→1, citation 2→0
- Q21: retrieval 0→1, correctness 0→1
- Q23: retrieval 0→2, correctness 0→2, faithfulness 0→2
- Q24: retrieval 2→0, correctness 2→0, faithfulness 2→0
- Q25: retrieval 2→1, correctness 2→1, faithfulness 2→1, citation 2→1
- Q26: retrieval 2→0, correctness 2→0, faithfulness 2→0, citation 2→0
- Q28: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2
- Q29: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2
- Q30: retrieval 0→2, correctness 0→2, faithfulness 0→2, citation 0→2

## Configuration changes
{
  "prompt_hash": "68bda10a → bb853748",
  "api_code": "e94ecb47 → 0cf00b3a",
  "quality_code": "b2dc5e0d → a471c830"
}

## Questions scoring below 2
- Q1 (citation): The answer accurately captures the essence of QML as described in the passages, mentioning the combination of quantum and classical learning, the use of quantum states, and alternate formulations. The passages are correctly referenced, and the claims are supported by the provided text.
- Q2 (citation): The answer correctly identifies the roles of classical and quantum components in a hybrid QML workflow, aligning with the expected points. The passages cited support these claims, and the answer does not introduce unsupported claims.
- Q3 (citation): The answer correctly identifies the four QML model families and their roles, aligning with the expected points. The passages support the claims, and the citations are relevant.
- Q4 (retrieval, correctness, faithfulness, citation): The passages do not contain the specific information about the data-encoding strategies (basis, angle, and amplitude encoding) and their interactions with circuit depth, entangling topology, and readout observables. The passages discuss QML in general and some encoding methods, but not in the context of robustness and trainability as specified in the expected points.
- Q5 (citation): The answer covers the expected points and is supported by the passages. The passages cited as [n] support the claims they are attached to.
- Q7 (citation): The answer accurately covers the expected points and is supported by the passages. The citations are appropriately referenced.
- Q8 (citation): The answer covers the expected points and is supported by the passages. The passages cited as [3] directly support the claims made in the answer.
- Q10 (citation): The answer correctly identifies the key limitations mentioned in the passages, and these limitations are accurately supported by the provided text. The answer does not introduce unsupported claims and is faithful to the information given in the passages.
- Q11 (retrieval, correctness, faithfulness, citation): The passages do not contain the specific information requested in the answer. The answer is also incorrect as it states that the sources do not contain the information, which is not supported by the passages.
- Q16 (citation): The answer covers the expected points and is supported by the passages. The passages mention the need for clear reporting of resources, monitoring calibration drift, and using temporally ordered streaming benchmarks. The answer also includes additional relevant points from the passages.
- Q17 (citation): The answer correctly identifies the reason for recommending temporally ordered, streaming benchmarks, and the passages support this claim. The answer does not introduce unsupported claims and is faithful to the provided passages.
- Q18 (retrieval, correctness, faithfulness, citation): The answer does not provide any information from the passages and does not cover the expected points.
- Q19 (retrieval, correctness, citation): The passages do not contain the exact information requested, but the answer provided covers the expected points and is faithful to the passages. However, the answer is not fully supported by the citations given.
- Q21 (retrieval, correctness, faithfulness, citation): The answer correctly identifies QHTC and Hybrids as items under DGA Botnet Detection, but incorrectly includes APTs, which is not relevant to the question. The passages do not support APTs as part of DGA Botnet Detection. Additionally, there are no citations provided for the claims made in the answer.
- Q22 (retrieval, correctness, faithfulness, citation): The passages do not contain the specific information about the three steps in the Quantum Pre-processing column of the QML-IDS flowchart. The answer is not correct or supported by the provided passages.
- Q23 (citation): The passages correctly identify the gates in the feature map and variational circuits as requested. The answer accurately reflects the information provided in the passages.
- Q24 (retrieval, correctness, faithfulness, citation): The passages do not contain the specific information about which application is numbered 4 in Figure 3. The passages describe the applications but do not explicitly state that Malware analysis is application 4.
- Q25 (retrieval, correctness, faithfulness, citation): The answer covers the expected points but does not directly match the exact phrasing in the passages. The citations are not directly linked to the claims in the answer, but the information provided is relevant.
- Q26 (retrieval, correctness, faithfulness, citation): The passages do not provide the specific information required to identify the two surveys that do not include hybrid quantum-classical models and their primary focus. The passages discuss various surveys and their focuses but do not explicitly state which surveys lack hybrid quantum-classical models.
