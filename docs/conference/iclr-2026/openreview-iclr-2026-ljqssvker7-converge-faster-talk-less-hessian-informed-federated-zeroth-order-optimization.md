---
title: "Converge Faster, Talk Less: Hessian-Informed Federated Zeroth-Order Optimization"
title_zh: 更快收敛，更少通信：基于海森信息的联邦零阶优化
authors: "Zhe Li, Bicheng Ying, Zidong Liu, Chaosheng Dong, Haibo Yang"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=lJqssVKeR7"
tags: ["query:zeroth-order"]
score: 7.0
evidence: 基于海森信息的联邦零阶优化加速大模型微调收敛，同时保持仅标量通信
tldr: 针对联邦零阶优化虽通信高效却忽略曲率信息、导致大语言模型微调收敛偏慢的问题，论文提出 HiSo 方法，利用全局对角海森近似加速零阶更新，同时严格保持仅标量通信而不传输二阶信息。理论分析表明，在非凸目标下该方法可获得与维度无关的加速收敛率。该工作说明曲率信息可在不增加通信负担的情况下提升零阶联邦微调效率。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 联邦零阶优化通信高效，但现有方法忽略曲率信息，限制大语言模型微调的收敛速度。
method: 提出 HiSo，用全局对角海森近似引导零阶更新，同时保持仅标量通信而不传输二阶信息。
result: 理论分析表明，在非凸目标下该方法可获得与维度无关的加速收敛率。
conclusion: 在不增加通信负担的前提下，利用曲率信息提升联邦零阶微调的收敛效率。
---

## Abstract
Zeroth-order (ZO) optimization enables dimension-free communication in federated learning (FL), making it attractive for fine-tuning of large language models (LLMs) due to significant communication savings. However, existing ZO-FL methods largely overlook curvature information, despite its well-established benefits for convergence acceleration. To address this, we propose **HiSo**, a Hessian-informed ZO federated optimization method that accelerates convergence by leveraging global diagonal Hessian approximations, while strictly preserving scalar-only communication **without transmitting any second-order information**. Theoretically, for non-convex functions, we show that HiSo can achieve an accelerated convergence rate that is independent of the Lipschitz constant $L$ and model dimension $d$ under some Hessian approximation assumptions, offering a plausible explanation for the observed phenomenon of ZO convergence being much faster than its worst-case $O(d)$-bound. Empirically, across diverse LLM fine-tuning benchmarks, HiSo delivers a 1$\sim$5× speedup in communication rounds over existing state-of-the-art ZO-FL baselines. This superior convergence not only cuts communication costs but also provides strong empirical evidence that Hessian information acts as an effective accelerator in federated ZO optimization settings.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于海森信息的联邦零阶优化加速大模型微调收敛，同时保持仅标量通信。

### 2. 核心内容
针对联邦零阶优化虽通信高效却忽略曲率信息、导致大语言模型微调收敛偏慢的问题，论文提出 HiSo 方法，利用全局对角海森近似加速零阶更新，同时严格保持仅标量通信而不传输二阶信息。理论分析表明，在非凸目标下该方法可获得与维度无关的加速收敛率。该工作说明曲率信息可在不增加通信负担的情况下提升零阶联邦微调效率。

### 3. 对应检索需求
Zeroth order optimization methods that reduce gradient estimation variance and improve convergence in high dimensional parameter spaces。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=lJqssVKeR7](https://openreview.net/forum?id=lJqssVKeR7)
