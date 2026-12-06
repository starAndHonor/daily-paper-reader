---
title: "MaZO: Masked Zeroth-Order Optimization for Multi-Task Fine-Tuning of Large Language Models"
title_zh: MaZO：面向大语言模型多任务微调的掩码零阶优化
authors: "Zhen Zhang, Yifan Yang, Kai Zhen, Nathan Susanj, Athanasios Mouchtaris, Siegfried Kunzmann, Zheng Zhang"
date: 2025-11-01
pdf: "https://aclanthology.org/2025.emnlp-main.935.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 面向多任务大模型微调的掩码零阶优化，无需反向传播
tldr: 大模型多任务微调显存开销大，而零阶优化虽免去反向传播却面临梯度方差高，且此前多局限于单任务。MaZO针对多任务场景引入掩码机制，以缓解零阶优化中被放大的梯度方差与方向共线性。实验显示其能在资源受限条件下完成多任务微调并改善泛化，把无反向传播的零阶微调拓展到多任务学习。
source: EMNLP-2025-Main
selection_source: topic_research
id: anthology-2025.emnlp-main.935
canonical_id: "work:acb783735415f28bf42be326"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
motivation: 大模型微调显存开销大，零阶优化虽省内存但梯度方差高，且此前多限于单任务。
method: 提出MaZO，在多任务微调中引入掩码机制以缓解零阶优化的梯度方差放大与共线性问题。
result: 实验表明MaZO在资源受限下实现多任务微调，缓解方差并提升泛化。
conclusion: 将零阶优化成功扩展到多任务微调，拓宽了无反向传播微调的适用场景。
---

## 摘要
大语言模型已在多样化任务上展现出卓越能力，但其微调需要大量内存，给资源受限环境带来挑战。零阶（ZO）优化通过消除对反向传播的需求，提供了一种内存高效的替代方案。然而，ZO优化存在梯度方差高的问题，且先前研究主要集中于单任务学习，使其在多任务学习中的应用尚未得到探索。多任务学习对于利用跨任务共享知识以提升泛化能力至关重要，但在ZO设置下引入了独特挑战，如梯度方差放大和共线性。本文提出MaZO，这是首个专为ZO优化下多任务LLM微调设计的框架。MaZO通过两项关键创新在参数层面应对这些挑战：一种权重重要性度量以识别关键参数，以及一种多任务权重更新掩码以选择性更新这些参数，从而降低参数空间的维度并缓解任务冲突。实验表明，MaZO达到当前最优性能，甚至超越为一阶优化设计的多任务学习方法。

## Abstract
Large language models have demonstrated exceptional capabilities across diverse tasks, but their fine-tuning demands significant memory, posing challenges for resource-constrained environments. Zeroth-order (ZO) optimization provides a memory-efficient alternative by eliminating the need for backpropagation. However, ZO optimization suffers from high gradient variance, and prior research has largely focused on single-task learning, leaving its application to multi-task learning unexplored. Multi-task learning is crucial for leveraging shared knowledge across tasks to improve generalization, yet it introduces unique challenges under ZO settings, such as amplified gradient variance and collinearity. In this paper, we present MaZO, the first framework specifically designed for multi-task LLM fine-tuning under ZO optimization. MaZO tackles these challenges at the parameter level through two key innovations: a weight importance metric to identify critical parameters and a multi-task weight update mask to selectively update these parameters, reducing the dimensionality of the parameter space and mitigating task conflicts. Experiments demonstrate that MaZO achieves state-of-the-art performance, surpassing even multi-task learning methods designed for first-order optimization.

---

## 论文详细总结（自动生成）

# MaZO 论文结构化总结

## 1. 核心问题与整体含义

- **研究背景**：大语言模型（LLM）在多任务上表现强，但微调需要保存中间激活和梯度，显存开销大，资源受限设备难以承受；某些硬件还缺乏反向传播/自动微分支持。
- **零阶优化（ZO）的动机**：ZO 仅通过前向传播估计梯度，可将显存降至接近推理水平，MeZO 等已验证其在单任务 LLM 微调中的可行性。
- **核心问题**：ZO 梯度方差随参数维度增加而增大；已有 ZO 研究多聚焦单任务，多任务 ZO 微调尚未被系统探索。
- **多任务 ZO 的特殊挑战**：
  - **梯度共线性**：各任务 ZO 梯度均为同一随机扰动方向 \(z\) 的标量倍数，所有任务梯度张成空间维度为 1，协方差矩阵秩为 1，动态加权只能改变梯度幅度、难以改变方向。
  - **Hessian 有效秩升高**：多任务 Hessian 是各任务 Hessian 的加权和，特征值衰减更慢、有效秩更高，导致 ZO 收敛更慢。
  - 因而普通多任务 ZO 相对零样本提升有限，甚至在某些任务上退化。
- **整体含义**：论文提出 **MaZO**，自称是首个面向 ZO 优化下多任务 LLM 微调的框架，通过在参数层面选择“关键参数”并掩码更新，降低参数维度与梯度方差，同时缓解任务冲突。

## 2. 方法论

### 2.1 核心思想

- 不在 ZO 下做传统的任务动态加权，而是在**参数层面**为不同任务激活不同的关键参数子集。
- 通过“权重重要性评分 + 多任务权重更新掩码”：
  - 降低实际参与 ZO 估计的参数维度，从而降低梯度方差；
  - 让不同任务聚焦各自重要参数，以参数隔离方式缓解任务冲突；
  - 保留模型容量，而不是简单剪枝置零。

### 2.2 权重重要性评分

对每个任务 \(t\)，构造重要性分数：

\[
S_t = S_t^{global} + \alpha S_t^{greedy} + \beta |W|
\]

其中 \(\alpha,\beta\) 为超参数，\(|W|\) 为权重绝对值正则项。

- **Global score（全局分数）**：
  - 受 Optimal Brain Surgeon / 剪枝思想启发，衡量“若冻结参数 \(m\)，在其余参数最优调整下损失的理论最大下降”。
  - 形式为：
    \[
    (S_t^{global})_m =
    \frac{(I_m^\top H_t^{-1} g_t)^2}
    {2((H_t^{-1})_{mm})}
    \]
  - 分数越小，表示该参数越不重要，越适合冻结。
- **Greedy score（贪心分数）**：
  - 衡量单次优化步骤中冻结某参数对损失的即时影响，作为全局分数的实践补充，以应对 ZO 高方差导致模型未必处于最优附近的问题。
  - 由一步梯度更新近似和随机方向期望推导，综合一阶项与 Hessian 相关项；分数越低越适合冻结。
- **行级近似**：
  - 对线性层 \(y=Wx\)，单独看一行 \(w_i\)，输出 \(y_i=w_i x\) 为标量。
  - 对 \(y_i\) 做 Taylor 展开，得到梯度近似 \(\partial L/\partial w_i \propto x\)，Hessian 近似 \(\partial^2 L/\partial w_i^2 \propto xx^\top\)。
  - 因此只需在每一行内比较参数相对重要性，避免计算完整高维 Hessian。

### 2.3 多任务权重更新掩码

- 对每个任务的重要性分数按行归一化：
  \[
  \hat S^t_{ij} =
  \frac{S^t_{ij}-\min(S^t_i)}
  {\max(S^t_i)-\min(S^t_i)}
  \]
- 跨任务聚合：
  \[
  S = \sum_{t=1}^T \hat S^t
  \]
- 给定稀疏率 \(\rho\)，在每一行选择 top \(k=\lceil(1-\rho)N\rceil\) 个参数，构造二值掩码 \(M\)。
- 参数更新：
  \[
  \Delta W_{masked} = \Delta W \odot M
  \]
- 用于 LoRA 时：
  \[
  \Delta W_{masked} = (A\cdot B)\odot M
  \]
- **算法流程**：
  1. 对每个任务收集评估数据；
  2. 计算 global score 与 greedy score，组合并归一化；
  3. 跨任务求和得到总重要性；
  4. 对每个权重矩阵逐行选择 top-k，构造掩码；
  5. 训练时用 ZO 估计梯度，应用掩码后更新参数。

## 3. 实验设计

### 3.1 模型与数据集

- **模型**：
  - LLaMA-2-7B
  - Mistral-7B
  - Qwen2.5-32B
- **任务/数据集**：
  - GLUE / SuperGLUE：SST-2、BoolQ、RTE、WSC、WiC、MultiRC、COPA；
  - NLG：SQuAD 问答；
  - Qwen2.5-32B 额外评估 MMLU（57 个任务、约 14k 测试样本）。
- **数据规模**：除 MMLU 外，每个任务随机采样 500 训练、250 验证、500 测试样本；指标为 accuracy 或 F1，与 MeZO 设置一致。

### 3.2 对比方法

- Zero-shot；
- ICL（上下文学习）；
- STL-ZO：每任务单独训练一个 ZO 模型；
- STL-ZO shared model：在 SST-2 上单任务训练后测试所有任务；
- MTL-ZO：普通多任务 ZO；
- MTL-ZO + LoRA；
- MTL-ZO + MTL-LoRA；
- MTL-ZO + CoBa、FAMO 等一阶多任务方法迁移到 ZO；
- MaZO 全模型版与 MaZO LoRA 版。

### 3.3 Benchmark 与实验类型

- 主表：LLaMA-2-7B、Mistral-7B 多任务性能；Qwen2.5-32B 的 MMLU 性能。
- 收敛实验：MTL-ZO 与 MaZO 的评估损失曲线。
- 效率实验：显存、重要性搜索时间、训练时间。
- 重要性指标消融：No Mask、Random、Magnitude、Wanda、MaZO。
- 超参数消融：\(\alpha\)、\(\beta\)、稀疏率 \(\rho\)、LoRA rank。
- 理论验证：单任务与多任务 Hessian 特征值分布对比。

## 4. 资源与算力

- 论文**未明确说明 GPU 型号、GPU 数量**。
- 表 4 报告了显存与训练时长：
  - MTL-ZO：约 29.0 GB 显存，训练约 14.3 小时；
  - MaZO：约 33.3 GB，搜索约 42 分钟，训练约 16.6 小时；
  - MTL-ZO LoRA：约 31.2 GB，训练约 13.7 小时；
  - MaZO LoRA：约 33.9 GB，搜索约 8.5 分钟，训练约 14.1 小时。
- 附录给出训练配置：全模型学习率 1e-7、LoRA 学习率 3e-4、batch size 8、30,000 步、SGD、全模型稀疏率 0.9、LoRA 稀疏率 0.8、LoRA rank 16。
- 表 4 注释又提到 batch size 16、最大 token 长度 600，与附录配置存在表述差异。
- 结论：只能确认显存约 29–34 GB、训练约 14–17 小时、搜索数分钟到 40 余分钟；**无法确认具体硬件规模**。

## 5. 实验数量与充分性

- **实验组数较多**：
  - 3 个模型上的主实验；
  - 8 个 NLU/NLG 任务 + MMLU 57 任务；
  - 与 zero-shot、ICL、STL-ZO、MTL-ZO、LoRA、MTL-LoRA、CoBa、FAMO 等多类基线比较；
  - 权重指标消融 5 种设置；
  - \(\alpha,\beta\)、稀疏率、LoRA rank 的超参消融；
  - 收敛曲线、显存/时间效率分析、Hessian 特征值分析。
- **充分性**：
  - 覆盖 7B 与 32B 模型、分类/多项选择/生成/MMLU，实验面较广；
  - 消融较系统，能支撑“掩码选择关键参数有效”的结论；
  - 与 FO 多任务方法在 ZO 设置下对比，说明其迁移失效。
- **客观性与公平性需谨慎之处**：
  - 每任务仅 500 个训练样本，规模较小；
  - 未报告随机种子、多次运行方差或显著性检验；
  - Mistral-7B 实验排除了 FO MTL 方法，理由是提升不显著，比较覆盖不完整；
  - Qwen2.5-32B 仅报告 MMLU，且表 3 中出现重复的“MTL-ZO”“MTL-ZO LoRA”标签，疑似排版/标签笔误，影响结果解读；
  - 表 4 与附录的训练 batch 配置不一致；
  - 未给出硬件型号和数量，复现算力条件不完整。

## 6. 主要结论与发现

- 普通多任务 ZO 相对零样本提升有限，甚至在某些任务上退化；单任务共享模型也难以泛化到多任务。
- 为 FO 设计的多任务方法（CoBa、FAMO、MTL-LoRA）在 ZO 下效果有限，原因是 ZO 梯度共线性使这些方法主要只能调整梯度幅度，难以调整方向。
- MaZO 在 LLaMA-2-7B 和 Mistral-7B 上取得最佳平均性能：
  - LLaMA-2-7B：MaZO LoRA 平均 71.3，高于 MTL-ZO LoRA 的 68.9；
  - Mistral-7B：MaZO LoRA 平均 70.8，高于 MTL-ZO LoRA 的 68.7；
  - Qwen2.5-32B 上，正文称 MaZO 类方法持续优于零样本和普通多任务 ZO。
- MaZO 收敛更快、评估损失更低；显存仅比基线增加约 10%，搜索时间相对训练时间可忽略。
- 权重指标消融中，MaZO 的动态重要性评分优于 Random、Magnitude、Wanda 等静态指标。
- 多任务 Hessian 特征值衰减慢于单任务，验证了多任务 ZO 有效秩更高、收敛更困难的分析。

## 7. 优点

- **问题定位清晰**：系统指出 ZO 多任务中的梯度共线性和 Hessian 有效秩升高问题，并用公式与特征值实验支撑。
- **参数级冲突缓解思路新颖**：不依赖 ZO 下失效的动态任务加权，而是通过参数子集激活实现任务隔离与容量分配。
- **方法组合合理**：global score 提供理论重要性，greedy score 补充单步训练动态，行级近似显著降低 Hessian 计算成本。
- **与 LoRA 兼容**：可直接作用于 LoRA 的 \(A\cdot B\) 更新，适合参数高效微调。
- **实验覆盖较广**：跨 7B/32B 模型、多类 NLU/NLG/MMLU 任务，并与多种 ZO/FO 基线比较。
- **效率分析较务实**：报告显存、搜索时间、训练时间，指出额外开销有限。

## 8. 不足与局限

- **缺少 MaZO 专用理论收敛分析**：作者承认未提供针对 MaZO 的收敛证明，仅引用 Sparse MeZO 的一般掩码分析。
- **依赖梯度/Hessian 近似质量**：行级近似虽降低成本，但限制为行内比较，可能遗漏跨行重要性；近似误差会影响掩码质量。
- **额外计算与存储开销**：需计算重要性分数并存储掩码，显存约增加 10%，任务多时搜索成本会上升。
- **实验规模与统计严谨性不足**：每任务仅 500 训练样本；未报告多次运行方差、置信区间或显著性检验。
- **部分实验覆盖不均衡**：Mistral 排除 FO MTL 基线；Qwen 仅评估 MMLU；表 3 标签重复/疑似笔误，影响可读性与可信度。
- **复现信息不完整**：未说明 GPU 型号与数量；表 4 与附录的 batch size 等配置存在不一致。
- **应用限制**：需要每任务评估数据来估计重要性；对任务数量、任务冲突程度、稀疏率和 LoRA rank 等超参较敏感；尚未讨论隐私、安全或更广泛部署风险。

（完）
