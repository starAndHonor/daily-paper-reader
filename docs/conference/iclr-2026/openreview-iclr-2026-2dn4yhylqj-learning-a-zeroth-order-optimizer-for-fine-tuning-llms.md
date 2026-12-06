---
title: Learning a Zeroth-Order Optimizer for Fine-Tuning LLMs
title_zh: 为大型语言模型微调学习零阶优化器
authors: "Kairun Zhang, Haoyu Li, Yanjun Zhao, Yifan Sun, Huan Zhang"
date: 2025-09-01
pdf: "https://openreview.net/pdf?id=2Dn4yHYLQJ"
tags: ["query:zeroth-order"]
score: 10.0
evidence: 为LLM零阶微调自动学习高效随机扰动采样策略
tldr: 零阶优化器可在微调大语言模型时大幅降低显存占用，但现有方法依赖手工设计的静态扰动采样策略，难以适配模型结构。本文提出ZO Fine-tuner，一种学习式零阶优化器，以紧凑且省显存的设计自动学习高效扰动策略，并可在同一基座模型的衍生模型间复用。实验表明学习得到的扰动策略优于静态手工策略。该工作把零阶微调的扰动设计从人工规则推进到可学习范式。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零阶微调省显存，但现有方法依赖手工静态扰动采样，无法适配具体模型结构。
method: 提出ZO Fine-tuner，用紧凑省显存的设计为给定大模型学习扰动策略并可跨衍生模型复用。
result: 学习得到的扰动策略优于手工静态策略，在降低显存的同时提升零阶微调效果。
conclusion: 将零阶微调的扰动采样从人工设计转为可学习范式，提升了适配性与效率。
---

## Abstract
Zeroth-order optimizers have recently emerged as a practical approach for fine-tuning large language models (LLMs), significantly reducing GPU memory consumption compared to traditional first-order methods. Yet, existing zeroth-order methods rely on hand-crafted, static sampling strategies that are not adaptable to model-specific structures. To address this, we propose ZO Fine-tuner, a learning-based zeroth-order optimizer for LLMs that automatically learns efficient perturbation strategies through a compact and memory-efficient design. Crucially, our approach is motivated by the observation that only a small number of foundation models and their derivatives are widely adopted in practice. Therefore, learning the optimizer once for a given LLM and reusing it across diverse downstream tasks is both feasible and highly desirable. Accordingly, ZO Fine-tuner is designed to scale learning to learn (L2L) to the foundation-model era by supporting one-time training per LLM with minimal overhead. Experiments on 4 LLMs and 7 datasets show that ZO Fine-tuner outperforms prior zeroth-order baselines in 82.1\% of task-model combinations, thereby demonstrating strong performance and scalability for efficient LLM fine-tuning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
为LLM零阶微调自动学习高效随机扰动采样策略。

### 2. 核心内容
零阶优化器可在微调大语言模型时大幅降低显存占用，但现有方法依赖手工设计的静态扰动采样策略，难以适配模型结构。本文提出ZO Fine-tuner，一种学习式零阶优化器，以紧凑且省显存的设计自动学习高效扰动策略，并可在同一基座模型的衍生模型间复用。实验表明学习得到的扰动策略优于静态手工策略。该工作把零阶微调的扰动设计从人工规则推进到可学习范式。

### 3. 对应检索需求
Semantic query for random parameter perturbation strategies used to estimate update directions in zeroth-order training.

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=2Dn4yHYLQJ](https://openreview.net/forum?id=2Dn4yHYLQJ)
