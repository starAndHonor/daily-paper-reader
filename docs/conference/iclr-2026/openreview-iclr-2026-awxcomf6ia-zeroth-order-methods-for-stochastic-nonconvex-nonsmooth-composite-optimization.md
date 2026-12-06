---
title: Zeroth-Order Methods for Stochastic Nonconvex Nonsmooth Composite Optimization
title_zh: 随机非凸非光滑复合优化的零阶方法
authors: "Ziyi Chen, Peiran Yu, Heng Huang"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=awXCOmF6ia"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 面向非光滑复合优化的零阶算法与有限时间收敛
tldr: 该文针对随机非凸非光滑复合优化中现有方法依赖Lipschitz光滑或松弛光滑假设的问题，提出两种零阶算法并定义两类近似稳定点。理论分析给出算法到达相应稳定点的有限时间收敛保证，覆盖正则化ReLU网络等非光滑机器学习场景。结果表明无需光滑假设也能实现可证明的零阶优化收敛，为高维非光滑问题提供了方法基础。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 现有复合优化理论依赖光滑性假设，难以覆盖非光滑机器学习问题。
method: 提出两种零阶算法，并定义强弱不同的近似稳定点以分析非光滑复合优化。
result: 获得两种算法到对应近似稳定点的有限时间收敛结果。
conclusion: 无需光滑假设的零阶收敛分析拓展了非光滑复合优化的理论适用范围。
---

## Abstract
This work aims to solve a stochastic nonconvex nonsmooth composite optimization problem. Previous works on composite optimization problem requires the differentiable part to satisfy Lipschitz smoothness or some relaxed smoothness conditions, which excludes some machine learning examples such as regularized ReLU network and sparse support matrix machine. In this work, we focus on stochastic nonconvex composite optimization problem without any smoothness assumptions. In particular, we propose two new notions of approximate stationary points for such optimization problem (one stronger than the other) and obtain finite-time convergence results of two zeroth-order algorithms to these two approximate stationary points respectively. Finally, we demonstrate that these algorithms are effective using numerical experiments.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向非光滑复合优化的零阶算法与有限时间收敛。

### 2. 核心内容
该文针对随机非凸非光滑复合优化中现有方法依赖Lipschitz光滑或松弛光滑假设的问题，提出两种零阶算法并定义两类近似稳定点。理论分析给出算法到达相应稳定点的有限时间收敛保证，覆盖正则化ReLU网络等非光滑机器学习场景。结果表明无需光滑假设也能实现可证明的零阶优化收敛，为高维非光滑问题提供了方法基础。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=awXCOmF6ia](https://openreview.net/forum?id=awXCOmF6ia)
