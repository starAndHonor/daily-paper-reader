---
title: "AdaMeZO: Adam-Styled Zeroth-Order Optimizer for LLM Fine-tuning Without Memorizing the Moments"
title_zh: AdaMeZO：无需记忆矩的Adam风格大语言模型零阶优化器
authors: "Zhijie Cai, Haolong Chen, Guangxu Zhu"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=wTO2ZYl9gQ"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 扩展MeZO的Adam风格零阶优化器实现内存高效大模型微调
tldr: 该文针对MeZO仅靠前向传播微调大语言模型时收敛较慢、且直接引入Adam会大幅增加显存的问题，提出AdaMeZO零阶优化器。方法以Adam风格利用损失曲率信息引导更新，同时避免完整存储一阶和二阶矩。该设计在保持MeZO内存优势的同时加速收敛，为无需反向传播的大模型微调提供了更高效的优化器。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: MeZO虽降低显存但收敛慢，直接使用Adam又会抵消其内存优势。
method: 提出AdaMeZO，以Adam风格引入曲率引导而不完整记忆矩。
result: 在保持低显存的同时改善零阶微调的收敛速度。
conclusion: 该优化器扩展了MeZO类前向微调方法的效率与实用性。
---

## Abstract
Fine-tuning LLMs is necessary for dedicated downstream uses, but classic backpropagation approaches necessitate a large amount of GPU memory. To this end, a recent work, MeZO, which relies solely on forward passes to fine-tune LLMs, significantly reduces GPU requirements at the cost of slower convergence due to its indifference to loss landscapes. Standard solutions like Adam explore loss landscapes by estimating the first and second-order moments and keeping them in memory to guide the models in moving faster through dimensions with smaller curvature and vice versa. However, directly applying Adam negates MeZO's advantage as it will triple the memory requirement. In light of this, we propose AdaMeZO, a zeroth-order optimizer enhanced by Adam-styled first and second moments estimates, but without keeping them in memory. We present a theoretical analysis of AdaMeZO, corroborated by extensive experiments demonstrating AdaMeZO's performance, showing that AdaMeZO can outperform MeZO while taking up to $70\%$ fewer forward passes. Visualizations of trajectories on toy functions to affirm AdaMeZO's ability to adapt to different loss landscapes.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
扩展MeZO的Adam风格零阶优化器实现内存高效大模型微调。

### 2. 核心内容
该文针对MeZO仅靠前向传播微调大语言模型时收敛较慢、且直接引入Adam会大幅增加显存的问题，提出AdaMeZO零阶优化器。方法以Adam风格利用损失曲率信息引导更新，同时避免完整存储一阶和二阶矩。该设计在保持MeZO内存优势的同时加速收敛，为无需反向传播的大模型微调提供了更高效的优化器。

### 3. 对应检索需求
MeZO memory-efficient zeroth-order optimizer for large language model fine-tuning。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=wTO2ZYl9gQ](https://openreview.net/forum?id=wTO2ZYl9gQ)
