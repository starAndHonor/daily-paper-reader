---
title: Zeroth-Order Constrained Optimization from a Control Perspective via Feedback Linearization
title_zh: 基于反馈线性化的控制视角零阶约束优化
authors: "Runyu Zhang, Gioele Zardini, Asuman E. Ozdaglar, Jeff S Shamma, Na Li"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=nzRosESf0H"
tags: ["query:zeroth-order"]
score: 4.0
evidence: 基于噪声梯度估计的零阶约束优化
tldr: 针对黑箱约束下安全无导数优化困难、现有零阶方法多假设白盒或凸设置的问题，本文提出基于控制理论的零阶优化框架。该方法利用反馈线性化构造ZOFL算法族，适用于等式与不等式约束，仅需噪声采样梯度估计即可保证可行性。工作拓展了零阶优化在一般非凸约束场景的适用性，但不涉及语言模型微调。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 黑箱约束下的安全零阶优化在非凸一般情形仍待解决。
method: 借助反馈线性化提出ZOFL算法族，仅用噪声采样梯度估计保证可行性。
result: 在等式与不等式约束下可证明地维持可行性。
conclusion: 拓展了零阶约束优化的适用范围，但与LLM微调无关。
---

## Abstract
Designing safe derivative-free optimization algorithms under unknown constraints is a fundamental challenge in modern learning and control. Most existing zeroth-order (ZO) approaches typically assume white-box constraints or focus on convex settings, leaving the general case of nonconvex optimization with black-box constraints largely open. We propose a control-theoretic framework for ZO constrained optimization that enforces feasibility without relying on solving costly convex subproblems. Leveraging feedback linearization, we introduce a family of ZO feedback linearization (ZOFL) algorithms applicable to both equality and inequality constraints. Our method requires only noisy, sample-based gradient estimates yet provably guarantees constraint satisfaction under mild regularity conditions. We establish finite-time bounds on constraint violation and further present a midpoint discretization variant that further improves feasibility without sacrificing optimality. Empirical results demonstrate that ZOFL consistently outperforms standard ZO baselines, achieving competitive objective values while maintaining feasibility.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于噪声梯度估计的零阶约束优化。

### 2. 核心内容
针对黑箱约束下安全无导数优化困难、现有零阶方法多假设白盒或凸设置的问题，本文提出基于控制理论的零阶优化框架。该方法利用反馈线性化构造ZOFL算法族，适用于等式与不等式约束，仅需噪声采样梯度估计即可保证可行性。工作拓展了零阶优化在一般非凸约束场景的适用性，但不涉及语言模型微调。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=nzRosESf0H](https://openreview.net/forum?id=nzRosESf0H)
