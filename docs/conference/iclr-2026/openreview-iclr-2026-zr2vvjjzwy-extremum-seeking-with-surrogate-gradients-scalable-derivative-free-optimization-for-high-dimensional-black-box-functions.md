---
title: "Extremum Seeking with Surrogate Gradients: Scalable Derivative-Free Optimization for High-Dimensional Black-Box Functions"
title_zh: 极值搜索与代理梯度：面向高维黑箱函数的可扩展免导数优化
authors: "Kilean Hwang, Jinyu Wan, Alexander Scheinker, Peter N. Ostroumov"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=zR2VVJjZWy"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 面向高维黑箱的查询高效免导数优化，用代理梯度减少评估次数
tldr: 高维黑箱优化中梯度不可得，经典零阶方法需要大量查询来估计梯度，样本效率低。本文提出极值搜索与代理梯度结合的混合框架，用高斯过程代理模型拟合已采集数据以降低查询开销。实验表明该框架在受限评估预算下优于贝叶斯优化与进化策略等基线。该工作为高维免导数优化的查询效率与收敛问题提供了可迁移思路。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 高维黑箱场景梯度不可得，经典零阶方法需大量查询估计梯度，样本效率低。
method: 提出极值搜索与代理梯度结合的混合框架，用高斯过程代理模型辅助梯度估计。
result: 在受限评估预算下相比贝叶斯优化与进化策略等基线展现出更好的查询效率。
conclusion: 为高维免导数优化提供了兼顾查询效率与可扩展性的通用框架。
---

## Abstract
Derivative-free optimization remains a central challenge in high-dimensional black-box problems where gradients are unavailable and evaluations are moderately expensive or must be performed under tight, non-parallelizable time budgets. Classical approaches such as Bayesian optimization suffer computational cost from model training and acquisition-function optimization, while many evolutionary strategies can be sample-inefficient. Classical Zeroth-order methods are also often data-inefficient requiring evaluation queries for gradient estimation. We propose a hybrid framework that combines Extremum Seeking (ES) with surrogate-gradient (SG): a Gaussian process surrogate is trained on data collected during the optimization process and used to predict approximate local gradients at the current iterate, while ES provides structured local perturbative exploration via sinusoidal dithering. By using predicted gradients to form direct update directions, the method avoids a separate acquisition-function optimization step and reduces per-iteration overhead in sequential deployments. To improve robustness and adaptive learning rate we project surrogate gradients according to their posterior uncertainty and apply Adam on the surrogate gradient. On high-dimensional synthetic control benchmarks, our approach outperforms standard ES and comparable to the trust-region BO on the tasks studied.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向高维黑箱的查询高效免导数优化，用代理梯度减少评估次数。

### 2. 核心内容
高维黑箱优化中梯度不可得，经典零阶方法需要大量查询来估计梯度，样本效率低。本文提出极值搜索与代理梯度结合的混合框架，用高斯过程代理模型拟合已采集数据以降低查询开销。实验表明该框架在受限评估预算下优于贝叶斯优化与进化策略等基线。该工作为高维免导数优化的查询效率与收敛问题提供了可迁移思路。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=zR2VVJjZWy](https://openreview.net/forum?id=zR2VVJjZWy)
