---
title: "Generalized Smoothness in Stochastic Convex Optimization: First- and Zero-Order Methods"
title_zh: 随机凸优化中的广义平滑：一阶与零阶方法
authors: "Aleksandr Lobanov, Alexander Gasnikov"
date: 2025-09-17
pdf: "https://openreview.net/pdf?id=a4LbWVcCmt"
tags: ["query:zeroth-order"]
score: 5.0
evidence: 广义平滑下零阶方法的收敛分析
tldr: 本文研究广义平滑假设下的随机凸优化问题。作者针对无偏与有偏梯度预言机，给出裁剪SGD与归一化SGD达到指数下降的迭代复杂度，并将收敛结果推广到零阶方法。工作为零阶优化在复杂平滑条件下的收敛性提供了理论刻画，属于方法论层面的支撑，但并未涉及语言模型微调场景。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 复杂模型下标准平滑假设难以刻画，需要广义平滑理论。
method: 分析裁剪与归一化SGD在有偏/无偏预言机下的迭代复杂度，并推广至零阶。
result: 在凸设置下给出明确的迭代复杂度上界。
conclusion: 为零阶方法的收敛理论提供支撑，但不涉及LLM微调。
---

## Abstract
This paper is devoted to the study of stochastic optimization problems under the generalized smoothness assumption. By considering the unbiased gradient oracle in _Stochastic Gradient Descent_, we provide strategies to achieve in bounds the summands with exponential objective decrease. In particular, in the case $L_0 = 0$, we obtain in the **convex setup** the iteration complexity: $N = \mathcal{O} \left( L_1R \log\frac{1}{\varepsilon} + \frac{L_1 c R^2}{\varepsilon}\right)$ for _Clipped Stochastic Gradient Descent_ and $N =  \mathcal{O} \left(L_1R \log\frac{1}{\varepsilon}\right)$ for _Normalized Stochastic Gradient Descent_. Furthermore, we generalize the convergence results to the case with a biased gradient oracle, and show that the power of $(L_0,L_1)$-smoothness extends to _zero-order algorithms_. Finally, we demonstrate the possibility of the zero-order algorithm outperforming the first-order algorithm in the convex setup through numerical experimentation, which has aroused some interest in the machine learning community -- logistic regression problem.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
广义平滑下零阶方法的收敛分析。

### 2. 核心内容
本文研究广义平滑假设下的随机凸优化问题。作者针对无偏与有偏梯度预言机，给出裁剪SGD与归一化SGD达到指数下降的迭代复杂度，并将收敛结果推广到零阶方法。工作为零阶优化在复杂平滑条件下的收敛性提供了理论刻画，属于方法论层面的支撑，但并未涉及语言模型微调场景。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=a4LbWVcCmt](https://openreview.net/forum?id=a4LbWVcCmt)
