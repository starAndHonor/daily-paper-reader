---
title: Breaking Memory and Communication Barriers in Model-Parallel Fine-Tuning of Large Language Models
title_zh: 打破大语言模型模型并行微调中的显存与通信壁垒
authors: "Zhe Li, Bicheng Ying, Zidong Liu, Haibo Yang"
date: 2025-09-01
pdf: "https://openreview.net/pdf?id=FF3o9flavI"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 无需梯度的零阶模型并行大模型微调
tldr: 针对大语言模型多节点模型并行微调中一阶方法通信与显存开销巨大的问题，本文提出SparQ框架，利用量化诱导的激活稀疏性指导分层划分，并采用零阶优化避免梯度计算与存储。实验表明该方法在显著降低显存与通信开销的同时保持微调性能，为零阶优化在分布式大模型训练中的可行性提供了新证据。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 模型并行微调大语言模型时，一阶方法需传输并缓存激活与梯度，通信和显存开销高。
method: 提出SparQ零阶模型并行框架，基于量化诱导的激活稀疏性进行分层划分，避免梯度计算与存储。
result: 在降低通信与显存开销的同时保持微调效果，验证了零阶方法在模型并行中的可行性。
conclusion: 表明零阶优化可有效突破大模型分布式微调的显存与通信瓶颈。
---

## Abstract
Model parallelism (MP) has emerged as a promising paradigm for distributed large language model (LLM) training across multiple computing nodes.  Yet, almost all existing works about MP focus on first-order methods, which faces two persistent challenges: high communication costs from transmitting activations and gradients, and substantial memory overhead from caching them. Zeroth-order (ZO) methods, by avoiding gradient computation and storage, can naturally alleviate both memory and communication bottlenecks, but they have been largely unexplored in MP for LLM fine-tuning. In this work, we propose ***SparQ***, a ZO MP framework with **Sp**lit layer **a**llocation info**r**med by **Q**uantization-induced activation sparsity, designed to reduce memory and communication costs. *SparQ* builds on three key components: (1) leveraging the gradient-free nature of ZO optimization to eliminate gradient storage and transmission, significantly reducing memory and communication demands incurred by gradients; (2) applying quantization to induce activation sparsity that can be encoded with sparse representations; (3) strategically placing split layers at activation-sparse regions and using sparse representation to lower communication cost from activations almost without compromising model quality. Theoretically, *SparQ* achieves a sublinear convergence rate in non-convex settings, matching that of centralized ZO methods. Empirically, *SparQ* reduces GPU memory usage by over 3× and communication cost by $50\%$+ compared to state-of-the-art baselines, while maintaining comparable model performance.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
无需梯度的零阶模型并行大模型微调。

### 2. 核心内容
针对大语言模型多节点模型并行微调中一阶方法通信与显存开销巨大的问题，本文提出SparQ框架，利用量化诱导的激活稀疏性指导分层划分，并采用零阶优化避免梯度计算与存储。实验表明该方法在显著降低显存与通信开销的同时保持微调性能，为零阶优化在分布式大模型训练中的可行性提供了新证据。

### 3. 对应检索需求
forward-only zeroth-order optimization for fine-tuning large language models without backpropagation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=FF3o9flavI](https://openreview.net/forum?id=FF3o9flavI)
