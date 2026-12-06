---
title: "New Hybrid Fine-Tuning Paradigm for LLMs:  Algorithm Design and Convergence Analysis Framework"
title_zh: 大语言模型的新型混合微调范式：算法设计与收敛分析框架
authors: "Shaocong Ma, Peiran Yu, Heng Huang"
date: 2026-01-26
pdf: "https://openreview.net/pdf?id=avgMb57IP5"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 零阶与一阶结合的混合大模型微调及收敛分析
tldr: 全量微调计算昂贵而参数高效微调难以学习新知识，本文提出混合微调范式，对LLM主体参数采用零阶优化、对PEFT模块采用一阶优化进行联合更新。作者构建以混合光滑性条件为核心的理论框架，给出该算法的收敛性分析。该工作为兼顾显存效率与学习能力的LLM微调提供了新的算法设计与理论工具。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 全量微调计算昂贵，参数高效微调又难以有效学习新知识，二者均存在明显局限。
method: 提出联合更新LLM参数与PEFT模块的混合微调算法，结合零阶与一阶优化，并建立混合光滑性理论框架。
result: 在该框架下给出算法的收敛性分析，说明混合零阶与一阶更新可兼顾效率与效果。
conclusion: 为LLM微调提供了融合零阶与一阶优化的新范式及可分析的理论基础。
---

## Abstract
Fine-tuning Large Language Models (LLMs) typically involves either full fine-tuning, which updates all model parameters, or Parameter-Efficient Fine-Tuning (PEFT), which adjusts a small subset of parameters. However, both approaches have inherent limitations: full fine-tuning is computationally expensive, while PEFT often struggles to learn new knowledge and exhibits suboptimal performance.  To overcome these issues, we propose a novel *hybrid fine-tuning* approach that jointly updates both  LLMs and PEFT modules  using a combination of zeroth-order and first-order optimization methods. To analyze our new algorithm, we develop a theoretical framework centered on the concept of *hybrid smoothness condition*, which accounts for the heterogeneous nature of the optimization landscape in joint LLM and PEFT training. We derive a rigorous convergence analysis for the convergence of reshuffling-type SGD algorithm under multiple learning rates and demonstrate its effectiveness through extensive empirical studies across various downstream tasks and model architectures. On the practical side, our results demonstrate consistent performance improvement, making the approach a viable solution for large-scale language model fine-tuning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
零阶与一阶结合的混合大模型微调及收敛分析。

### 2. 核心内容
全量微调计算昂贵而参数高效微调难以学习新知识，本文提出混合微调范式，对LLM主体参数采用零阶优化、对PEFT模块采用一阶优化进行联合更新。作者构建以混合光滑性条件为核心的理论框架，给出该算法的收敛性分析。该工作为兼顾显存效率与学习能力的LLM微调提供了新的算法设计与理论工具。

### 3. 对应检索需求
Comparisons of zeroth order and first order fine tuning under matched memory, computation, or wall clock training budgets。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=avgMb57IP5](https://openreview.net/forum?id=avgMb57IP5)
