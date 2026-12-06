---
title: Enhancing Zeroth-Order Fine-Tuning for LLMs via Gradient-Guided Subspace Selection
title_zh: 通过梯度引导子空间选择增强大语言模型零阶微调
authors: "Tongyifan Lin, Pengyu Zhang, Ming Hu, Xian Wei, Mingsong Chen"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=nlgQsugmGw"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 梯度引导子空间选择改善大语言模型零阶梯度估计
tldr: 该文针对大语言模型零阶微调中随机子空间导致梯度估计不准确、下游性能下降的问题，提出梯度引导的子空间选择方法。该方法利用梯度信息寻找更优子空间，以降低高维参数空间中的估计方差并提升微调效果。实验表明更准确的子空间能改善零阶微调性能，为内存高效的大模型训练提供了更可靠的梯度估计途径。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 现有零阶微调依赖随机子空间，梯度估计不准且损害下游任务性能。
method: 提出梯度引导的子空间选择，用梯度信息替代随机子空间来估计零阶梯度。
result: 实验显示更准确的子空间降低了估计方差并提升零阶微调表现。
conclusion: 该工作说明子空间质量是提升大语言模型零阶微调的关键。
---

## Abstract
As a promising memory-efficient technique, zeroth-order (ZO) optimization enables large language models (LLMs) to bypass costly backpropagation during fine-tuning by estimating gradients through function evaluations. However, to minimize approximate variance in high-dimensional parameter spaces, existing ZO methods focus on exploring the estimate of gradients within random subspaces, neglecting the benefits of searching for more accurate subspaces of LLMs on gradient estimates. Due to inaccurate gradient estimates obtained from random spaces, fine-tuning performance is inevitably degraded, thus compromising the performance of downstream tasks. To address the limitation of existing ZO methods, this paper proposes a novel ZO subspace fine-tuning method named *SVD-0*. Based on singular value decomposition (SVD), SVD-0 can effectively obtain more accurate subspace projection matrices, which can be used to improve the accuracy of gradient estimates. Experimental results on various complex language modeling tasks show that SVD-0 achieves better fine-tuning performance and faster convergence than state-of-the-art ZO methods.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
梯度引导子空间选择改善大语言模型零阶梯度估计。

### 2. 核心内容
该文针对大语言模型零阶微调中随机子空间导致梯度估计不准确、下游性能下降的问题，提出梯度引导的子空间选择方法。该方法利用梯度信息寻找更优子空间，以降低高维参数空间中的估计方差并提升微调效果。实验表明更准确的子空间能改善零阶微调性能，为内存高效的大模型训练提供了更可靠的梯度估计途径。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=nlgQsugmGw](https://openreview.net/forum?id=nlgQsugmGw)
