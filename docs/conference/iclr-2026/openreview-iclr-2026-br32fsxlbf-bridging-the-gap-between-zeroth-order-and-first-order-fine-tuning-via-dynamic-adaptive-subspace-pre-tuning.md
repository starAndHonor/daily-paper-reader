---
title: Bridging the Gap Between Zeroth-Order and First-Order Fine-Tuning via Dynamic Adaptive Subspace Pre-tuning
title_zh: 通过动态自适应子空间预调优弥合零阶与一阶微调之间的差距
authors: "Junjie Wang, Fangxin Liu, Zongwu Wang, Li Jiang, Haibing Guan"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=bR32fsXLbf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 通过低秩子空间预调优结合零阶效率与一阶精度进行大模型微调
tldr: 针对大语言模型微调中一阶方法精度高但显存开销大、零阶方法省显存却收敛慢且性能落后的矛盾，作者提出动态自适应子空间预调优（DASP）框架。该方法先用轻量预计算构建与损失地形对齐的逐层低秩子空间，再把微调限制在这些固定子空间内的小变换矩阵上。实验表明该框架能结合零阶的效率与一阶的精度，显著缩小两者差距。这一工作为零阶与一阶微调的融合提供了可复用的子空间思路。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零阶微调虽省激活显存，但收敛慢且精度明显落后于一阶方法，需要兼顾效率与精度。
method: 提出DASP框架，先预计算与损失地形对齐的逐层低秩子空间，再仅在这些子空间内微调小变换矩阵。
result: 实验显示该框架能结合零阶的显存效率与一阶的精度，缩小二者性能差距。
conclusion: 为零阶与一阶微调的融合提供了基于子空间的实用方案。
---

## Abstract
Fine-tuning large language models (LLMs) faces a trade-off between the accuracy of first-order (FO) methods and the memory efficiency of zeroth-order (ZO) optimizers. While ZO methods avoid the activation memory bottleneck of backpropagation, they typically converge slowly and show a noticeable performance gap compared to FO approaches. To address this, we propose \textbf{Dynamic Adaptive Subspace Pre-tuning (DASP)}, a framework that combines the efficiency of ZO methods with the accuracy of FO methods. DASP introduces a lightweight pre-computation stage that constructs low-rank, layer-wise subspaces aligned with the loss landscape. Fine-tuning is then restricted to small transformation matrices within these fixed subspaces, greatly reducing optimizer state memory. To further eliminate activation memory overhead, DASP employs a streaming backpropagation algorithm that decouples peak memory from sequence length. Experiments on LLaMA3 and OPT-13B show that DASP consistently outperforms ZO baselines by large margins (e.g., +6.5\% on RTE with LLaMA3), while matching the accuracy of FO methods at even lower memory cost. These results highlight DASP as a practical and scalable solution for memory-efficient LLM adaptation.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过低秩子空间预调优结合零阶效率与一阶精度进行大模型微调。

### 2. 核心内容
针对大语言模型微调中一阶方法精度高但显存开销大、零阶方法省显存却收敛慢且性能落后的矛盾，作者提出动态自适应子空间预调优（DASP）框架。该方法先用轻量预计算构建与损失地形对齐的逐层低秩子空间，再把微调限制在这些固定子空间内的小变换矩阵上。实验表明该框架能结合零阶的效率与一阶的精度，显著缩小两者差距。这一工作为零阶与一阶微调的融合提供了可复用的子空间思路。

### 3. 对应检索需求
Comparisons of zeroth order and first order fine tuning under matched memory, computation, or wall clock training budgets。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=bR32fsXLbf](https://openreview.net/forum?id=bR32fsXLbf)
