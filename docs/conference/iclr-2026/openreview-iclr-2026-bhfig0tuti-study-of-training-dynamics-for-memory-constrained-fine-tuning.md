---
title: Study of Training Dynamics for Memory-Constrained Fine-Tuning
title_zh: 内存受限微调的训练动力学研究
authors: "Aël Quélennec, Nour Hezbri, Pavlo Mozharovskyi, Van-Tam Nguyen, Enzo Tartaglione"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=BhfIg0tuti"
tags: ["query:zeroth-order"]
score: 4.0
evidence: 显存受限微调，用随机通道选择近似梯度，并非零阶方法
tldr: 随着模型增大而部署环境资源受限，深度网络的内存高效训练日益重要。本文提出TraDy迁移学习方案，基于层重要性可先验确定、动态随机通道选择优于静态近似的观察，在预选层内按轮次重采样通道。大量实验显示其在严格显存约束下于多种下游任务与架构上达到领先性能。该工作为内存受限微调提供了新的梯度近似视角，但仍依赖梯度而非零阶估计。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 模型规模增长而部署环境显存严格受限，需要更高效的迁移微调方案。
method: 提出TraDy，在预先确定的重要层内按轮次随机重采样通道，以实现更好的梯度近似。
result: 在多种任务与架构上于严格显存约束下取得领先性能，显存节省显著。
conclusion: 说明动态随机通道选择可有效支撑内存受限的迁移微调，但方法仍基于梯度。
---

## Abstract
Memory-efficient training of deep neural networks has become increasingly important as models grow larger while deployment environments impose strict resource constraints. We propose TraDy, a novel transfer learning scheme leveraging two key insights: layer importance for updates is architecture-dependent and determinable a priori, while dynamic stochastic channel selection provides superior gradient approximation compared to static approaches. We introduce a dynamic channel selection approach that stochastically resamples channels between epochs within preselected layers. Extensive experiments demonstrate TraDy achieves state-of-the-art performance across various downstream tasks and architectures while maintaining strict memory constraints, achieving up to 99\% activation sparsity, 95\% weight derivative sparsity, and 97\% reduction in FLOPs for weight derivative computation.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
显存受限微调，用随机通道选择近似梯度，并非零阶方法。

### 2. 核心内容
随着模型增大而部署环境资源受限，深度网络的内存高效训练日益重要。本文提出TraDy迁移学习方案，基于层重要性可先验确定、动态随机通道选择优于静态近似的观察，在预选层内按轮次重采样通道。大量实验显示其在严格显存约束下于多种下游任务与架构上达到领先性能。该工作为内存受限微调提供了新的梯度近似视角，但仍依赖梯度而非零阶估计。

### 3. 对应检索需求
Studies that fine tune large language model weights or adapter parameters using only forward passes and parameter perturbations。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=BhfIg0tuti](https://openreview.net/forum?id=BhfIg0tuti)
