---
title: "HyperFlow: Gradient-Free Emulation of Few-Shot Fine-Tuning"
title_zh: HyperFlow：少样本微调的免梯度模拟
authors: "Donggyun Kim, Chanwoo Kim, Seunghoon Hong"
date: 2025-09-14
pdf: "https://openreview.net/pdf?id=fnLfv5jieI"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 免梯度微调，仅用辅助网络前向计算模拟梯度下降
tldr: 少样本场景下的测试时微调通常依赖多步反向传播，在资源受限设备或端侧代价高昂。本文将梯度下降视为常微分方程的欧拉离散，训练一个轻量辅助网络仅用支持集预测任务条件漂移，使适配过程只需数次前向计算。实验表明该方法无需计算梯度即可模拟微调效果，显著降低计算开销。这为资源受限环境下的免梯度测试时适配提供了新思路。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 少样本测试时微调需要多步反向传播，在资源受限设备上计算代价过高。
method: 把梯度下降写成常微分方程的欧拉离散，用轻量辅助网络在支持集上预测任务条件漂移。
result: 适配仅需若干次辅助网络前向计算，无需梯度即可近似微调带来的收益。
conclusion: 提供了一种面向资源受限与端侧场景的免梯度测试时适配方案。
---

## Abstract
While test-time fine-tuning is beneficial in few-shot learning, the need for multiple backpropagation steps can be prohibitively expensive in resource-constrained environments or end devices. To address this limitation, we propose a computationally efficient test-time adaptation approach that emulates gradient descent without computing gradients. Specifically, we formulate gradient descent as an Euler discretization of an ordinary differential equation (ODE) and train a lightweight auxiliary network to predict the task-conditional drift using only the few-shot support set. The adaptation then reduces to a simple numerical integration (e.g., via the Euler method), which requires only a few forward passes of the auxiliary network—no gradients or forward passes of the target model are needed. In experiments on cross-domain few-shot classification using the Meta-Dataset and CD-FSL benchmarks, our method significantly improves out-of-domain performance over the non-fine-tuned baseline while incurring only 6% of peak memory and 0.1% of the FLOPs of standard fine-tuning, thus establishing a practical middle ground between direct transfer and fine-tuning approaches.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
免梯度微调，仅用辅助网络前向计算模拟梯度下降。

### 2. 核心内容
少样本场景下的测试时微调通常依赖多步反向传播，在资源受限设备或端侧代价高昂。本文将梯度下降视为常微分方程的欧拉离散，训练一个轻量辅助网络仅用支持集预测任务条件漂移，使适配过程只需数次前向计算。实验表明该方法无需计算梯度即可模拟微调效果，显著降低计算开销。这为资源受限环境下的免梯度测试时适配提供了新思路。

### 3. 对应检索需求
gradient-free fine-tuning。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=fnLfv5jieI](https://openreview.net/forum?id=fnLfv5jieI)
