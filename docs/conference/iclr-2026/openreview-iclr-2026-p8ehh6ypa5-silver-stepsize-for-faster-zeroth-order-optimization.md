---
title: Silver Stepsize for Faster Zeroth-Order Optimization
title_zh: 用于更快零阶优化的Silver步长
authors: "Ahmed El Bajdali, Hualin Zhang, Peilin Zhao, Bin Gu, zhiqiang xu"
date: 2025-09-20
pdf: "https://openreview.net/pdf?id=P8EhH6ypA5"
tags: ["query:zeroth-order"]
score: 8.0
evidence: Silver步长结合两点零阶估计与方差控制加速优化
tldr: 该文研究在光滑凸目标上用Silver步长加速零阶优化，将非单调步长调度与两点零阶估计器结合。作者分析随机方差项，并提出在固定查询预算下按步长调整批大小的策略以控制方差。实验在数值二次问题和MeZO式仅前向RoBERTa-large微调上验证了加速效果，为查询高效的零阶微调提供了新步长方案。该工作将经典步长加速与零阶方差控制联系起来。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶优化需要减少梯度估计方差并在有限查询预算下加速收敛。
method: 将Silver非单调步长与两点零阶估计器结合，并设计预算最优批大小策略。
result: 在数值实验和MeZO式前向RoBERTa-large微调上验证了加速效果。
conclusion: Silver步长与方差控制可提升零阶优化的查询效率和收敛速度。
---

## Abstract
We study gradient-free minimization of smooth convex functions via Silver stepsizes, a non‑monotone 2‑adic schedule that accelerates gradient descent, composed with two-point zeroth-order (ZO) estimators on a smoothed objective. We show that the multi-step Lyapunov Silver analysis carries over when exact gradients are replaced by conditionally unbiased two‑point estimators, with a stochastic tax that reduces to a quadratic variance term. We control this term under a fixed query budget by an orthogonal-on-spikes batching policy $B_t\\propto\\alpha_t$, which is budget-optimal. Empirically, we validate our approach on numerical quadratics across different conditioning regimes and MeZO-style forward-only fine‑tuning of RoBERTa‑large on GLUE tasks (SST‑2, RTE), ZO-Silver reduces evaluation loss faster than tuned constant‑LR MeZO under the same query budget.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
Silver步长结合两点零阶估计与方差控制加速优化。

### 2. 核心内容
该文研究在光滑凸目标上用Silver步长加速零阶优化，将非单调步长调度与两点零阶估计器结合。作者分析随机方差项，并提出在固定查询预算下按步长调整批大小的策略以控制方差。实验在数值二次问题和MeZO式仅前向RoBERTa-large微调上验证了加速效果，为查询高效的零阶微调提供了新步长方案。该工作将经典步长加速与零阶方差控制联系起来。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=P8EhH6ypA5](https://openreview.net/forum?id=P8EhH6ypA5)
