---
title: Zeroth-Order Sharpness-Aware Learning with Exponential Tilting
title_zh: 基于指数倾斜的零阶锐度感知学习
authors: "Xuchen Gong, Tian Li"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=ooyex91L7X"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 基于随机扰动的零阶目标与锐度感知最小化相结合
tldr: 经典零阶优化等价于最小化随机扰动邻域内的平均损失，而锐度感知最小化关注邻域内最大损失以寻找平坦极小值。本文通过指数倾斜目标显式连接二者，在平均与最大之间提供连续过渡，并据此设计新的零阶算法求解软锐度感知目标。分析表明新算法在保持仅需前向评估优势的同时获得更好的平坦性与泛化表现。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零阶优化只优化扰动邻域的平均损失，难以像锐度感知最小化那样寻找平坦极小值。
method: 提出指数倾斜目标，将平均与最大损失统一，并设计相应的零阶锐度感知算法。
result: 新算法在仅用前向扰动估计的前提下获得更平坦的解与更好的泛化性能。
conclusion: 为连接零阶优化与锐度感知最小化提供了统一的理论与算法框架。
---

## Abstract
Classic zeroth-order optimization approaches typically optimize for a smoothed version of the original function, i.e., the expected objective under randomly perturbed model parameters. This can be interpreted as encouraging the loss values in the perturbation set to be small on average. Popular sharpness-aware minimization (SAM) objectives, however, focus on the largest loss within the neighborhood to arrive at flat minima more effectively. In this work, we connect zeroth-order optimization (and its corresponding objectives) with SAM approaches explicitly, grounded in an exponential tilting objective that provides a natural transition between the $\texttt{average}$ and the $\texttt{max}$. We explore new zeroth-order algorithms to solve a $\textit{soft}$ SAM objective parameterized by a tilting parameter $t$ that covers the average and min-max formulation as special cases, as well as precise characterizations of the sharpness notions of the tilted SAM framework. Practically, our approach can be used as a gradient-free and memory-efficient alternative to SAM variants, and it achieves better generalization compared to vanilla zeroth-order baselines on wide downstream tasks, including classification, multiple choice, and language generation.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于随机扰动的零阶目标与锐度感知最小化相结合。

### 2. 核心内容
经典零阶优化等价于最小化随机扰动邻域内的平均损失，而锐度感知最小化关注邻域内最大损失以寻找平坦极小值。本文通过指数倾斜目标显式连接二者，在平均与最大之间提供连续过渡，并据此设计新的零阶算法求解软锐度感知目标。分析表明新算法在保持仅需前向评估优势的同时获得更好的平坦性与泛化表现。

### 3. 对应检索需求
Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=ooyex91L7X](https://openreview.net/forum?id=ooyex91L7X)
