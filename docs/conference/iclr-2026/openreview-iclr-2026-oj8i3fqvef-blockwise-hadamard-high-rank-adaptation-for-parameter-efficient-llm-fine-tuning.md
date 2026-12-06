---
title: Blockwise Hadamard high-Rank Adaptation for Parameter-Efficient LLM Fine-Tuning
title_zh: 面向参数高效大语言模型微调的分块Hadamard高秩适配
authors: "Feng Yu, Jia Hu, Geyong Min"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=oJ8i3FQVEf"
tags: ["query:zeroth-order"]
score: 4.0
evidence: 分块Hadamard调制的参数高效低秩式微调，未涉及零阶扰动
tldr: 针对LoRA受名义秩限制、HiRA类方法又将更新耦合到冻结权重全局能量模式的问题，论文提出分块Hadamard高秩适配BHRA，将每个权重矩阵分块并在块内独立施加HiRA式乘性调制，在保持参数高效微调参数量的同时获得局部化的秩放大能力。该设计缓解了全局调制带来的归纳偏置限制，为低秩与参数高效微调提供了新的结构选择，可作为与零阶扰动结合的记忆高效微调候选骨架。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: LoRA受名义秩约束，HiRA类扩展又把更新耦合到全局能量模式，限制表达能力。
method: 提出BHRA，将权重矩阵分块并在每块内独立应用HiRA式乘性调制，实现局部秩放大。
result: 在保持参数高效微调参数量的前提下获得更高的局部秩与更好的异构推理适配能力。
conclusion: 分块调制为参数高效微调提供新结构，可作为与零阶扰动结合的低秩微调基础。
---

## Abstract
Parameter-efficient fine-tuning (PEFT) methods must be resource-efficient yet handle heterogeneous reasoning transformations, and classical low-rank adaptation (LoRA) is constrained by the nominal rank $r$. Hadamard-style extensions like HiRA raise the nominal rank but couple every update to the global energy pattern of the frozen weight matrix, while ABBA trades this inductive bias for fully learned dense intermediates. In this paper, to address the limitation of global modulation, we propose Block Hadamard high-Rank Adaptation (BHRA), which partitions each weight matrix and applies HiRA-style multiplicative modulation independently within every block, preserving the PEFT parameter footprint while unlocking localized rank amplification. Our empirical analyses reveal that this blockwise design maintains rich spectra across rank budgets, mitigating the collapse induced by global modulation. Across eight commonsense reasoning tasks and two arithmetic benchmarks with Llama-3.2 1B/3B, Mistral-7B, and Gemma-2 9B, BHRA consistently surpasses strong PEFT baselines under matched parameter budgets.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
分块Hadamard调制的参数高效低秩式微调，未涉及零阶扰动。

### 2. 核心内容
针对LoRA受名义秩限制、HiRA类方法又将更新耦合到冻结权重全局能量模式的问题，论文提出分块Hadamard高秩适配BHRA，将每个权重矩阵分块并在块内独立施加HiRA式乘性调制，在保持参数高效微调参数量的同时获得局部化的秩放大能力。该设计缓解了全局调制带来的归纳偏置限制，为低秩与参数高效微调提供了新的结构选择，可作为与零阶扰动结合的记忆高效微调候选骨架。

### 3. 对应检索需求
Memory efficient fine tuning approaches combining zeroth order perturbations with low rank adaptation or parameter efficient tuning。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=oJ8i3FQVEf](https://openreview.net/forum?id=oJ8i3FQVEf)
