---
title: Query-Efficient Zeroth-Order Algorithms for Nonconvex Optimization
title_zh: 面向非凸优化的查询高效零阶算法
authors: "Ruiyang Jin, Yuke Zhou, Yujie Tang, Jie Song, Siyang Gao"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=IW8D0Ouv0Q"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 查询高效的零阶算法，改进梯度估计与查询复杂度
tldr: 针对零阶优化实际应用依赖单步梯度估计效率与整体查询复杂度、而现有算法难以兼顾二者的问题，作者研究带黑盒目标与约束函数的通用约束优化模型。为此提出新的零阶算法，在找到epsilon-平稳解的同时达到O(d/epsilon^4)的当前最优总体查询复杂度，并降低单步查询开销。理论分析给出查询复杂度保证，说明算法在高维黑盒问题上的效率优势。该工作为零阶微调中的查询高效梯度估计提供了理论基础。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶优化的实用性取决于梯度估计与查询复杂度，但现有算法难以同时兼顾。
method: 针对带黑盒目标与约束的优化模型，提出达到O(d/epsilon^4)查询复杂度的零阶算法。
result: 理论分析给出当前最优的总体查询复杂度并降低单步查询开销。
conclusion: 为高维黑盒问题提供查询高效的零阶优化算法与理论保证。
---

## Abstract
Zeroth-order optimization (ZO) has been a powerful framework for solving black-box problems, which estimates gradients using zeroth-order data to update variables iteratively. The practical applicability of ZO critically depends on the efficiency of single-step gradient estimation and the overall query complexity. However, existing ZO algorithms cannot achieve efficiency on both simultaneously. In this work, we consider a general constrained optimization model with black-box objective and constraint functions. To solve it, we propose novel algorithms that can achieve the state-of-the-art overall query complexity bound of $\mathcal{O}(d/\epsilon^4)$ to find an $\epsilon$-stationary solution ($d$ is the dimension of variable space), while reducing the queries for estimating a single-step gradient from $\mathcal{O}(d)$ to $\mathcal{O}(1)$. Specifically, we integrate block updates with gradient descent ascent and a block gradient estimator, which leads to two algorithms, ZOB-GDA and ZOB-SGDA, respectively. Instead of constructing full gradients, they estimate only partial gradients along random blocks of dimensions, where the adjustable block sizes enable high single-step efficiency without sacrificing convergence guarantees. Our theoretical results establish the finite-sample convergence of the proposed algorithms for nonconvex optimization. Finally, numerical experiments on a practical problem demonstrate that our algorithms require over ten times fewer queries than existing methods.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
查询高效的零阶算法，改进梯度估计与查询复杂度。

### 2. 核心内容
针对零阶优化实际应用依赖单步梯度估计效率与整体查询复杂度、而现有算法难以兼顾二者的问题，作者研究带黑盒目标与约束函数的通用约束优化模型。为此提出新的零阶算法，在找到epsilon-平稳解的同时达到O(d/epsilon^4)的当前最优总体查询复杂度，并降低单步查询开销。理论分析给出查询复杂度保证，说明算法在高维黑盒问题上的效率优势。该工作为零阶微调中的查询高效梯度估计提供了理论基础。

### 3. 对应检索需求
Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=IW8D0Ouv0Q](https://openreview.net/forum?id=IW8D0Ouv0Q)
