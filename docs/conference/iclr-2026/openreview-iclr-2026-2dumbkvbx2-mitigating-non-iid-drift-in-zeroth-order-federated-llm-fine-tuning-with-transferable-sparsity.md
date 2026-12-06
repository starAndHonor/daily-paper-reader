---
title: Mitigating Non-IID Drift in Zeroth-Order Federated LLM Fine-Tuning with Transferable Sparsity
title_zh: 以可迁移稀疏性缓解零阶联邦大模型微调中的非独立同分布漂移
authors: "Yide Ran, Wentao Guo, Jingwei Sun, Yanzhou Pan, Xiaodong Yu, Hao Wang, Jianwen Xie, Yiran Chen, Denghui Zhang, Zhaozhuo Xu"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=2DuMBKVbX2"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 面向联邦大模型微调的稀疏零阶优化，仅用参数扰动与前向估计
tldr: 联邦微调大语言模型面临巨大的显存与通信开销，且客户端数据呈非独立同分布易导致训练漂移。本文提出Meerkat，一种面向联邦大模型微调的稀疏零阶优化方法，将可训练参数限制在一个可迁移的静态极稀疏子集上。理论与实验表明，该设计支持低成本的高频同步，从而有效缓解非独立同分布数据带来的漂移问题。该工作为零阶优化在联邦大模型场景下的通信高效微调提供了可行方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 联邦微调大模型时参数规模庞大带来显存与通信负担，非独立同分布客户端还易产生训练漂移。
method: 提出Meerkat，在可迁移的静态极稀疏参数子集上执行零阶优化，并支持低成本高频同步。
result: 理论与实验显示高频同步可有效缓解非独立同分布漂移，并取得更优的联邦微调性能。
conclusion: 表明稀疏零阶优化结合高频同步可成为通信高效的联邦大模型微调方案。
---

## Abstract
Federated Learning enables collaborative fine-tuning of Large Language Models (LLMs) across decentralized Non-Independent and Identically Distributed (Non-IID) clients, but such models' massive parameter sizes lead to significant memory and communication challenges. This work introduces Meerkat, a sparse zeroth-order optimization (ZO) method designed for federated LLM fine-tuning. By limiting fine-tuning to a transferable, static, extremely sparse subset of parameters, Meerkat achieves remarkable communication efficiency, enabling cost-effective high-frequency synchronization. With theoretical analysis and experiments, we show that this high-frequency communication effectively mitigates Non-IID data challenges and leads to superior performance compared to full-parameter ZO. Furthermore, experimental results show that Meerkat outperforms existing sparsity baselines with better performance at the same communication frequency. To further handle Non-IID drift, Meerkat leverages traceable local updates and forms a virtual path for each client. This virtual path mechanism reveals the GradIP phenomenon: the inner products between LLM pre-training gradients maintained by server and client gradients estimated via ZO converge for extreme Non-IID clients but oscillate for IID ones. This distinct behavior provides a signal for identifying clients with extreme data heterogeneity.
Using this signal, Meerkat-vp is proposed to analyze GradIP trajectories to identify extreme Non-IID clients and applies early stopping to enhance aggregated model quality. Experiments confirm that Meerkat and Meerkat-vp significantly improve the efficiency and effectiveness of ZO federated LLM fine-tuning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向联邦大模型微调的稀疏零阶优化，仅用参数扰动与前向估计。

### 2. 核心内容
联邦微调大语言模型面临巨大的显存与通信开销，且客户端数据呈非独立同分布易导致训练漂移。本文提出Meerkat，一种面向联邦大模型微调的稀疏零阶优化方法，将可训练参数限制在一个可迁移的静态极稀疏子集上。理论与实验表明，该设计支持低成本的高频同步，从而有效缓解非独立同分布数据带来的漂移问题。该工作为零阶优化在联邦大模型场景下的通信高效微调提供了可行方案。

### 3. 对应检索需求
Studies that fine tune large language model weights or adapter parameters using only forward passes and parameter perturbations。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=2DuMBKVbX2](https://openreview.net/forum?id=2DuMBKVbX2)
