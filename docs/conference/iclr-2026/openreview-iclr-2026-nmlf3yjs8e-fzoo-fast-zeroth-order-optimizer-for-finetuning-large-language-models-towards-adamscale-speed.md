---
title: "FZOO: Fast Zeroth-Order Optimizer for Fine‑Tuning Large Language Models towards Adam‑Scale Speed"
title_zh: FZOO：面向大语言模型微调的Adam级速度快速零阶优化器
authors: "Sizhe Dang, yangyangGuo, Yanjun Zhao, xiaodong zheng, Guang Dai, Ivor Tsang, Haishan Ye"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=NMlF3YjS8E"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 仅前向估计梯度的快速零阶LLM微调优化器
tldr: 针对一阶优化器反向传播导致显存开销巨大、而MeZO等零阶方法收敛需数倍步数的问题，本文提出FZOO快速零阶优化器。该方法通过减少总前向评估次数等方式，在仅用前向估计梯度的同时显著提升收敛速度。实验表明其可逼近Adam级别的训练速度，同时保持零阶微调的显存优势，为大规模语言模型的高效微调提供了新方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 一阶优化器反向传播显存开销巨大，而现有零阶方法收敛步数过多。
method: 提出FZOO，通过减少总前向评估次数等策略加速仅前向的零阶微调。
result: 在保持零阶显存优势的同时，训练速度逼近Adam级别。
conclusion: FZOO缓解了零阶微调中速度与显存的权衡，提升了大模型微调效率。
---

## Abstract
Fine-tuning large language models (LLMs) often faces GPU memory bottlenecks: the backward pass of first-order optimizers like Adam increases memory usage to more than 10 times the inference level (e.g., 633~GB for OPT-30B). Zeroth-order (ZO) optimizers avoid this cost by estimating gradients only from forward passes, yet existing methods like MeZO usually need tens of times more steps to converge. Can this trade-off between speed and memory in ZO be fundamentally improved? Normalized-SGD, for instance, demonstrates strong empirical performance with greater memory efficiency than Adam. In light of this, we introduce FZOO, a Fast Zeroth-Order Optimizer towards Adam-Scale Speed. On the one hand, FZOO reduces the total forward passes needed for convergence by employing batched one-sided estimates that adapt step-sizes based on the standard deviation of batch losses. On the other hand, it accelerates per-batch computation through the use of Rademacher random vector (±1) perturbations, which also enables further speedups through batched evaluation. Extensive experiments on diverse models (including RoBERTa-large, the OPT family (350M-66B), Phi-2, and Llama3) across 11 varied downstream tasks validate FZOO's effectiveness. On average, FZOO outperforms MeZO by +3% in accuracy while requiring 3$\times$fewer forward passes. Notably, for the RoBERTa-large model, FZOO achieves average improvements of +5.6% in accuracy and 18$\times$reduction in forward passes compared to MeZO, achieving convergence speeds comparable to Adam. We also provide theoretical analysis proving FZOO’s formal equivalence to a normalized-SGD update rule and establishing its convergence guarantees. Beyond full-parameter tuning, FZOO plugs smoothly into PEFT techniques, unlocking even larger memory savings. Taken together, our results make single-GPU, high-speed, full-parameter fine-tuning realistic today and point toward future work on memory-efficient pre-training. Code: https://github.com/DKmiyan/FZOO

---

## 论文详细总结（自动生成）

### 1. 检索相关性
仅前向估计梯度的快速零阶LLM微调优化器。

### 2. 核心内容
针对一阶优化器反向传播导致显存开销巨大、而MeZO等零阶方法收敛需数倍步数的问题，本文提出FZOO快速零阶优化器。该方法通过减少总前向评估次数等方式，在仅用前向估计梯度的同时显著提升收敛速度。实验表明其可逼近Adam级别的训练速度，同时保持零阶微调的显存优势，为大规模语言模型的高效微调提供了新方案。

### 3. 对应检索需求
forward-only zeroth-order optimization for fine-tuning large language models without backpropagation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=NMlF3YjS8E](https://openreview.net/forum?id=NMlF3YjS8E)
