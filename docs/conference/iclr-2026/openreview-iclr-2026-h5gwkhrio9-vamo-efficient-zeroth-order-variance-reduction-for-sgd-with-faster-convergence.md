---
title: "VAMO: Efficient Zeroth-Order Variance Reduction for SGD with Faster Convergence"
title_zh: VAMO：面向SGD的快速收敛高效零阶方差缩减
authors: "Jiahe Chen, Ziye Ma"
date: 2025-09-05
pdf: "https://openreview.net/pdf?id=h5gwkhrIO9"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 高维下改善收敛的零阶方差缩减
tldr: 针对零阶算法在高维深度学习中收敛缓慢、实用性受限的问题，本文提出VAMO优化器。该方法采用SVRG式框架，将全批量的两点零阶梯度与迷你批SGD混合，以方差缩减提升收敛速度。分析表明其在大型非凸问题上兼顾计算效率与快速收敛，为零阶优化在高维参数空间中的实用化提供了方差缩减方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶方法在高维问题中收敛缓慢，限制其实用性。
method: 提出SVRG式VAMO，混合全批量两点零阶梯度与迷你批SGD。
result: 在大型非凸问题上实现方差缩减与更快收敛。
conclusion: 该方法提升了零阶优化在高维场景的收敛效率。
---

## Abstract
Optimizing large-scale nonconvex problems, common in deep learning, demands balancing rapid convergence with computational efficiency. First-order (FO) optimizers, which serve as today’s baselines, provide fast convergence and good generalization but often incur high computation and memory costs due to the large size of modern models. Conversely, zeroth-order (ZO) algorithms reduce this burden using estimated gradients, yet their slow convergence in high-dimensional settings limits practicality. We introduce VAMO (VAriance-reduced Mixed-gradient Optimizer), a stochastic variance-reduced method that extends mini-batch SGD with full-batch ZO gradients under an SVRG-style framework. VAMO's hybrid design utilizes a two-point ZO estimator to achieve a dimension-agnostic convergence rate of $\mathcal{O}(1/T + 1/b)$, where $T$ is the number of iterations and $b$ is the batch-size, surpassing the dimension-dependent slowdown of purely ZO methods and significantly improving over SGD's $\mathcal{O}(1/\sqrt{T})$ rate. Additionally, we propose a multi-point variant that mitigates the $O(1/b)$ error by adjusting the number of estimation points to balance convergence and cost. Importantly, VAMO achieves these gains with smaller dynamic memory requirements than many FO baselines, making it particularly attractive for edge deployment. Experiments including traditional neural network training and LLM finetuning confirm that VAMO not only outperforms established FO and ZO methods, but also does so with a light memory footprint.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
高维下改善收敛的零阶方差缩减。

### 2. 核心内容
针对零阶算法在高维深度学习中收敛缓慢、实用性受限的问题，本文提出VAMO优化器。该方法采用SVRG式框架，将全批量的两点零阶梯度与迷你批SGD混合，以方差缩减提升收敛速度。分析表明其在大型非凸问题上兼顾计算效率与快速收敛，为零阶优化在高维参数空间中的实用化提供了方差缩减方案。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=h5gwkhrIO9](https://openreview.net/forum?id=h5gwkhrIO9)
