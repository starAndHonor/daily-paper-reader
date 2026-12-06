---
title: Towards Efficient Low-Order Hybrid Optimizer for Language Model Fine-Tuning
title_zh: 面向语言模型微调的高效低阶混合优化器
authors: "Minping Chen, You-Liang Huang, Zeyi Wen"
date: 2025-04-11
pdf: "https://ojs.aaai.org/index.php/AAAI/article/download/34530/36685"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 融合零阶与一阶优化器进行大模型微调并比较相对 MeZO 的显存与精度权衡
tldr: 大语言模型微调中，一阶优化器精度高但显存开销大，而内存高效的零阶优化器 MeZO 存在精度下降和收敛较慢的问题。本文提出低阶混合优化器 LoHO，在层间与层内融合零阶和一阶优化，在给定显存预算下提升 MeZO 的精度。实验表明该混合策略能缓解零阶微调的精度损失并保持内存优势，为预算受限的大模型微调提供了折中方案。
source: AAAI-2025-Accepted
selection_source: topic_research
id: aaai-2025-34530
canonical_id: "work:e317e6cd6f8d1c245857b4b0"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
motivation: 一阶微调显存开销高，而 MeZO 零阶微调精度下降且收敛慢。
method: 提出 LoHO，在层间和层内混合使用零阶与一阶优化器进行语言模型微调。
result: 实验显示其在控制显存预算的同时提升 MeZO 精度并改善收敛。
conclusion: 表明零阶与一阶混合可在内存和精度之间取得更优平衡。
---

## 摘要
随着语言模型规模显著增长，对模型进行微调变得更具挑战性：使用一阶优化器（如SGD和Adam）进行微调需要较高的内存消耗，而使用内存高效的零阶优化器（MeZO）进行微调则会出现明显的精度下降和较慢的收敛速度。在本工作中，我们提出了一种低阶混合优化器（LoHO），它将零阶（ZO）和一阶（FO）优化器融合用于微调。LoHO具备层间混合优化和层内混合优化能力，在将内存使用控制在预算范围内的同时提升MeZO的精度。层间混合优化在深层使用FO优化器、在浅层使用ZO优化器，从而避免不必要的梯度传播以提高内存效率。层内混合优化通过ZO优化器更新一层中一部分参数，其余参数由FO优化器更新，利用梯度稀疏性实现高效执行。我们在不同预训练骨干模型（即RoBERTa-large、OPT-13B和OPT-30B）上的常见数据集实验结果证明，LoHO能够显著提升MeZO的预测精度和收敛速度，同时控制微调过程中的内存占用。此外，LoHO能够以显著更少的内存资源达到与一阶微调相当的性能。

## Abstract
As the size of language models notably grows, fine-tuning the models becomes more challenging: fine-tuning with first-order optimizers (e.g., SGD and Adam) requires high memory consumption, while fine-tuning with a memory-efficient zeroth-order optimizer (MeZO) has a significant accuracy drop and slower convergence rate. In this work, we propose a Low order Hybrid Optimizer (LoHO) which merges zeroth-order (ZO) and first-order (FO) optimizers for fine-tuning. LoHO is empowered with inter-layer hybrid optimization and intra-layer hybrid optimization, which boosts the accuracy of MeZO while keeping memory usage within a budget. The inter-layer hybrid optimization exploits the FO optimizer in deep layers and the ZO optimizer in shallow ones, therefore avoiding unnecessary gradient propagation to improve memory efficiency. The intra-layer hybrid optimization updates a proportion of parameters in a layer by the ZO optimizer, and the rest by the FO optimizer, taking advantage of gradient sparsity for high efficiency implementation. Our experimental results across common datasets on different pre-trained backbones (i.e., RoBERTa-large, OPT-13B and OPT-30B) demonstrate that LoHO can significantly improve the predictive accuracy and convergence rate of MeZO, while controlling the memory footprint during fine-tuning. Moreover, LoHO can achieve comparable performance with first-order fine-tuning using substantially fewer memory resources.

---

## 论文详细总结（自动生成）

# 论文总结：Towards Efficient Low-Order Hybrid Optimizer for Language Model Fine-Tuning

## 1. 核心问题与整体含义

- **研究背景**：语言模型规模增长后，微调成本成为瓶颈。使用一阶（FO）优化器（如 SGD、Adam/AdamW）全量微调需要存储梯度、优化器状态和大量激活值，显存开销很高；论文引用 MeZO 的观察指出，OPT-13B 用 Adam 全量微调所需显存约为推理的 12 倍。
- **现有折中方案的矛盾**：
  - 上下文学习（ICL）只做前向推理，但受上下文长度限制，精度通常明显低于微调。
  - 参数高效微调（PEFT，如 LoRA、Prefix-Tuning）只更新少量参数，但仍需存储较多激活值。
  - MeZO 使用零阶（ZO）优化器，仅需两次前向即可估计梯度，显存接近推理；但相比一阶全量微调存在明显精度下降和收敛慢的问题。
- **核心洞察**：MeZO 只占用与推理相近的显存，实际单卡运行时往往有大量“闲置”显存被浪费。例如论文观察到 A800 上微调 OPT-13B 时 MeZO 仍有超过 10GB 空闲显存。因此可以把这部分预算用于少量一阶优化，以提升精度和收敛速度。
- **整体含义**：论文提出 **LoHO（Low-order Hybrid Optimizer）**，在显存预算内融合零阶与一阶优化器，目标是在保持内存可控的同时显著改善 MeZO 的预测精度与收敛效率，并在部分场景接近一阶全量微调性能。

## 2. 方法论

### 2.1 核心思想

- 将 ZO 优化器与 FO 优化器结合，形成“低阶混合优化器”（论文将 ZO 与 FO 统称为低阶优化器，以区别于二阶等高阶方法）。
- 提供两种混合粒度：
  - **层间混合优化（inter-layer）**：不同 Transformer 层分别由 ZO 或 FO 优化。
  - **层内混合优化（intra-layer）**：同一层内一部分参数由 FO 更新，其余由 ZO 更新。
- 通过设置 FO 层数或 FO 参数比例，使用户能够在给定显存预算内尽量用满显存，以换取更高精度。

### 2.2 MeZO 基础与 SPSA 梯度估计

- MeZO 使用 SPSA 型零阶梯度估计：对参数加入随机扰动 \(z\sim\mathcal{N}(0,I)\)，用两次前向损失差估计梯度：
  - \(\hat{\nabla}L(\theta;\mathcal{B}) = \frac{L(\theta+\epsilon z;\mathcal{B})-L(\theta-\epsilon z;\mathcal{B})}{2\epsilon}z \approx zz^T\nabla L(\theta;\mathcal{B})\)。
- 该估计只需两次前向，不需要反向传播；MeZO 通过原地操作和保存随机数种子重采样 \(z\)，使显存接近推理。

### 2.3 层间混合优化

- 采用 **Z+F 方案**：浅层使用 ZO 优化，深层使用 FO 优化。
- 选择 Z+F 而非 F+Z 或 F+Z+F 的原因：FO 层需要反向传播并缓存激活值；将 FO 放在深层、ZO 放在浅层，可避免浅层反向传播，减少需要缓存的激活，从而更省显存。
- 流程：深层执行反向传播获得 FO 梯度；浅层执行两次前向估计 ZO 梯度；两部分参数分别更新。论文以 MeZO 与 SGD/Adam 组合验证该策略。

### 2.4 层内混合优化

- 对每个权重矩阵，随机选择一定比例参数由 FO 更新，其余由 ZO 更新。
- 实现难点：若按普通训练实现，仍会为整个权重矩阵计算梯度，显存会接近全量微调。
- 论文采用稀疏训练实现：
  - 对稠密预训练权重 \(W_i\)，引入稀疏可训练矩阵 \(\Delta_i\)，前向为 \(O=X(W_i+\Delta_i)\)。
  - 反向传播中，\(\frac{\partial L}{\partial X}=\frac{\partial L}{\partial O}(W_i+\Delta_i)^T\)，\(\frac{\partial L}{\partial \Delta_i}=X^T\frac{\partial L}{\partial O}\)。
  - 使用 SDDMM 核只计算稀疏位置梯度，使 FO 梯度保持稀疏存储；ZO 只估计属于 ZO 参数子集的梯度。
- 通过调节 FO 参数比例控制显存与性能的权衡。

### 2.5 定制化学习率

- 论文观察到 ZO 估计梯度的 Frobenius 范数显著大于 FO 反向传播梯度，原因包括：
  - FO 梯度经链式法则从深层到浅层可能逐步缩小；
  - ZO 各层估计相对独立，尺度较一致；
  - SPSA 中扰动尺度 \(\epsilon\) 通常很小（如 0.01/0.001），使估计梯度范数偏大。
- 因此不能简单对 ZO 与 FO 使用相同学习率；论文将 ZO 学习率设置为比 FO 低若干数量级，以平衡两类优化器的参数更新幅度，并加速整体收敛。该策略适用于层间与层内混合。

## 3. 实验设计

### 3.1 模型与数据集

- **预训练骨干**：RoBERTa-large、OPT-13B、OPT-30B。
- **RoBERTa-large 数据集**：SST-2、RTE、MNLI、SNLI；遵循 MeZO 设置，每类使用 512 个训练和验证样本。
- **OPT 数据集**：RTE、BoolQ、CB、MultiRC、WIC；每个数据集随机采样 1000 训练、500 验证、1000 测试，与 MeZO 设置一致。
- **OPT-30B 数据集**：RTE、BoolQ、WIC。

### 3.2 Benchmark 与对比方法

- 主要 benchmark 是 MeZO 系列零阶微调，同时以零样本、ICL 和一阶全量微调作为参照。
- 对比方法包括：
  - Zero-shot、ICL；
  - MeZO、MeZO-Adam；
  - **LoHO-SGD_inter**、**LoHO-Adam_inter**、**LoHO-Adam_intra**；
  - 与一阶全量微调比较：Full FT (SGD)、Full FT (Adam)。
- 消融与分析：
  - 层间消融：FT-PT-SGD、FT-PT-Adam（冻结 ZO 层，仅训练 FO 层）、LoHO 使用相同学习率（elr）等；
  - 层内参数选择策略：随机、absolute-min、absolute-max；
  - FO 层数与位置：LoHO-Adam_last n 与 LoHO-Adam_first n；
  - FO 参数比例；
  - 峰值显存 profiling；
  - 收敛速度：loss vs. training step、loss vs. training time。
- 评价指标：预测准确率、收敛损失/时间、峰值 GPU 显存；部分主结果报告标准差并做双尾 t 检验。

## 4. 资源与算力

- 论文明确提到的硬件包括：
  - RoBERTa-large 实验：单张 **RTX 4090（24GB）**；
  - OPT-13B 与 OPT-30B 实验：单张 **A800（80GB）**；
  - Full FT (Adam) 在 OPT-13B、MultiRC 上需要 **4×A800**，batch size 为 1；
  - LoHO 在 OPT-13B 上可用单张 A800、batch size 16；
  - Full FT 在 RoBERTa RTE 上使用 A800，显存约 43.1/45.8GB。
- **未明确说明**：总训练时长、总 GPU 小时、能耗、完整超参数搜索成本等。论文图 5 给出了时间轴上的收敛曲线，但没有汇总总算力消耗。

## 5. 实验数量与充分性

- **实验规模大致包括**：
  - 3 个骨干模型上的主实验：RoBERTa-large 4 个数据集、OPT-13B 5 个数据集、OPT-30B 3 个数据集；
  - 多类对比方法：Zero-shot、ICL、MeZO、MeZO-Adam、LoHO 三种变体；
  - 与 Full FT 的性能和显存比较；
  - 层间/层内消融、FO 层数与位置分析、FO 参数比例分析、显存 profiling、收敛速度分析。
- **充分性**：
  - 覆盖中等规模 RoBERTa 与 13B/30B 大模型，跨多个 NLU 数据集，包含消融和显存分析，整体较充分；
  - 主结果部分报告标准差和统计显著性，增强可信度；
  - 对层间与层内两种混合方式均做了验证。
- **公平性与客观性**：
  - 数据集采样和训练设置尽量遵循 MeZO，便于与 MeZO 直接比较；
  - 但 LoHO 的核心目标是“用满预算换性能”，因此与 MeZO 比较时 LoHO 使用了更多显存，并非等显存比较；与 Full FT 比较时 LoHO 显存更少，也不是等资源比较；
  - 未直接对比 LoRA/PEFT、Sparse MeZO、ZO-AdaMU、HiZOO 等强相关方法；
  - OPT-30B 因单卡预算限制只能使用较少 FO 层，结果受预算约束明显；
  - 正文对超参数搜索、随机种子数量和附录细节的呈现有限。

## 6. 主要结论与发现

- LoHO 显著优于 MeZO：
  - RoBERTa-large 平均准确率：LoHO-SGD_inter 85.2%、LoHO-Adam_inter 86.7%、LoHO-Adam_intra 86.3%，高于 MeZO 83.3% 和 MeZO-Adam 84.4%；
  - OPT-13B 平均准确率：LoHO 三种变体为 67.5%/68.9%/68.6%，高于 MeZO 64.6%；
  - OPT-30B 平均准确率：LoHO 为 65.7%/66.8%/66.7%，高于 MeZO 63.3%。
- **LoHO-Adam_inter 通常最佳**，说明动量信息有助于提升混合优化效果。
- 与一阶全量微调相比：
  - RoBERTa-large 上 LoHO-Adam_inter 平均 86.7%，接近 Full FT (Adam) 的 87.2%，但显存减少超过 50%；
  - OPT-13B 上 LoHO 可用单张 A800、batch 16，而 Full FT (Adam) 需 4×A800、batch 1；
  - 在短序列任务（如 RTE）上 LoHO 甚至可超过 Full FT (Adam)，但在长序列任务（如 MultiRC）上因可用 FO 层数少而低于 Full FT。
- 收敛速度：LoHO-SGD_inter 比 MeZO 收敛更快；虽然每步需三次前向和一次反向，但总训练步数和总时间可少于 MeZO；LoHO-Adam_inter 又比 LoHO-SGD_inter 收敛更快。
- 消融发现：
  - 混合优化优于仅使用单一优化器的对应变体；
  - ZO 与 FO 使用相同学习率效果不佳，说明定制学习率必要；
  - FO 层放在深层优于放在浅层；增加 FO 层数或 FO 参数比例通常提升性能；
  - 层内随机选择与 absolute-min/absolute-max 策略性能相当，故采用简单随机选择；
  - 60% FO 参数比例可接近 100% FO 参数比例的性能，体现显存—性能权衡。

## 7. 优点

- **问题切入实用**：利用 MeZO 运行时闲置显存换取精度，符合单卡微调的实际部署需求。
- **混合粒度灵活**：层间混合与层内混合提供两种预算控制方式，可按 FO 层数或参数比例调节显存。
- **内存设计有针对性**：层间采用 Z+F，避免浅层反向传播和激活缓存；层内采用稀疏训练与 SDDMM，避免为全部参数计算和存储梯度。
- **学习率定制有观察依据**：基于 ZO/FO 梯度 Frobenius 范数差异设置不同学习率，缓解两类优化器更新幅度不匹配。
- **实验覆盖较广**：跨 RoBERTa-large、OPT-13B、OPT-30B 和多个 NLU 数据集，包含显存 profiling、收敛曲线、消融和统计检验。
- **结果有吸引力**：在显著少于 Full FT 显存的条件下接近其精度，并稳定优于 MeZO。

## 8. 不足与局限

- **任务覆盖偏窄**：实验集中在 NLU/分类任务，未验证生成式指令微调、对话、多模态等更广泛场景；数据集规模也较小（每类数百或一千训练样本）。
- **基线覆盖不足**：未直接与 LoRA 等 PEFT、Sparse MeZO、ZO-AdaMU、HiZOO 等改进型 ZO 方法比较，难以判断相对最新方法的优势。
- **理论分析缺失**：论文主要是经验性方法，未给出混合优化的收敛性、泛化误差或显存—精度权衡的理论保证。
- **超参数与预算依赖**：FO 层数、FO 参数比例、学习率缩放需根据序列长度、硬件显存和任务调节；层内随机选择较简单，未探索更优的参数选择策略。
- **比较并非等资源**：与 MeZO 比时 LoHO 使用更多显存，与 Full FT 比时 LoHO 使用更少显存；这符合其“预算内换性能”的定位，但削弱了“同等资源下绝对更优”的结论强度。
- **大模型结果受预算限制**：OPT-30B 只能使用少量 FO 层，部分任务精度仍低于 Full FT；长序列任务中 LoHO 与 Full FT 仍有差距。
- **算力与训练成本报告不完整**：未汇总总 GPU 小时、能耗、超参数搜索成本；随机种子、方差和附录设置未在正文充分展开。

（完）
