---
title: "PeFoo-L: A General Framework for Preconditioned Enhanced Forward-Only Optimizer in LLM Fine-tuning on the Edge"
title_zh: PeFoo-L：面向边缘端大语言模型微调的预条件增强前向仅优化通用框架
authors: "Yuanfang Wang, Yu Li, Zhinan Qin, Jianli Chen, Jun Yu, Kun Wang"
date: 2025-09-19
pdf: "https://openreview.net/pdf?id=LdcquFw3kf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 面向大模型微调的预条件前向仅优化器，消除反向传播并改善 MeZO 类收敛
tldr: 针对边缘设备微调大语言模型时反向传播显存和计算开销过高、现有前向仅优化器在异构曲率下收敛慢且不稳定的问题，论文提出 PeFoo 通用框架，将预条件策略融入前向仅优化并修正 HiZOO 的偏差与不稳定来源。摘要表明该框架旨在提升免反向传播微调的收敛速度和稳定性，为资源受限场景提供更稳健的零阶微调方案。其意义在于把预条件增强引入 MeZO 类前向仅范式，扩展了低显存大模型微调的可用方法。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 边缘设备微调大模型受反向传播显存与计算开销限制，现有前向仅优化器在异构曲率下收敛慢且不稳定。
method: 提出 PeFoo 框架，将预条件策略引入前向仅优化，并修正 HiZOO 的偏差与不稳定来源。
result: 摘要称该框架可改善异构曲率损失面上的收敛速度和稳定性，同时保持免反向传播。
conclusion: 为资源受限边缘端提供了更稳健的低显存大模型零阶微调方案，扩展了 MeZO 类前向仅优化范式。
---

## Abstract
Fine-tuning Large Language Models (LLMs) on resource-constrained edge devices is a critical but challenging task, primarily due to the prohibitive memory and computational costs of backpropagation. While forward-only optimizers like MeZO mitigate these costs by eliminating the backward pass, they often suffer from slow and unstable convergence, particularly on loss landscapes with heterogeneous curvature. To address this limitation, we introduce PeFoo, a general framework for preconditioner enhanced forward only optimizer. PeFoo integrates a carefully designed preconditioning strategy into the forward-only paradigm, corrects a fundamental source of bias and instability present in prior work HiZOO. Furthermore, to counteract the memory overhead introduced by the preconditioner itself, we propose PeFoo-L, which employs a layer-wise update strategy. This approach constrains preconditioner storage and weight updates to a single layer per iteration, reducing the overall memory footprint and data traffic.
Experimental results validate the effectiveness of our framework. On the OPT-1.3B model, PeFoo surpasses the accuracy of leading zeroth-order methods MeZO and HiZOO by 2.7\% and 2.1\%, respectively. Furthermore, PeFoo-L achieves a memory footprint reduction of over 2.73$\times$ and 1.75$\times$ compared to Adam and HiZOO, while delivering faster convergence speed compared to MeZO and HiZOO.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向大模型微调的预条件前向仅优化器，消除反向传播并改善 MeZO 类收敛。

### 2. 核心内容
针对边缘设备微调大语言模型时反向传播显存和计算开销过高、现有前向仅优化器在异构曲率下收敛慢且不稳定的问题，论文提出 PeFoo 通用框架，将预条件策略融入前向仅优化并修正 HiZOO 的偏差与不稳定来源。摘要表明该框架旨在提升免反向传播微调的收敛速度和稳定性，为资源受限场景提供更稳健的零阶微调方案。其意义在于把预条件增强引入 MeZO 类前向仅范式，扩展了低显存大模型微调的可用方法。

### 3. 对应检索需求
forward-only zeroth-order optimization for fine-tuning large language models without backpropagation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=LdcquFw3kf](https://openreview.net/forum?id=LdcquFw3kf)
