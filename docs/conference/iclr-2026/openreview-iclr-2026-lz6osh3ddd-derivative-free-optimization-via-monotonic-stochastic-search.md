---
title: Derivative-Free Optimization via Monotonic Stochastic Search
title_zh: 基于单调随机搜索的无导数优化
authors: "Taha EL BAKKALI, Omar Saadi"
date: 2025-09-20
pdf: "https://openreview.net/pdf?id=LZ6Osh3DDD"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 使用单高斯扰动的单调随机搜索实现无导数优化
tldr: 该文研究仅依赖函数取值的零阶无导数优化问题，提出单调随机搜索MSS及其变体pMSS和MSSGA。算法每轮采样一个高斯扰动方向，并依据单次扰动结果执行改进或保持更新。理论分析证明在光滑非凸目标下取得O(sqrt(d)/sqrt(T))的梯度范数收敛率，为高维零阶搜索提供了简洁且可证明的优化框架。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶无导数优化需要简洁且具收敛保证的随机搜索策略。
method: 提出每轮采样单个高斯方向的单调随机搜索及其持续化和梯度近似变体。
result: 证明光滑非凸目标下达到O(sqrt(d)/sqrt(T))的梯度范数收敛率。
conclusion: 该工作为仅用函数评估的高维优化提供了理论清晰的直接搜索方法。
---

## Abstract
We consider the problem of minimizing a differentiable function $f:\mathbb{R}^d \to \mathbb{R}$ using only function evaluations, in the zeroth-order (derivative-free) setting. We propose three related monotone stochastic algorithms: the \emph{Monotonic Stochastic Search} (MSS), persistent Monotonic Stochastic Search (pMSS), and MSS variant with gradient-approximation (MSSGA). MSS is a minimal stochastic direct-search method that samples a single Gaussian direction per iteration and performs an improve-or-stay update based on a single perturbation. For smooth non-convex objectives, we prove an averaged gradient-norm rate $\mathcal{O}(\sqrt{d}/\sqrt{T})$ in expectation, so that $\mathcal{O}(d/\varepsilon^2)$ function evaluations suffice to reach $\mathbb{E}||\nabla f(\theta^t)||_2 \le \varepsilon$, improving the quadratic dependence on $d$ of deterministic direct search while matching the best known stochastic bounds. In addition, we propose a practical variant, pMSS, that reuses successful search directions with sufficient decrease, and establish that it guarantees $\liminf{t\to\infty}||\nabla f(\theta^t)||_2 = 0$ almost surely. Since MSS relies solely on pairwise comparisons between $f(\theta^t)$ and $f(\theta^t+\alpha_t s_t)$, it falls within the class of optimization algorithms that assume access to an exact ranking oracle. We then generalize this framework to a stochastic ranking-oracle setting satisfying a local power-type margin condition, and demonstrate that a majority vote over $N$ noisy comparisons preserves the $\mathcal{O}(d/\varepsilon^2)$ gradient complexity in terms of iteration count, given suitably designed oracle queries. MSSGA uses finite-difference directional derivatives while enforcing monotonic descent. In the smooth non-convex regime, we show that the best gradient iterate converges almost surely at a rate of $o(1/\sqrt{T})$ almost surely. To the best of our knowledge, this result provides the first $o(1/\sqrt{T})$ almost-sure convergence guarantee for gradient-approximation methods employing random directions. Furthermore, our analysis extends to the classical Random Gradient-Free (RGF) algorithm, establishing the same almost-sure convergence rate, which has not been previously shown for RGF. Finally, we show that MSS remains robust beyond the smooth setting: when $f$ is continuously differentiable, the iterates satisfy $\liminf{t\to\infty}||\nabla f(\theta^t)||_2=0$ almost surely.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
使用单高斯扰动的单调随机搜索实现无导数优化。

### 2. 核心内容
该文研究仅依赖函数取值的零阶无导数优化问题，提出单调随机搜索MSS及其变体pMSS和MSSGA。算法每轮采样一个高斯扰动方向，并依据单次扰动结果执行改进或保持更新。理论分析证明在光滑非凸目标下取得O(sqrt(d)/sqrt(T))的梯度范数收敛率，为高维零阶搜索提供了简洁且可证明的优化框架。

### 3. 对应检索需求
Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=LZ6Osh3DDD](https://openreview.net/forum?id=LZ6Osh3DDD)
