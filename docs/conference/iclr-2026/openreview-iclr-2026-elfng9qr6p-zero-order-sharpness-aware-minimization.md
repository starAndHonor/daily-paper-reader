---
title: Zero-Order Sharpness-Aware Minimization
title_zh: 零阶锐度感知最小化
authors: "Yao Fu, Yihang Jin, Chun-Xia Zhang, Junmin Liu, Haishan Ye"
date: 2025-09-13
pdf: "https://openreview.net/pdf?id=elFNG9Qr6p"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 用Rademacher扰动估计梯度进行提示微调，无需反向传播
tldr: 针对传统基于梯度的提示微调计算开销大、效率低的问题，作者提出零阶锐度感知最小化（ZOSA）框架，将零阶优化与锐度感知最小化结合用于提示调优。方法采用Rademacher扰动向量在无需反向传播的情况下估计梯度，并借助锐度感知原理寻找损失地形的平坦极小值以提升泛化，同时用由损失波动引导的自适应学习率保证收敛稳定。少样本实验显示该方法在效率与泛化上均有改善，为无反向传播的参数高效适配提供了新思路。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 基于梯度的提示微调计算密集、效率低，亟需无反向传播的轻量优化方案。
method: 提出ZOSA，用Rademacher扰动估计梯度并结合锐度感知最小化与自适应学习率。
result: 少样本学习实验显示其在无反向传播下取得更好的泛化与稳定收敛。
conclusion: 为提示调优提供了高效且泛化的零阶优化框架。
---

## Abstract
Prompt learning has become a key method for adapting large language models to specific tasks with limited data. However, traditional gradient-based optimization methods for tuning prompts are computationally intensive, posing challenges for efficiency. We introduce ZOSA (Zero-Order Sharpness-Aware Minimization), a novel optimization framework that integrates zero-order optimization with sharpness-aware minimization to enhance prompt tuning. ZOSA employs Rademacher perturbation vectors to estimate gradients without requiring backpropagation. By incorporating sharpness-aware principles, it targets flat minima in the loss landscape, improving generalization. An adaptive learning rate, guided by loss variability, further ensures stable convergence. Experiments on few-shot learning tasks, such as text classification and natural language inference, show that ZOSA significantly outperforms existing methods. With its theoretical foundation and computational efficiency, ZOSA offers a practical solution for prompt-based learning in resource-limited settings.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
用Rademacher扰动估计梯度进行提示微调，无需反向传播。

### 2. 核心内容
针对传统基于梯度的提示微调计算开销大、效率低的问题，作者提出零阶锐度感知最小化（ZOSA）框架，将零阶优化与锐度感知最小化结合用于提示调优。方法采用Rademacher扰动向量在无需反向传播的情况下估计梯度，并借助锐度感知原理寻找损失地形的平坦极小值以提升泛化，同时用由损失波动引导的自适应学习率保证收敛稳定。少样本实验显示该方法在效率与泛化上均有改善，为无反向传播的参数高效适配提供了新思路。

### 3. 对应检索需求
forward-only zeroth-order optimization for fine-tuning large language models without backpropagation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=elFNG9Qr6p](https://openreview.net/forum?id=elFNG9Qr6p)
