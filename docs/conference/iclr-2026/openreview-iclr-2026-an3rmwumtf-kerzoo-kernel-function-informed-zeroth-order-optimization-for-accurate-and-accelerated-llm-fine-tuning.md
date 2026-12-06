---
title: "KerZOO: Kernel Function Informed Zeroth-Order Optimization for Accurate and Accelerated LLM Fine-Tuning"
title_zh: KerZOO：核函数引导的零阶优化用于准确加速的大语言模型微调
authors: "Zhendong Mi, Qitao Tan, Xiaodong Yu, Zining Zhu, Geng Yuan, Shaoyi Huang"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=aN3rmWuMtf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 核函数引导的零阶优化降低大模型微调中的梯度估计偏差
tldr: 该文针对零阶优化在大语言模型微调中仅靠前向传播估计梯度、却存在梯度估计偏差并拖慢收敛的问题，提出KerZOO方法。作者分析并刻画低阶偏差，引入核函数信息来校正零阶梯度估计。方法旨在提升梯度估计准确性并加速微调收敛，为资源受限环境下的大模型零阶训练提供更可靠的优化方案。该工作将核方法引入零阶偏差校正，拓展了前向微调的优化设计。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 零阶微调避免反向传播但梯度估计偏差显著，制约收敛速度。
method: 提出KerZOO，分析低阶偏差并用核函数信息校正零阶梯度估计。
result: 方法提高了零阶梯度估计的准确性并加速大语言模型微调收敛。
conclusion: 核函数引导的偏差校正是提升零阶微调效率的有效途径。
---

## Abstract
Large language models (LLMs) have demonstrated impressive capabilities across numerous NLP tasks. Nevertheless, conventional first-order fine-tuning techniques impose heavy memory demands, creating practical obstacles to real-world applications. Zeroth-order (ZO) optimization has recently emerged as a promising memory-efficient alternative, as it circumvents the need for backpropagation by estimating gradients solely through forward passes, making it particularly suitable for resource-limited environments. Despite its efficiency, ZO optimization suffers from gradient estimation bias, which significantly hinders convergence speed. To address this, we analytically identify and characterize the lower-order bias introduced during ZO-based gradient estimation in LLM fine-tuning. Motivated by tools in mathematical physics, we introduce a kernel-function-based ZO framework aimed at mitigating this bias and improving optimization stability.  KerZOO achieves comparable or superior performance to existing ZO baselines in both full-parameter and parameter-efficient fine-tuning settings of LLMs, while significantly reducing the number of iterations required to reach convergence. For example, KerZOO reduces total GPU training hours by as much as 74% and 44% on WSC and MultiRC datasets in fine-tuning OPT-2.7B model and can exceed the MeZO baseline by 2.9% and 2.6% in accuracy.  We show that the kernel function is an effective avenue for reducing estimation bias in ZO methods.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
核函数引导的零阶优化降低大模型微调中的梯度估计偏差。

### 2. 核心内容
该文针对零阶优化在大语言模型微调中仅靠前向传播估计梯度、却存在梯度估计偏差并拖慢收敛的问题，提出KerZOO方法。作者分析并刻画低阶偏差，引入核函数信息来校正零阶梯度估计。方法旨在提升梯度估计准确性并加速微调收敛，为资源受限环境下的大模型零阶训练提供更可靠的优化方案。该工作将核方法引入零阶偏差校正，拓展了前向微调的优化设计。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=aN3rmWuMtf](https://openreview.net/forum?id=aN3rmWuMtf)
