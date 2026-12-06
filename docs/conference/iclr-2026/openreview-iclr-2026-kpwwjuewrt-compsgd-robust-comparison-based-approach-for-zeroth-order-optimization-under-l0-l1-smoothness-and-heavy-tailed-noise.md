---
title: "CompSGD: Robust Comparison-Based Approach for Zeroth-Order Optimization under $(L_0, L_1)$-Smoothness and Heavy-Tailed Noise"
title_zh: CompSGD：广义平滑与重尾噪声下稳健的基于比较零阶优化
authors: "Nikita Maksimovich Kornilov, Philip Zmushko, Svetlana Tkachenko, Artem Andreev, Vladimir Solodkin, Aleksandr Beznosikov"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=kpWwJueWRT"
tags: ["query:zeroth-order"]
score: 6.0
evidence: 基于比较的零阶更新方向估计
tldr: "针对仅能获得参数优劣比较信息、且噪声重尾、平滑性假设失效的零阶问题，本文提出基于比较的CompSGD方法。该方法仅利用两点函数值比较来估计更新方向，在广义(L0,L1)平滑与重尾噪声下有界矩条件下取得高概率收敛界。工作为零阶优化在强噪声环境下的方向估计提供了稳健方案，但其场景并非LLM微调。"
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零阶问题仅有比较信息且噪声重尾，标准平滑假设失效。
method: 提出MajorityVote-CompSGD，仅用两点函数值比较估计更新方向。
result: 在广义平滑与重尾噪声下给出首个高概率收敛界。
conclusion: 为强噪声零阶优化提供稳健的方向估计方法。
---

## Abstract
In modern non-convex optimization, more and more attention is drawn to zeroth-order problems where the only available information is which set of model parameters is better, without quantitative characteristics. The data in these problems can be extremely noisy, and the models themselves are so complex that the standard smoothness assumption fails to describe them. Motivated by these challenges, we propose new zeroth-order methods to deal with generalized $(L_0,L_1)$-smoothness and severe heavy-tailed noise with bounded $\kappa$-th moment. Using only comparisons of function values at two different points, our $\texttt{MajorityVote-CompSGD}$ method achieves the first-known high probability bound $\tilde{O}\left(\frac{\Delta \sigma^2 d^{9/2}}{\kappa^2}\left(\frac{L_0^3}{\varepsilon^{6}} + \frac{L_1^3}{\varepsilon^{3}}\right)\right), \kappa \in (0,2]$ for number of comparisons under symmetric independent noise. If function values are available, our $\texttt{minibatch-CompSGD}$ can converge to the desired average gradient norm after $\tilde{O}\left(\Delta\sigma^\frac{\kappa}{\kappa - 1}(\frac{d^{3/2}L_0}{\varepsilon^2} + \frac{d^{3/2}L_1}{\varepsilon})^\frac{2\kappa - 1}{\kappa - 1}\right), \kappa \in (0,2]$  function evaluations.  In addition, we provide convergence guarantees for Lipschitz noise, parameter-free tunings and in expectation bounds with milder $d$ dependence.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于比较的零阶更新方向估计。

### 2. 核心内容
针对仅能获得参数优劣比较信息、且噪声重尾、平滑性假设失效的零阶问题，本文提出基于比较的CompSGD方法。该方法仅利用两点函数值比较来估计更新方向，在广义(L0,L1)平滑与重尾噪声下有界矩条件下取得高概率收敛界。工作为零阶优化在强噪声环境下的方向估计提供了稳健方案，但其场景并非LLM微调。

### 3. 对应检索需求
Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=kpWwJueWRT](https://openreview.net/forum?id=kpWwJueWRT)
