---
title: "Stochastic Gaussian Zeroth-Order Optimization: Improved Convergence Analysis under Skewed Hessian Spectra"
title_zh: 随机高斯零阶优化：偏斜Hessian谱下改进的收敛性分析
authors: "Yilong Wang, Haishan Ye, Yong Liu, Ivor Tsang, Guang Dai, Jingdong Wang"
date: 2025-09-20
pdf: "https://openreview.net/pdf?id=Zk5jinDNGE"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 高斯扰动的零阶随机优化收敛性分析
tldr: 随机零阶优化中，用高斯向量预处理随机梯度的ZSG方法在实践中常优于逐坐标估计的ZSC方法，但其内在机理尚不清楚。本文在Hessian谱偏斜的条件下分析两种估计方式，首次从理论上解释ZSG的优势，并给出改进的收敛性保证。该结果为高维零阶优化中选择扰动分布与估计策略提供了理论指导。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 随机零阶优化中高斯向量估计优于坐标估计的现象长期缺乏理论解释。
method: 在Hessian谱偏斜假设下分析ZSG与ZSC两种随机零阶梯度估计方法的收敛行为。
result: 首次揭示ZSG在高维偏斜谱下更优的机理，并给出改进的收敛率。
conclusion: 为高维零阶优化中扰动分布与梯度估计策略的选择提供理论依据。
---

## Abstract
This paper addresses large-scale finite-sum optimization problems, which are particularly prevalent in the big data era. 
In the field of zeroth-order optimization, stochastic methods have become essential tools. 
Natural zeroth-order stochastic methods primarily rely on stochastic gradient descent (SGD).
Preprocessing the stochastic gradient using a Gaussian vector defines the method ZO-SGD-Gauss (ZSG), whereas estimating coordinate-wise partial derivatives defines ZO-SGD-Coordinate (ZSC).
Compared to ZSC, ZSG often demonstrates superior performance in practice.
However, the underlying mechanisms behind this phenomenon remain unclear in the academic community.
To the best of our knowledge, our work is the first to theoretically analyze the potential advantages of ZSG compared to ZSC.
To facilitate convergence analysis, the quadratic regularity assumption is introduced to generalize the smoothness and strong convexity to the Hessian matrix.
This assumption makes it possible to integrate Hessian information into the complexity analysis.
We provide a theoretical analysis proving the significant convergence improvement of ZSG. Finally, experiments on both synthetic and real-world datasets validate the effectiveness of our theoretical analysis.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
高斯扰动的零阶随机优化收敛性分析。

### 2. 核心内容
随机零阶优化中，用高斯向量预处理随机梯度的ZSG方法在实践中常优于逐坐标估计的ZSC方法，但其内在机理尚不清楚。本文在Hessian谱偏斜的条件下分析两种估计方式，首次从理论上解释ZSG的优势，并给出改进的收敛性保证。该结果为高维零阶优化中选择扰动分布与估计策略提供了理论指导。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=Zk5jinDNGE](https://openreview.net/forum?id=Zk5jinDNGE)
