---
title: Towards Fast LLM Fine-tuning through Zeroth-Order Optimization with Projected Gradient-Aligned Perturbations
title_zh: 通过投影梯度对齐扰动的零阶优化实现快速大语言模型微调
authors: "Zhendong Mi, Qitao Tan, Grace Li Zhang, Zhaozhuo Xu, Geng Yuan, Shaoyi Huang"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=tmTpi5swZ7"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 投影梯度对齐扰动降低零阶梯度估计方差，实现快速大模型微调
tldr: 针对大语言模型零阶微调虽显存友好却因梯度估计方差高而收敛慢、性能次优的问题，论文提出 P-GAP 方法，先估计低维梯度空间，再在投影梯度方向对齐扰动以减少需要扰动的参数数量。摘要表明该扰动设计可降低梯度估计方差并加快收敛。该工作把方差缩减与投影扰动策略结合，为高维大模型零阶微调提供了更高效的更新方向估计方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶微调显存友好，但现有方法梯度估计方差高，导致大模型微调收敛慢且性能次优。
method: 提出 P-GAP，先估计低维梯度空间，再在投影梯度方向对齐扰动以减少扰动参数并降低方差。
result: 摘要称该扰动策略可降低梯度估计方差并提升大模型微调的收敛速度。
conclusion: 为高维零阶微调提供方差缩减与扰动设计结合的高效更新方向估计方案。
---

## Abstract
Fine-tuning large language models (LLMs) using zeroth-order (ZO) optimization has emerged as a promising alternative to traditional gradient-based methods due to its reduced memory footprint requirement. However, existing ZO methods suffer from high variance in gradient estimation, leading to slow convergence and suboptimal performance on large-scale models. In this work, we propose P-GAP,
a fast LLM fine-tuning approach through zeroth-order optimization with Projected Gradient-Aligned Perturbations. Specifically,  we first estimate a low-dimensional gradient space and then align perturbations in projected gradients' direction within the space. This approach enables reduced the number of perturbed parameters and decreased variance, therefore accelerated convergence for LLM finetuning. Experiments on LLMs show that P-GAP consistently surpasses the baselines, achieving up to 6% increase in accuracy on classification tasks and up to 12% higher accuracy on generation tasks, with up to about 81% less training iterations and 70% less GPU hours. These results demonstrate that P-GAP enables fast, scalable, and resource-efficient ZO LLM fine-tuning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
投影梯度对齐扰动降低零阶梯度估计方差，实现快速大模型微调。

### 2. 核心内容
针对大语言模型零阶微调虽显存友好却因梯度估计方差高而收敛慢、性能次优的问题，论文提出 P-GAP 方法，先估计低维梯度空间，再在投影梯度方向对齐扰动以减少需要扰动的参数数量。摘要表明该扰动设计可降低梯度估计方差并加快收敛。该工作把方差缩减与投影扰动策略结合，为高维大模型零阶微调提供了更高效的更新方向估计方案。

### 3. 对应检索需求
variance-reduced zeroth-order optimization。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=tmTpi5swZ7](https://openreview.net/forum?id=tmTpi5swZ7)
