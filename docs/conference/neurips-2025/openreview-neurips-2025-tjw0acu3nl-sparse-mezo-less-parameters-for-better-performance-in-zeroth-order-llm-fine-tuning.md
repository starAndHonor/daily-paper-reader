---
title: "Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning"
title_zh: Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能
authors: "Yong Liu, Zirui Zhu, Chaoyu Gong, Minhao Cheng, Cho-Jui Hsieh, Yang You"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/1e5c2efbddc02c1d971e2f19ccdb07d0-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 10.0
evidence: 稀疏MeZO通过稀疏参数子集降低零阶估计误差，实现仅前向的LLM微调
tldr: 零阶优化器MeZO仅需前向传播即可微调大模型，但其零阶梯度存在估计误差，导致收敛变慢与次优解。作者发现该误差在更新大权重时危害更大，据此提出稀疏MeZO，仅对稀疏参数子集施加扰动与更新。实验表明该方法在保持显存优势的同时提升了收敛速度与下游任务性能，为前向式微调提供了更稳健的参数选择策略。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-tjw0acu3nl
canonical_id: "work:e47871eb1f021c115dbf5462"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/1e5c2efbddc02c1d971e2f19ccdb07d0-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/1e5c2efbddc02c1d971e2f19ccdb07d0-Abstract-Conference.html"
conference_acceptance_status: accepted
motivation: 零阶微调虽节省显存，但梯度估计误差会拖慢收敛并导致次优解，且在大权重上危害更大。
method: 提出稀疏MeZO，仅选取稀疏参数子集进行扰动与更新，以降低零阶梯度估计误差。
result: 在多项下游任务上，稀疏MeZO相较原始MeZO收敛更快且性能更优。
conclusion: 稀疏化参数更新是缓解零阶估计误差、提升仅前向微调效果的有效途径。
---

## 摘要
尽管针对特定任务微调大语言模型（LLM）通常能取得显著效果，但由于基于梯度的训练需要反向传播，这会带来内存效率低下的代价。近期提出的内存高效零阶（MeZO）优化器通过仅在训练期间需要前向传播来缓解该问题，因而更加内存友好。然而，与精确梯度相比，基于零阶的梯度通常存在估计误差，这可能显著损害优化过程，导致收敛更慢和次优解。此外，我们发现，当该估计误差被加到较大权重而非较小权重时，其危害更大。基于这一观察，本文提出 Sparse MeZO，一种新颖的内存高效零阶优化方法，仅对精心选取的参数子集应用零阶优化。我们提出一种简单而有效的参数选择方案，使 Sparse-MeZO 取得显著性能提升。此外，我们为稀疏掩码开发了一种内存优化实现，确保该算法仅需推理级内存消耗，从而使 Sparse-MeZO 能够在单张 A100 GPU 上微调 LLaMA-30b。实验结果表明，Sparse-MeZO 在没有任何额外开销的情况下，持续优于 MeZO 的性能和收敛速度。例如，在 RTE 任务上，它相较 MeZO 实现了 9% 的绝对准确率提升和 3.5 倍加速。

## Abstract
While fine-tuning large language models (LLMs) for specific tasks often yields impressive results, it comes at the cost of memory inefficiency due to back-propagation in gradient-based training. Memory-efficient Zeroth-order (MeZO) optimizers, recently proposed to address this issue, only require forward passes during training, making them more memory-friendly. However, compared with exact gradients, ZO-based gradients usually exhibit an estimation error, which can significantly hurt the optimization process, leading to slower convergence and suboptimal solutions. In addition, we find that the estimation error will hurt more when adding to large weights instead of small weights. Based on this observation, this paper introduces Sparse MeZO, a novel memory-efficient zeroth-order optimization approach that applies ZO only to a carefully chosen subset of parameters. We propose a simple yet effective parameter selection scheme that yields significant performance gains with Sparse-MeZO. Additionally, we develop a memory-optimized implementation for sparse masking, ensuring the algorithm requires only inference-level memory consumption, allowing Sparse-MeZO to fine-tune LLaMA-30b on a single A100 GPU. Experimental results illustrate that Sparse-MeZO consistently improves both performance and convergence speed over MeZO without any overhead. For example, it achieves a 9% absolute accuracy improvement and 3.5x speedup over MeZO on the RTE task.

---

## 论文详细总结（自动生成）

# Sparse MeZO 论文结构化总结

## 1. 核心问题与整体含义

- **背景**：大语言模型（LLM）下游微调通常依赖反向传播，需缓存激活与梯度，显存开销远高于推理。参数高效微调（PEFT）虽减少可训练参数，但仍需反向传播，显存约为推理的数倍。
- **MeZO 的贡献与局限**：MeZO 利用零阶（ZO）优化，仅通过前向传播估计梯度，显著降低显存。但其梯度由两次扰动损失差近似，存在估计噪声，导致：
  - 对学习率极其敏感，稍大学习率即可能发散；
  - 在采样 batch 上能降低损失，但在新 batch 上泛化下降；
  - 噪声加到大权重上时危害更明显，而小权重对噪声更鲁棒。
- **核心问题**：能否在保持“仅前向、推理级显存”的前提下，通过只优化对噪声更鲁棒的参数子集，缓解 ZO 梯度估计误差，从而提升收敛速度与下游性能？
- **整体含义**：论文提出 Sparse MeZO（S-MeZO），将 ZO 扰动与更新限制在按权重幅度选取的稀疏子集上，在不增加显存的前提下改善 MeZO 的稳定性、收敛速度与准确率。

## 2. 方法论

### 2.1 核心思想

- 不优化全部参数，而是仅对每层中**幅度较小**的参数施加零阶扰动和更新。
- 动机来自实验观察：ZO 梯度噪声对大幅值权重破坏更大；从准确率下降点继续训练时，仅优化小权重即可恢复并进一步提升。
- 通过稀疏掩码 \(m \in \{0,1\}^d\) 选择参数，稀疏扰动为：
  \[
  \hat z = m \odot z,\quad z \sim \mathcal N(0,I_d)
  \]
- 稀疏 ZO 梯度估计为：
  \[
  \hat g_z(\theta)=\frac{L(\theta+\epsilon \hat z;B)-L(\theta-\epsilon \hat z;B)}{2\epsilon}\hat z
  \]
  实际更新时仅对掩码选中的参数生效。

### 2.2 掩码生成与算法流程

- **阈值设定**：训练前对每层权重按目标稀疏率取百分位阈值 \(h_i\)，例如 80% 稀疏率取每层第 80 百分位；阈值训练前确定并固定。
- **动态掩码**：每次迭代根据当前参数与固定阈值比较生成掩码，避免长期存储与模型同尺寸的掩码。
- **算法流程**（文字版）：
  1. 初始化随机种子，按稀疏率确定每层阈值；
  2. 每步采样 mini-batch 与随机种子；
  3. 根据当前参数和阈值生成掩码 \(m\)；
  4. 扰动参数 \(\theta_t+\epsilon m\odot z\)，计算损失 \(l_+\)；
  5. 再扰动 \(-2\epsilon m\odot z\)，计算损失 \(l_-\)；
  6. 恢复原参数，计算投影梯度 \((l_+-l_-)/(2\epsilon)\)；
  7. 重采样同一噪声，仅对掩码选中参数执行更新：
     \[
     \theta_i \leftarrow \theta_i-\eta_t\cdot \text{proj\_grad}\cdot m_i\cdot z_i
     \]

### 2.3 内存高效实现

- 直接存储稀疏掩码或扰动后参数会增加显存，违背 MeZO 的初衷。
- 论文提出**在前向传播中逐层计算掩码并立即释放**：
  - 第 \(i\) 层输出写为：
    \[
    y^{(i)}=(\theta_t^{(i)}+\epsilon m(\theta_t)z^{(i)})x^{(i)}+b^{(i)}
    \]
  - 计算完该层掩码与输出后释放掩码内存，再处理下一层；
  - 只需保留原始参数 \(\theta_t\)，无需存储完整掩码或两份扰动参数。
- 该实现使 S-MeZO 的显存接近推理级，可在单张 A100 上微调 LLaMA-30b。

### 2.4 理论分析

- 论文给出稀疏 ZO 梯度的无偏性引理、梯度范数上界引理与收敛定理。
- 结论：在 Lipschitz 连续等假设下，稀疏子网络上的梯度范数可在
  \[
  O(\hat d L/\sigma^2)
  \]
  步内达到 \(\sigma^2\) 精度，其中 \(\hat d\) 为掩码选中参数数；稀疏性可带来收敛加速。

## 3. 实验设计

- **主要 benchmark**：SuperGLUE 的 1,000 例少样本设置，包括 SST-2、RTE、BoolQ、WiC、MultiRC、COPA。
- **补充任务**：常识推理 PIQA、SIQA、BoolQ 与数学任务 AQuA。
- **模型**：
  - LLaMA-7b（主实验）；
  - LLaMA2-7b（与更多 ZO 变体对比）；
  - Mistral-7B-v0.1；
  - OPT-13b；
  - LLaMA-30b（可扩展性验证）。
- **对比方法**：
  - Zero-shot、In-Context Learning（ICL）；
  - 全参数微调 FT（Adam）、LoRA；
  - MeZO、MeZO-LoRA、R-MeZO（随机掩码版 MeZO）；
  - LLaMA2-7b 上额外对比 ZO-SGD-Cons、ZO-SGD-Sign、ZO-SGD-Adam、ZO-AdaMU、AdaZeta。
- **消融与分析**：
  - 稀疏率 0.5/0.6/0.7/0.8；
  - 收敛曲线与加速比；
  - 显存占用对比；
  - 随机掩码 vs. 幅度选择掩码；
  - 不同模型规模与任务类型。

## 4. 资源与算力

- 论文明确提到可在**单张 A100 GPU** 上微调 LLaMA-30b，这是其内存优化的核心卖点。
- 显存实验给出 LLaMA-7b、batch size=1 时的占用：全参数微调平均约 128.2 GB，LoRA 约 22.4 GB，MeZO 约 14.6 GB，S-MeZO 原始实现约 28.3 GB，S-MeZO 高效实现约 14.6 GB；MultiRC 上全参数微调达 158.6 GB，而 S-MeZO-EI 为 14.6 GB。
- **未明确说明**：具体 GPU 数量、总训练时长、总算力消耗、能耗等。论文只报告了单卡可行性与显存数据，未给出完整训练成本。

## 5. 实验数量与充分性

- **实验规模**：
  - 主实验覆盖 5 个模型、6 个 SuperGLUE 任务，另加 4 个常识/数学任务；
  - 包含与 Zero-shot、ICL、LoRA、FT、MeZO、R-MeZO 及多种 ZO 变体的对比；
  - 包含稀疏率、收敛速度、显存、模型规模等消融。
- **充分性评价**：
  - **较充分**：多模型、多任务、多基线，且有稀疏率消融和显存实测；主结果使用 3 个随机种子平均，附录表 12 报告了误差棒。
  - **仍有不足**：
    - 任务以分类/选择题为主，数据规模为 1,000 例，未覆盖生成式指令微调、长文本等场景；
    - 主表未全部给出方差，部分结论依赖附录；
    - 与 LoRA、全参数微调仍有明显差距，论文也承认；
    - 稀疏率按任务单独设定，存在调参空间，可能影响公平性；
    - 与更多稀疏 ZO / 剪枝式 ZO 方法的系统对比有限。
- **公平性**：S-MeZO 使用更高学习率搜索范围，作者解释为仅更新子集参数所需；对比基线大多沿用 MeZO 设置，整体较合理，但超参搜索预算是否完全对等未详细说明。

## 6. 主要结论与发现

- S-MeZO 在多个模型和任务上**一致优于 MeZO 与 R-MeZO**，说明按幅度选择小权重比随机稀疏更有效。
- 在 LLaMA-7b + SuperGLUE 上：
  - RTE 从 71.7% 提升到 80.7%，绝对提升约 9%；
  - BoolQ 从 75.9% 提升到 80.9%，提升约 5%；
  - 平均准确率从 76.6% 提升到 80.3%。
- 收敛更快：RTE 上约 3.5 倍加速，BoolQ 约 3 倍加速；达到 70% 准确率所需步数从约 17,500 步降至约 5,000 步。
- 在 LLaMA2-7b、Mistral-7b、OPT-13b、LLaMA-30b 上均观察到稳定提升，并缩小了与一阶微调/LoRA 的差距。
- 显存方面，S-MeZO 高效实现与 MeZO 持平，约为全参数微调的 1/12，验证了“仅推理级显存”的目标。
- 稀疏率在 0.5–0.8 区间均有效，0.8 在多数任务上表现最好。

## 7. 优点

- **动机清晰**：从“ZO 噪声对大小权重影响不同”的实验观察出发，逻辑链完整。
- **方法简单有效**：仅增加一个基于幅度的稀疏掩码，不改变 MeZO 主体框架，易于集成。
- **内存优化实用**：前向传播中逐层计算并释放掩码，避免存储完整掩码或扰动参数，真正保持推理级显存。
- **理论与实验结合**：提供无偏性、梯度界和收敛率分析，并用多模型多任务实验验证。
- **工程价值**：单张 A100 微调 LLaMA-30b，对资源受限场景有实际意义。
- **对比维度较丰富**：包含随机掩码消融，能说明“选小权重”而非“任意稀疏”带来收益。

## 8. 不足与局限

- **与一阶方法仍有差距**：在 SuperGLUE 上仍低于 LoRA 和全参数微调，论文在 Limitation 中也承认。
- **任务覆盖有限**：主要是分类和选择题任务，缺少生成式任务、指令跟随、长上下文等评估；数据规模仅 1,000 例，结论外推需谨慎。
- **稀疏率需按任务调参**：不同任务使用不同稀疏率（如 LLaMA 上 0.70–0.80），实际部署需额外验证。
- **阈值固定策略较粗糙**：训练前按百分位一次性确定阈值，未探索动态阈值或更精细的参数选择准则。
- **理论假设较强**：依赖 Lipschitz 连续、稀疏子网络等假设，且收敛分析主要针对子网络梯度，与实际全模型性能之间的关系仍需更多解释。
- **资源报告不完整**：未给出训练时长、GPU 数量、总算力与能耗，复现成本评估受限。
- **潜在偏差风险**：仅按权重幅度选择“小权重”，可能遗漏某些对任务关键但幅值较大的参数；不同层、不同模块的噪声敏感性未细粒度分析。
- **对比范围可扩展**：与更多稀疏 ZO、剪枝式 ZO、低秩 ZO 方法的系统比较仍不足。

（完）
