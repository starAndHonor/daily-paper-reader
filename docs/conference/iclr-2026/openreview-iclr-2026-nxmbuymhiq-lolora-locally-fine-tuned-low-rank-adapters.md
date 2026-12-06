---
title: "LoLoRA: Locally Fine-Tuned Low Rank Adapters"
title_zh: LoLoRA：局部微调的低秩适配器
authors: "Dmitry Metelev, Evgenii Aleksandrovich Dzhivelikian, Petr Kuderov, Aleksander Karpov, Nikita Iltiakov, Daniil Drozdov, Aleksandr Panov, Igor Salnikov, Alexander Vladimirovich Demidovskij"
date: 2025-09-20
pdf: "https://openreview.net/pdf?id=nxmBUymHIQ"
tags: ["query:zeroth-order"]
score: 8.0
evidence: LoRA矩阵A的前向无梯度更新
tldr: 针对LoRA中冻结矩阵A可省显存但损害性能的权衡，本文提出LoLoRA。该方法在前向传播中依据层的即时输入对矩阵A进行无梯度更新，使其能适应输入分布变化而无需为反向传播存储激活。实验显示其在进一步降低微调显存的同时，性能与标准LoRA相当，实现了内存高效且免反向的适配器微调。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 冻结LoRA的矩阵A虽省显存却导致性能下降。
method: 在前向传播中利用层输入对矩阵A做无梯度更新，避免存储反向激活。
result: 在进一步降低显存的同时取得与标准LoRA相当的性能。
conclusion: 该方法兼顾内存效率与适配性能，为免反向的PEFT提供思路。
---

## Abstract
Low-Rank Adaptation (LoRA) is a memory-efficient fine-tuning method for large language models (LLMs) that approximates weight updates as $\Delta W = BA$, where $B \in \mathbb{R}^{n \times r}$, $A \in \mathbb{R}^{r \times m}$ and $r \ll \min(m, n)$. To maximize memory savings, one can freeze matrix A, avoiding the storage of its input activations, but this often degrades performance. In this work, we mitigate this trade-off by introducing gradient-free updates to matrix A during the forward pass. Our method computes these updates based on the layer's immediate input, allowing it to adapt to input distribution shifts without storing activations for the backward pass. This approach maintains performance comparable to standard LoRA while further reducing the memory required for fine-tuning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
LoRA矩阵A的前向无梯度更新。

### 2. 核心内容
针对LoRA中冻结矩阵A可省显存但损害性能的权衡，本文提出LoLoRA。该方法在前向传播中依据层的即时输入对矩阵A进行无梯度更新，使其能适应输入分布变化而无需为反向传播存储激活。实验显示其在进一步降低微调显存的同时，性能与标准LoRA相当，实现了内存高效且免反向的适配器微调。

### 3. 对应检索需求
Memory efficient fine tuning approaches combining zeroth order perturbations with low rank adaptation or parameter efficient tuning。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=nxmBUymHIQ](https://openreview.net/forum?id=nxmBUymHIQ)
