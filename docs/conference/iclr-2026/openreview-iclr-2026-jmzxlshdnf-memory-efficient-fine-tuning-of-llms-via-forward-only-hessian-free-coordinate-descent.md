---
title: Memory Efficient Fine-Tuning of LLMs via Forward-Only Hessian-Free Coordinate Descent
title_zh: 通过仅前向无Hessian坐标下降实现大语言模型的高效显存微调
authors: "Zhiyuan Yu, Yifei Cheng, Liang Ding, Xinmei Tian, Li Shen, Dacheng Tao"
date: 2025-09-18
pdf: "https://openreview.net/pdf?id=jMzXLsHdnF"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 通过无Hessian分块坐标下降实现仅前向的零阶大模型微调
tldr: 针对大语言模型微调依赖反向传播、显存开销大的问题，零阶优化器以仅前向方式省去激活显存，但其收敛慢，而引入Hessian信息又会占用与权重同量级的内存。为此作者提出零阶分块坐标下降（BCD）方法，在保持前向无反向传播与低显存的同时加速收敛。实验表明该方法在显存受限条件下取得优于既有零阶优化器的表现。该工作为零阶微调中的收敛加速与内存效率平衡提供了新方案。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零阶前向优化省显存但收敛慢，引入Hessian又需与权重同量级的内存。
method: 提出零阶分块坐标下降（BCD），在仅前向、低显存条件下加速零阶微调收敛。
result: 实验显示其在显存受限下表现优于既有零阶优化器。
conclusion: 为内存高效且快速收敛的零阶大模型微调提供新方法。
---

## Abstract
Fine-tuning large language models (LLMs) for specific downstream tasks has traditionally relied on memory-intensive optimizers using classical backpropagation, which demands substantial memory to store model states for gradient computation, motivating the development of memory-efficient zeroth-order optimizers that operate in a forward-only manner. However, the slower convergence of the zeroth-order optimizer remains a challenge, which recent research addresses by incorporating Hessian information to accelerate training, although storing even the diagonal Hessian requires memory equivalent to that of the model weights, leading to significant memory usage. To mitigate this problem, we propose a zeroth-order block coordinate descent (BCD)-Newton optimizer with coordinate updates adaptive to second-order information, allowing us to treat model layers as separate blocks and update only a greedily selected subset per training iteration, thereby reducing memory requirements while accelerating convergence. Specifically, at each iteration, an active set of layers is selected according to the block Gauss-Southwell-Diagonal rule, and their weights are updated while the other layers remain fixed, with compressed diagonal Hessian information stored and updated exclusively for the active layers. For fine-tuning foundation models across small to large sizes (OPT-1.3B and 30B, LLaMA-2-7B), our method achieves up to 40% memory reduction compared to existing Hessian-informed zeroth-order methods, while preserving baseline accuracy and memory usage to zeroth-order methods across various tasks, offering a memory-efficient alternative method for LLMs fine-tuning, especially on memory-constrained devices.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过无Hessian分块坐标下降实现仅前向的零阶大模型微调。

### 2. 核心内容
针对大语言模型微调依赖反向传播、显存开销大的问题，零阶优化器以仅前向方式省去激活显存，但其收敛慢，而引入Hessian信息又会占用与权重同量级的内存。为此作者提出零阶分块坐标下降（BCD）方法，在保持前向无反向传播与低显存的同时加速收敛。实验表明该方法在显存受限条件下取得优于既有零阶优化器的表现。该工作为零阶微调中的收敛加速与内存效率平衡提供了新方案。

### 3. 对应检索需求
forward-only zeroth-order optimization for fine-tuning large language models without backpropagation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=jMzXLsHdnF](https://openreview.net/forum?id=jMzXLsHdnF)
