# Evaluation v001: baseline
2026-12-28T13:16:09+00:00

| Dimension | Total / 40 | Average / 2 | Change in total |
|---|---|---|---|
| retrieval | 29 | 1.45 | first run |
| correctness | 33 | 1.65 | first run |
| faithfulness | 25 | 1.25 | first run |
| citation | 18 | 0.9 | first run |

## Questions scoring below 2
- Q1 (citation): The answer accurately reflects the content of the passages, mentioning the combination of quantum and classical learning, the use of quantum states, and the hybrid approach. The citations in the passages are correctly referenced and support the claims made in the answer.
- Q3 (retrieval, correctness, faithfulness, citation): The passages contain the expected evidence, the answer covers the expected points, and each claim in the answer is supported by the passages. The citations are present and correctly linked.
- Q4 (retrieval, correctness, faithfulness, citation): The passages do not contain the expected evidence regarding the data-encoding strategies and their effects on QML robustness and trainability. The answer provided does not cover the expected points and the claims are not supported by the passages.
- Q5 (faithfulness, citation): The passages do not explicitly mention the specific application areas of Threat Detection, DGA Botnet Detection, Adversarial Attacks, and Data Handling and Privacy. However, Anomaly Detection and Malware Analysis are correctly identified. The answer partially covers the expected points, but the faithfulness score is lower due to the missing application areas.
- Q8 (retrieval, correctness, faithfulness, citation): The answer does not cover the expected points and the claims are not supported by the passages. The passages suggest that quantum generative models can simulate realistic attack traces and counterfactual scenarios, which supports red-team training and pre-deployment stress testing. The answer instead focuses on anomaly detection and application domains, which are not directly related to the expected points.
- Q9 (faithfulness, citation): The passages do contain relevant information, but the answer does not fully cover the expected points and the claims are not fully supported by the passages.
- Q10 (retrieval, correctness, faithfulness, citation): The answer partially covers the expected points but does not mention the specific hardware and algorithmic limitations such as noise and scaling limits, feature-mapping overhead, and optimization difficulties. The citations provided do not support the claims made in the answer.
- Q11 (faithfulness, citation): The passages do contain the expected evidence, and the answer covers the expected points. However, the faithfulness and citation scores are lower because the answer does not directly cite the passages and does not fully capture the exact limitations mentioned in the passages.
- Q12 (retrieval): The answer correctly reports the accuracy and F1 score for the hybrid QGAN framework by Cirillo et al. on the NSL-KDD dataset. The claims are directly supported by the passages, and the citations are accurate.
- Q13 (citation): The answer correctly identifies QM-MUP as Quantum Machine Learning-based Malicious User Prediction and its purpose, which is to identify attackers in cloud environments before they gain access to sensitive data. The passages support this claim, and the answer does not introduce unsupported claims. However, the passages also discuss other QML applications, which are not directly relevant to the answer.
- Q15 (faithfulness, citation): The answer correctly identifies the reasons for recommending leakage-aware dataset splits and fixed dataset splits/random seeds, but it does not fully capture the specific points about preventing temporal or cross-task leakage and making experiments reproducible and comparisons auditable. The citation [1] is relevant but not directly supporting the claims made in the answer.
- Q16 (retrieval, faithfulness, citation): The passages do not directly list the specific metrics as expected. The answer covers the expected points but the faithfulness score is reduced due to the lack of explicit mention of all expected metrics. Citations are not provided for the claims.
- Q18 (retrieval, correctness, faithfulness, citation): The answer mentions gradient-free attacks, which are not explicitly stated in the passages. The passages do mention evasion, data poisoning, and quantum-aware cross-domain attacks, which are not covered in the answer. The citation is incorrect as no citations are provided.
- Q20 (faithfulness, citation): The answer correctly identifies the need for context in comparing QML results but does not fully cover the expected points regarding the variability in datasets, tasks, baselines, and evaluation protocols. The passages cited are relevant but not directly supporting all claims.
