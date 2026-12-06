---
title: Fine-tuning Quantized Neural Networks with Zeroth-order Optimization
title_zh: 基于零阶优化的量化神经网络微调
authors: "Sifeng SHANG, JIAYI ZHOU, Chenyu Lin, Minxian Li, Kaiyang Zhou"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=mGeeRFToaW"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 结合量化权重的零阶前向梯度估计实现显存高效微调
tldr: 大模型适配受限于GPU显存，本文在统一框架下同时压缩权重、梯度与优化器状态：用零阶优化通过前向扰动估计梯度方向，从而消除梯度与优化器状态，并将权重从bfloat16量化到int4。针对离散权重与零阶扰动之间的精度差距，作者提出相应处理手段使二者兼容。实验表明该方法在显著降低显存占用的同时保持下游任务微调性能。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 大语言模型规模增长使GPU显存成为下游适配的瓶颈，权重、梯度与优化器状态都占用大量内存。
method: 用零阶优化在前向传播中扰动权重估计梯度方向以消除梯度与优化器状态，并将权重量化为int4。
result: 针对离散权重与零阶扰动的精度差距提出解决方案，在极低显存下完成微调并保持性能。
conclusion: 证明零阶优化与量化结合可将大模型微调的显存需求压到极低水平。
---

## Abstract
As the size of large language models grows exponentially, GPU memory has become a bottleneck for adapting these models to downstream tasks. In this paper, we aim to push the limits of memory-efficient training by minimizing memory usage on model weights, gradients, and optimizer states, within a unified framework. Our idea is to eliminate both gradients and optimizer states using zeroth-order optimization, which approximates gradients by perturbing weights during forward passes to identify gradient directions. To minimize memory usage on weights, we employ model quantization, e.g., converting from bfloat16 to int4. However, directly applying zeroth-order optimization to quantized weights is infeasible due to the precision gap between discrete weights and continuous gradients, which would otherwise require de-quantization and re-quantization. To overcome this challenge, we propose Quantized Zeroth-order Optimization (QZO), a simple yet effective approach that perturbs the continuous quantization scale for gradient estimation and uses a directional derivative clipping method to stabilize training. QZO is orthogonal to both scalar-based and codebook-based post-training quantization methods. Compared to full-parameter fine-tuning in 16 bits, QZO can reduce the total memory cost by more than 18$\times$ for 4-bit LLMs, and enables fine-tuning Llama-2-13B within a single 24GB GPU.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
结合量化权重的零阶前向梯度估计实现显存高效微调。

### 2. 核心内容
大模型适配受限于GPU显存，本文在统一框架下同时压缩权重、梯度与优化器状态：用零阶优化通过前向扰动估计梯度方向，从而消除梯度与优化器状态，并将权重从bfloat16量化到int4。针对离散权重与零阶扰动之间的精度差距，作者提出相应处理手段使二者兼容。实验表明该方法在显著降低显存占用的同时保持下游任务微调性能。

### 3. 对应检索需求
MeZO memory-efficient zeroth-order optimizer for large language model fine-tuning。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=mGeeRFToaW](https://openreview.net/forum?id=mGeeRFToaW)
