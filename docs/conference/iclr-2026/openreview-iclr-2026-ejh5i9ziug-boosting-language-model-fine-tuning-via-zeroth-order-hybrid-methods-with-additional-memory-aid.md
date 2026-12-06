---
title: Boosting Language Model Fine-Tuning via Zeroth-Order Hybrid Methods with Additional  Memory Aid
title_zh: 通过带额外内存辅助的零阶混合方法提升语言模型微调
authors: Dingkai Wang
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=EjH5I9ziug"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 带额外内存辅助的零阶混合大模型微调，用有限差分梯度降低激活显存
tldr: 针对大语言模型参数高效微调中一阶算法需保存反向传播激活、显存开销大，而现有零阶方法收敛慢且未充分利用双前向传播显存优势的问题，论文提出一种带额外内存辅助的零阶混合微调方法，用有限差分估计梯度并结合低秩或内存辅助策略。摘要表明该方法试图缓解零阶收敛慢的缺陷，为显存不足场景提供兼顾一阶与零阶优势的微调路径。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 传统一阶微调需存储反向传播激活，显存开销大；现有零阶方法收敛慢且未充分利用双前向传播的显存优势。
method: 提出带额外内存辅助的零阶混合微调方法，用有限差分估计梯度并结合低秩或内存辅助策略。
result: 摘要表明该方法旨在缓解零阶微调收敛慢的问题，并释放双前向传播的显存潜力。
conclusion: 为显存不足场景提供兼顾一阶与零阶优势的大模型微调路径，提升零阶方法的实用性。
---

## Abstract
When adjusting large language models (LLM) for downstream applications, parameter-efficient fine-tuning (PEFT) significantly reduces memory costs. However, due to the need to store the activation values of backpropagation during gradient computation, traditional First-order (FO) fine-tuning algorithms generate a large amount of memory overhead. Zeroth-order (ZO) algorithms eliminate the need for activation storage by approximating gradients using finite differences of function values, providing a feasible solution when GPU memory is insufficient. However, the existing ZO methods have the problem of slow convergence, and they have far from realized the potential memory advantage of dual forward propagation. In this paper, a low-rank ZO gradient estimation method is proposed, which uses low-rank fast calculation and stable sampling strategy to accelerate the convergence of the model. Simultaneously, we divide the model into different hierarchical blocks, optimize the shallow blocks using the low-rank ZO optimizer, and perform FO optimization on the deepest blocks (closest to the output) to accelerate convergence.  We further propose  memory offloading scheduling, offloading the hierarchical blocks that have already participated in computation into CPU memory, and only moving the blocks that need to be calculated into GPU memory. By using this method, we can fine-tune very large models, such as the OPT-175B with over 175 billion parameters, on a GPU with only 17GB memory, while maintaining a relatively fast convergence speed and fine-tuning performance close to the FO algorithm.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
带额外内存辅助的零阶混合大模型微调，用有限差分梯度降低激活显存。

### 2. 核心内容
针对大语言模型参数高效微调中一阶算法需保存反向传播激活、显存开销大，而现有零阶方法收敛慢且未充分利用双前向传播显存优势的问题，论文提出一种带额外内存辅助的零阶混合微调方法，用有限差分估计梯度并结合低秩或内存辅助策略。摘要表明该方法试图缓解零阶收敛慢的缺陷，为显存不足场景提供兼顾一阶与零阶优势的微调路径。

### 3. 对应检索需求
gradient-free fine-tuning。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=EjH5I9ziug](https://openreview.net/forum?id=EjH5I9ziug)
