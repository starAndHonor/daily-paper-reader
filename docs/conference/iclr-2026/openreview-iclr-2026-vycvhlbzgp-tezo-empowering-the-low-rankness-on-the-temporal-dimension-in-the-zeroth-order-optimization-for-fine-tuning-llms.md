---
title: "TeZO: Empowering the Low-Rankness on the Temporal Dimension in the Zeroth-Order Optimization for Fine-tuning LLMs"
title_zh: TeZO：在大语言模型零阶微调中赋能时间维度的低秩性
authors: "Yan Sun, Qixin Zhang, Tiansheng Huang, Liang Ding, Li Shen, Dacheng Tao"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=vycvHlBzGP"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 利用时间维度梯度子空间的低秩零阶估计器用于大模型微调
tldr: 该文指出已有低秩零阶方法只关注单个梯度的低秩性，忽略训练过程中梯度共享相似子空间的时间维度性质。为此提出TeZO低秩零阶估计器，同时刻画模型维度和时间维度的低秩结构。方法在降低显存消耗的同时提升零阶微调效率，为内存受限的大语言模型训练提供了新的低秩估计思路。该工作将时间维度低秩性引入零阶估计，拓展了低秩零阶微调的设计空间。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 现有低秩零阶方法只利用单个梯度低秩性，忽略训练中梯度共享子空间的性质。
method: 提出TeZO低秩零阶估计器，同时建模模型维度和时间维度的低秩性。
result: 该方法进一步降低零阶微调的显存开销并提升训练效率。
conclusion: 时间维度低秩性为零阶大模型微调提供了新的内存高效估计思路。
---

## Abstract
Zeroth-order optimization (ZO) has demonstrated remarkable promise in efficient fine-tuning tasks for Large Language Models (LLMs). In particular, recent advances incorporate the low-rankness of gradients, introducing low-rank ZO estimators to further reduce GPU memory consumption. However, most existing works focus solely on the low-rankness of each individual gradient, overlooking a broader property shared by all gradients throughout the training, i.e., all gradients approximately reside within a similar subspace. In this paper, we consider two factors together and propose a novel low-rank ZO estimator, TeZO, which captures the low-rankness across both the model and temporal dimension. Specifically, we represent ZO perturbations along the temporal dimension as a 3D tensor and employ Canonical Polyadic Decomposition (CPD) to extract each low-rank 2D matrix, significantly reducing the training cost. TeZO can also be easily extended to the Adam variant while consuming less memory than MeZO-SGD, and requiring about only 35% memory of MeZO-Adam. Both comprehensive theoretical analysis and extensive experimental research have validated its efficiency, achieving SOTA-comparable results with lower overhead of time and memory.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用时间维度梯度子空间的低秩零阶估计器用于大模型微调。

### 2. 核心内容
该文指出已有低秩零阶方法只关注单个梯度的低秩性，忽略训练过程中梯度共享相似子空间的时间维度性质。为此提出TeZO低秩零阶估计器，同时刻画模型维度和时间维度的低秩结构。方法在降低显存消耗的同时提升零阶微调效率，为内存受限的大语言模型训练提供了新的低秩估计思路。该工作将时间维度低秩性引入零阶估计，拓展了低秩零阶微调的设计空间。

### 3. 对应检索需求
Memory efficient fine tuning approaches combining zeroth order perturbations with low rank adaptation or parameter efficient tuning。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=vycvHlBzGP](https://openreview.net/forum?id=vycvHlBzGP)
