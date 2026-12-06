---
title: "Three Forward, One Backward: Memory-Efficient Full-Rank Fine-Tuning of Large Models via Extra Forward Passes"
title_zh: 三次前向一次反向：通过额外前向传播实现大模型显存高效全秩微调
authors: "Jia Zhang, Yu Bai, Hualin Zhang, Tianshuo Chen, Zhaogeng Liu, zhiqiang xu, Yi Chang, Bin Gu"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=373rsDQsq4"
tags: ["query:zeroth-order"]
score: 4.0
evidence: 通过额外前向传播实现大模型低显存全秩微调，但仍需一次反向传播
tldr: 针对大语言模型全参数微调显存开销大、LoRA低秩更新性能受限的问题，论文提出三次前向一次反向的显存高效全秩微调方法，通过额外前向传播近似全秩参数更新。摘要表明该方法试图在接近低秩适配的显存开销下获得更好的全秩微调效果，但仍保留一次反向传播，因此与前向仅零阶微调相邻而非相同。该工作为显存受限场景提供了介于前向仅与标准反向传播之间的折中思路。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 传统全参数微调显存开销大，LoRA受低秩子空间限制，近期仅前向微调又存在效率或精度不足。
method: 提出三次前向一次反向的微调策略，用额外前向传播近似全秩更新并降低显存占用。
result: 摘要显示该方法旨在以接近LoRA的显存开销取得优于低秩更新的全秩微调性能。
conclusion: 为显存受限的大模型全秩微调提供了介于前向仅与标准反向传播之间的折中方案。
---

## Abstract
Fine-tuning large language models (LLMs) has achieved significant success in downstream tasks.
However, as the model size continues to grow, traditional fine-tuning methods have become increasingly impractical due to their high computational and memory costs.
This has motivated researchers to explore parameter-efficient and memory-friendly fine-tuning strategies to enable scalable approaches, with Low-Rank Adaptation (LoRA) standing out as a representative work.
However, the LoRA update is restricted to a low-rank subspace, which results in suboptimal performance compared to the full-parameter update.
Recent research has also explored memory-efficient fine-tuning LLMs using just forward passes while suffer from high variance in gradient estimation and low convergence speed.
To address the issues above, we propose a new alternating optimization framework called LMAO (**L**ow-rank and **M**emory-efficient Zeroth-Order **A**lternating **O**ptimization), which combines the advantages of LoRA and MeZO.
This method alternately updates the low-rank components and zeroth-order directions during training.
By performing three forward propagations and one backward propagation, each update is full-rank, thereby reducing feature loss and enabling efficient fine-tuning under strict memory constraints.
We provide theoretical guarantees on the convergence and convergence rate of this method.
Empirical results demonstrate that, in experiments on multiple models (e.g., OPT, RoBERTa-large), LMAO achieves performance comparable to first-order methods.
This presents a practical and scalable solution for fine-tuning large-scale models.
Our source code is available at [https://github.com/workelaina/LMAO](https://github.com/workelaina/LMAO).

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过额外前向传播实现大模型低显存全秩微调，但仍需一次反向传播。

### 2. 核心内容
针对大语言模型全参数微调显存开销大、LoRA低秩更新性能受限的问题，论文提出三次前向一次反向的显存高效全秩微调方法，通过额外前向传播近似全秩参数更新。摘要表明该方法试图在接近低秩适配的显存开销下获得更好的全秩微调效果，但仍保留一次反向传播，因此与前向仅零阶微调相邻而非相同。该工作为显存受限场景提供了介于前向仅与标准反向传播之间的折中思路。

### 3. 对应检索需求
Studies that fine tune large language model weights or adapter parameters using only forward passes and parameter perturbations。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=373rsDQsq4](https://openreview.net/forum?id=373rsDQsq4)
