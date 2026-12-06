---
title: Arbitrary-Order Block SignSGD for Memory-Efficient LLM Fine-Tuning
title_zh: 用于显存高效大语言模型微调的任意阶分块SignSGD
authors: "Yijie Zhou, Shi Pu"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=NQsdnYkCar"
tags: ["query:zeroth-order"]
score: 5.0
evidence: 分块坐标的显存高效LLM微调，可与零阶优化在同等显存预算下对照
tldr: 针对大模型全参数微调显存与耗时过高的问题，论文提出ABSignSGD，将符号下降与灵活的分块坐标选择结合，实现低显存、低运行时的全参数微调，并给出统一收敛分析及只传符号的多数投票分布式扩展。在Qwen3-8B、Llama3-8B与Qwen3-32B上，方法在数学推理与指令遵循任务中收敛更快、下游性能更优，同时降低显存占用与训练时间。该工作为在同等显存与时间预算下比较一阶与零阶微调提供了有力参照。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 大模型全参数微调显存与运行时开销过大，需要更省资源的训练方式。
method: 提出ABSignSGD，在符号下降框架下引入灵活的分块坐标选择，并扩展出仅聚合符号的分布式多数投票版本。
result: 在Qwen3-8B、Llama3-8B和Qwen3-32B上，方法每轮收敛更快、下游性能更好，且显存与运行时间均下降。
conclusion: 分块符号下降可作为零阶微调之外的低资源替代方案，并为资源预算下的优化器对比提供基线。
---

## Abstract
We propose \textbf{ABSignSGD}, a block‑coordinate variant of sign-based descent with flexible block selection that enables memory‑ and runtime‑efficient full‑parameter fine‑tuning of large language models. We present a unified convergence analysis under mild conditions, covering both the base method and a \textit{majority‑vote} extension for distributed training. The latter improves communication efficiency by aggregating only gradient signs rather than averaging full gradients. Experiments on \textcolor{blue}{Qwen3‑8B, Llama3-8B, and Qwen3-32B}, spanning mathematical reasoning and general instruction‑following tasks, show that ABSignSGD converges faster per iteration and delivers superior downstream performance while reducing both runtime and memory usage compared to existing methods. Ablation studies further indicate that the memoryless sign-based update naturally complements block‑wise updates, explaining the method’s strong empirical performance.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
分块坐标的显存高效LLM微调，可与零阶优化在同等显存预算下对照。

### 2. 核心内容
针对大模型全参数微调显存与耗时过高的问题，论文提出ABSignSGD，将符号下降与灵活的分块坐标选择结合，实现低显存、低运行时的全参数微调，并给出统一收敛分析及只传符号的多数投票分布式扩展。在Qwen3-8B、Llama3-8B与Qwen3-32B上，方法在数学推理与指令遵循任务中收敛更快、下游性能更优，同时降低显存占用与训练时间。该工作为在同等显存与时间预算下比较一阶与零阶微调提供了有力参照。

### 3. 对应检索需求
Papers central to 使用仅前向梯度估计、无需反向传播的大语言模型零阶微调，包括 MeZO 及其扩展，涵盖方差缩减、扰动尺度自适应、查询高效梯度估计、低秩/稀疏/分块/子空间扰动、与 LoRA/适配器等参数高效方法结合，以及零阶与一阶微调在收敛性、任务性能、显存、前向评估次数和训练时间方面的比较。, especially work that connects or combines: gradient-free fine-tuning; variance-reduced zeroth-order optimization; forward-only zeroth-order optimization for fine-tuning large language models without backpropagation; Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.; MeZO memory-efficient zeroth-order optimizer for large language model fine-tuning; Studies that fine tune large language model weights or adapter parameters using only forward passes and parameter perturbations; Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces; Memory efficient fine tuning approaches combining zeroth order perturbations with low rank adaptation or parameter efficient tuning; Comparisons of zeroth order and first order fine tuning under matched memory, computation, or wall clock training budgets.

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=NQsdnYkCar](https://openreview.net/forum?id=NQsdnYkCar)
