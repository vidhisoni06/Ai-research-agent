# Research Report: Security risks of large language models

## Abstract

Large language models trained on massive internet data create risks of personally identifiable information leakage [S13]. Adversaries can perform training data extraction attacks to recover individual training examples by querying language models [S7].

## Introduction

Integration of LLMs into popular applications creates vulnerabilities leading to both inadvertent data leakage and malicious exfiltration [S15]. Prompt injection exploits the way language models treat system prompts, user input, and retrieved documents as a single instruction stream [S1].

## Research Objectives

- What are the primary vulnerabilities associated with prompt injection attacks in enterprise large language model deployments?
- How do large language models inadvertently memorize and leak sensitive personally identifiable information during inference?
- What mechanisms enable automated extraction of proprietary training data from commercial large language models?

## Methodology

Sources came from Tavily web search and arXiv. Only part of each text was analyzed (abstracts for papers). Claims were checked against quoted passages by code and an AI model. The narrative sections are AI-written and were not separately fact-checked.

## Main Findings

- **Prompt Injection** (supported): Prompt injection exploits the way language models treat system prompts, user input, and retrieved documents as a single instruction stream. [S1]

- **Prompt Injection** (partial): RAG-enabled AI agents face significant security vulnerabilities regarding prompt injection attacks across multiple test categories. [S12]

- **Privacy Leakage** (supported): Large language models trained on massive internet data create risks of personally identifiable information leakage. [S13]

- **Privacy Leakage** (supported): Cross-lingual privacy leakage occurs when models reveal private information when queried in another language. [S14]

- **Privacy Leakage** (supported): Integration of LLMs into popular applications creates vulnerabilities leading to both inadvertent data leakage and malicious exfiltration. [S15]

- **Training Data Extraction** (supported): Adversaries can perform training data extraction attacks to recover individual training examples by querying language models. [S7]

- **Training Data Extraction** (supported): Training data extraction attacks aim to recover specific data points from the training set, such as personal details. [S9]

## Detailed Analysis

Training data extraction attacks aim to recover specific data points from the training set, such as personal details [S9]. Furthermore, cross-lingual privacy leakage occurs when models reveal private information when queried in another language [S14].

## Challenges and Limitations

RAG-enabled AI agents suggest significant security vulnerabilities regarding prompt injection attacks across multiple test categories [S12].

## Conclusion

Addressing these security risks requires mitigating both prompt injection and data extraction threats in large language models.

## References

- [S1] Prompt injection attacks: What are they and how to defend against them — WorkOS. (date not available). https://workos.com/blog/prompt-injection-attacks

- [S7] Extracting Training Data from Large Language Models – ScienceOpen. (date not available). https://www.scienceopen.com/document?vid=02c53cf7-d027-4194-9ef8-1930341fdd6a

- [S9] Medium. (date not available). https://medium.com@medium.com/@zehraarshad/cracking-open-the-black-box-understanding-model-extraction-attacks-on-large-language-models-llms-03ce2370c82a

- [S12] Securing AI Agents Against Prompt Injection Attacks. Badrinath Ramakrishnan, Akshaya Balaji. (2025-11-19). http://arxiv.org/abs/2511.15759v1

- [S13] ProPILE: Probing Privacy Leakage in Large Language Models. Siwon Kim, Sangdoo Yun, Hwaran Lee, Martin Gubri, Sungroh Yoon, Seong Joon Oh. (2023-07-04). http://arxiv.org/abs/2307.01881v1

- [S14] Understanding and Mitigating Cross-lingual Privacy Leakage via Language-specific and Universal Privacy Neurons. Wenshuo Dong, Qingsong Yang, Shu Yang, Lijie Hu, Meng Ding, Wanyu Lin, Tianhang Zheng, Di Wang. (2025-06-01). http://arxiv.org/abs/2506.00759v2

- [S15] Beyond Data Privacy: New Privacy Risks for Large Language Models. Yuntao Du, Zitao Li, Ninghui Li, Bolin Ding. (2025-09-16). http://arxiv.org/abs/2509.14278v2