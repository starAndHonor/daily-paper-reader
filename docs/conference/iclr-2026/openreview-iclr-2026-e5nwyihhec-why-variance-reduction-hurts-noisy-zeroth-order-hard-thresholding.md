---
title: Why Variance Reduction Hurts Noisy Zeroth-Order Hard-Thresholding?
title_zh: 为什么方差缩减会损害含噪零阶硬阈值方法？
authors: "Haoran Fang, Jiayang Zhong, Xinzhe Yuan, Bin Gu"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=E5NwyihhEc"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 分析含噪函数输出下方差缩减零阶硬阈值方法的表现
tldr: 针对仅能访问函数输出的黑盒稀疏优化问题，近期出现了随机与方差缩减的零阶硬阈值算法，但实际中函数输出常含噪声，加剧了零阶与硬阈值的冲突并削弱理论保证。本文研究含噪情形下零阶硬阈值算法的表现，给出其随机版本的收敛性分析。结果揭示了噪声如何影响方差缩减的有效性，说明方差缩减在某些噪声条件下反而有害。该工作为理解方差缩减零阶方法的鲁棒性边界提供了理论依据。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 实际函数输出含噪声会加剧零阶与硬阈值冲突，削弱方差缩减算法的理论保证。
method: 研究含噪条件下随机与方差缩减零阶硬阈值算法，并给出其收敛性分析。
result: 分析揭示噪声如何影响方差缩减效果，说明其在一定噪声下反而有害。
conclusion: 刻画了方差缩减零阶硬阈值方法的鲁棒性边界。
---

## Abstract
The hard-thresholding gradient descent approach is a primary method for solving $\ell_0$-constrained optimization problems to achieve sparsity. In the black-box setting, where only function outputs are accessible, recent work has introduced stochastic and variance-reduced zeroth-order hard-thresholding algorithms to establish both algorithmic and theoretical feasibility, specifically addressing the inherent conflict between zeroth-order and hard-thresholding. However, in practice, function outputs often contain noise, which exacerbates their conflict and undermines the robustness of these algorithms' guarantees. In this work, we investigate the performance for noisy zeroth-order hard-thresholding algorithms, providing convergence analysis for its stochastic version. Furthermore, we theoretically demonstrate the zeroth-order hard-thresholding variance reduction algorithms leveraging historical gradients inherently lowers the tolerable noise upper bound. Contrary to usual presumptions, our findings reveal that variance reduction techniques fail to enhance performance in this setting and even lead to worse feasibility compared to simpler methods without such techniques. These theoretical insights are validated through experiments on a sparse regression problem, black-box adversarial attacks, and biological gene expression.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
分析含噪函数输出下方差缩减零阶硬阈值方法的表现。

### 2. 核心内容
针对仅能访问函数输出的黑盒稀疏优化问题，近期出现了随机与方差缩减的零阶硬阈值算法，但实际中函数输出常含噪声，加剧了零阶与硬阈值的冲突并削弱理论保证。本文研究含噪情形下零阶硬阈值算法的表现，给出其随机版本的收敛性分析。结果揭示了噪声如何影响方差缩减的有效性，说明方差缩减在某些噪声条件下反而有害。该工作为理解方差缩减零阶方法的鲁棒性边界提供了理论依据。

### 3. 对应检索需求
variance-reduced zeroth-order optimization。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=E5NwyihhEc](https://openreview.net/forum?id=E5NwyihhEc)
