---
title: Parameter-Free Variance Reduced Zeroth-Order Optimization for Non-Convex Problems
title_zh: 面向非凸问题的无参数方差缩减零阶优化
authors: "Yuxing Peng, Yuanyuan Liu, Fanhua Shang, Hongying Liu"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=6aTbJR95Gu"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 无参数方差缩减零阶优化框架
tldr: 针对标准零阶方法需仔细调优平滑参数与步长、实用性受限的问题，本文提出PF-VRZO框架，仅需问题维度和样本量即可自适应调整参数。作者给出两种基于坐标的算法变体，用于非凸有限和问题。理论分析表明该方法在无需人工调参的情况下取得方差缩减的收敛保证，提升了零阶优化的易用性。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 标准零阶优化需要精心调校平滑参数与步长，限制了其实际可用性。
method: 提出PF-VRZO框架，仅用维度和样本量自适应调整平滑与步长，并设计两种坐标型变体。
result: 在非凸有限和问题上给出两种算法的收敛性分析，实现免调参的方差缩减。
conclusion: 该方法降低了零阶优化的调参负担，提升了黑盒优化的实用性。
---

## Abstract
eroth-order optimization has become a vital tool for solving black-box learning problems where explicit gradients are unavailable. However, standard zeroth-order methods typically require careful tuning of algorithmic parameters such as the smoothing parameter and step size, which limits their practicality. In this paper, we propose PF-VRZO(Parameter free variance reduced zeroth-order methods), a novel parameter-free variance-reduced zeroth-order optimization framework for nonconvex finite-sum problems. Our method only requires minimal input information—problem dimension $d$ and sample size $n$—and adaptively adjusts the smoothing and step size parameters during the optimization process. We develop two algorithmic variants based on coordinate-wise and random-direction gradient estimators, respectively. We establish non-asymptotic convergence guarantees showing that PF-VRZO achieves  function query complexity of $\widetilde{\mathcal{O}}(d\sqrt{n}\epsilon^{-2})$ for finding stationary points. Additionally, we conduct experiments on non-convex phase retrieval and distributional robust optimization to validate the effectiveness of our method.
To the best of our knowledge, PF-VRZO is the first parameter-free zeroth-order algorithm that incorporates variance reduction techniques tailored specifically for nonconvex optimization problems.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
无参数方差缩减零阶优化框架。

### 2. 核心内容
针对标准零阶方法需仔细调优平滑参数与步长、实用性受限的问题，本文提出PF-VRZO框架，仅需问题维度和样本量即可自适应调整参数。作者给出两种基于坐标的算法变体，用于非凸有限和问题。理论分析表明该方法在无需人工调参的情况下取得方差缩减的收敛保证，提升了零阶优化的易用性。

### 3. 对应检索需求
variance-reduced zeroth-order optimization。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=6aTbJR95Gu](https://openreview.net/forum?id=6aTbJR95Gu)
