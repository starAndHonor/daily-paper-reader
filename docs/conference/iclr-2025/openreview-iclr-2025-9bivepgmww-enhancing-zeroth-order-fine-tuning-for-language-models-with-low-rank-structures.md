---
title: Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures
title_zh: 利用低秩结构增强语言模型的零阶微调
authors: "Yiming Chen, Yuan Zhang, Liyuan Cao, Kun Yuan, Zaiwen Wen"
date: 2025-01-22
pdf: "https://proceedings.iclr.cc/paper_files/paper/2025/file/9ccc9d814d3dee4750debaf23061e733-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 低秩零阶梯度估计用于免激活存储的大模型微调
tldr: 一阶微调需存储激活值，在长上下文场景显存开销巨大，而现有零阶方法虽免除激活存储却难以捕捉大模型微调中常见的低秩梯度结构。论文提出低秩零阶梯度估计方法，用有限差分逼近梯度并显式引入低秩结构。实验表明该方法在保持无激活存储的同时提升了零阶微调的下游性能。该工作说明将低秩结构引入零阶估计可有效缩小与一阶微调的差距。
source: ICLR-2025-Accepted
selection_source: topic_research
id: openreview-iclr-2025-9bivepgmww
canonical_id: "work:ba3a30c18f7447c4d63407dc"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://proceedings.iclr.cc/paper_files/paper/2025/file/9ccc9d814d3dee4750debaf23061e733-Paper-Conference.pdf"
official_link: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/9ccc9d814d3dee4750debaf23061e733-Abstract-Conference.html"
conference_acceptance_status: accepted
motivation: 一阶微调需存储激活值，长上下文时显存开销大，而现有零阶方法难以捕捉低秩梯度结构。
method: 提出低秩零阶梯度估计方法，用有限差分逼近梯度并引入低秩结构约束。
result: 在保持无激活存储的同时提升了零阶微调的下游任务性能。
conclusion: 表明将低秩结构引入零阶估计可有效缩小与一阶微调的差距。
---

## 摘要
参数高效微调（PEFT）在将大语言模型（LLMs）适配到下游应用时显著降低了内存开销。然而，传统一阶（FO）微调算法由于在梯度计算过程中需要为反向传播存储激活值，会带来大量内存开销，尤其是在长上下文微调任务中。零阶（ZO）算法通过使用函数值的有限差分来近似梯度，从而无需存储激活值，提供了一种有前景的替代方案。然而，现有 ZO 方法难以捕捉 LLM 微调中常见的低秩梯度结构，导致性能欠佳。本文提出一种低秩 ZO 梯度估计器，并引入一种新颖的低秩 ZO 算法（LOZO），能够有效捕捉 LLM 中的这种结构。我们通过将 LOZO 视为子空间优化方法，为其提供了收敛性保证。此外，其低秩特性使 LOZO 能够与动量技术结合，同时产生可忽略的额外内存开销。在不同模型规模和下游任务上的大量实验表明，LOZO 及其基于动量的变体优于现有 ZO 方法，并接近 FO 算法的性能。

## Abstract
Parameter-efficient fine-tuning (PEFT) significantly reduces memory costs when adapting large language models (LLMs) for downstream applications. However, traditional first-order (FO) fine-tuning algorithms incur substantial memory overhead due to the need to store activation values for back-propagation during gradient computation, particularly in long-context fine-tuning tasks. Zeroth-order (ZO) algorithms offer a promising alternative by approximating gradients using finite differences of function values, thus eliminating the need for activation storage. Nevertheless, existing ZO methods struggle to capture the low-rank gradient structure common in LLM fine-tuning, leading to suboptimal performance. This paper proposes a low-rank ZO gradient estimator and introduces a novel **lo**w-rank **ZO** algorithm (LOZO) that effectively captures this structure in LLMs. We provide convergence guarantees for LOZO by framing it as a subspace optimization method. Additionally, its low-rank nature enables LOZO to integrate with momentum techniques while incurring negligible extra memory costs. Extensive experiments across various model sizes and downstream tasks demonstrate that LOZO and its momentum-based variant outperform existing ZO methods and closely approach the performance of FO algorithms.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：大语言模型（LLM）下游适配通常采用微调。参数高效微调（PEFT）虽减少可训练参数，但一阶（FO）方法如 SGD/Adam 仍需为反向传播存储激活值，长上下文场景下显存开销尤其突出。
- **零阶优化的吸引力**：零阶（ZO）方法仅通过函数值有限差分近似梯度，无需反向传播和激活存储，可显著节省显存。代表工作 MeZO 将 ZO-SGD 做成内存高效版本。
- **核心矛盾**：LLM 微调中的真实一阶梯度通常具有明显低秩结构，但现有 ZO 梯度估计（如 RGE/MeZO）使用近乎满秩的随机扰动矩阵，估计出的梯度也近似满秩，难以匹配真实梯度结构，导致 ZO 与 FO 之间存在性能差距。
- **动量的额外问题**：若直接对满秩 ZO 梯度使用动量，动量变量也满秩，需存储与模型同规模的状态，抵消 ZO 的显存优势。
- **论文目标**：设计一种保持低秩结构的 ZO 梯度估计与优化算法，在维持 MeZO 级显存开销的同时提升微调性能，并让动量技术以可忽略的额外内存代价可用。

## 2. 方法论

### 2.1 核心思想

- 提出**低秩矩阵级零阶梯度估计器（LGE）**：用低秩扰动矩阵 \(U_\ell V_\ell^\top\) 替代满秩随机扰动，使估计梯度天然具有秩不超过 \(r_\ell\) 的低秩结构。
- 提出 **LOZO（Low-rank ZO-SGD）**：在 LGE 基础上进行 ZO-SGD 更新，并通过“惰性采样”让模型在较长时间内于同一低秩子空间中更新。
- 提出 **LOZO-M**：利用低秩结构，仅累积低维中间量而非完整动量矩阵，从而以极小额外内存实现动量。

### 2.2 关键技术细节

- **LGE 梯度估计**：对第 \(\ell\) 层权重 \(X_\ell\in\mathbb{R}^{m_\ell\times n_\ell}\)，采样 \(U_\ell\in\mathbb{R}^{m_\ell\times r_\ell}\)、\(V_\ell\in\mathbb{R}^{n_\ell\times r_\ell}\)，其中 \(r_\ell\ll\min(m_\ell,n_\ell)\)。通过计算 \(F(X+\epsilon UV^\top)-F(X-\epsilon UV^\top)\) 的有限差分，再乘以 \(UV^\top/r\) 得到估计：
  \[
  \hat{\nabla}_{X_\ell}F(X;\xi)
  =\frac{F(X+\epsilon UV^\top;\xi)-F(X-\epsilon UV^\top;\xi)}{2\epsilon}\cdot\frac{U_\ell V_\ell^\top}{r_\ell}.
  \]
  该估计矩阵秩至多为 \(r_\ell\)；论文证明当 \(\epsilon\to0\) 时其为无偏估计。
- **惰性采样策略**：每步采样 \(U_t\)，但 \(V^{(k)}\) 每隔 \(\nu\) 步才重采样。在 \(t\in\{k\nu,\dots,(k+1)\nu-1\}\) 内固定 \(V^{(k)}\)，使连续 \(\nu\) 步的梯度累积仍位于同一低秩子空间，避免每步子空间剧烈切换。
- **LOZO 更新**：
  \[
  X_{t+1}=X_t-\alpha\,\mathrm{LGE}(X_t,U_t,V^{(k)},r,\epsilon,\xi_t).
  \]
  实现时逐层施加扰动和更新，无需存储完整梯度矩阵；可只保存随机种子以进一步省内存。
- **子空间优化解释**：论文证明 LOZO 等价于在由 \(V^{(k)}\) 张成的低秩子空间内，用标准 ZO-SGD 求解子问题若干步，再更新外层变量。基于此给出收敛率，形式大致为
  \[
  \frac1K\sum_{k=0}^{K-1}\mathbb E\|\nabla f(X_{k\nu})\|^2
  \le O\left(\sqrt{\frac{\Delta_0 L\tilde d\sigma^2}{T}}+\frac{\Delta_0 Ld\nu}{T}\right),
  \]
  其中 \(\tilde d=\sum_\ell m_\ell n_\ell^2/r_\ell\)，\(d=\sum_\ell m_\ell n_\ell\)。
- **LOZO-M 动量**：由于 \(V^{(k)}\) 在 \(\nu\) 步内固定，只需累积 \(c_tU_t\) 而非完整梯度 \(c_tU_t(V^{(k)}/r)^\top\)。动量更新为
  \[
  N_t=\beta N_{t-1}+(1-\beta)c_tU_t,\quad
  X_{t+1}=X_t-\alpha N_t(V^{(k)}/r)^\top.
  \]
  当 \(V\) 重采样时，将旧动量投影到新子空间，避免动量表示不一致。额外内存仅与低秩因子 \(N_t\) 有关，远小于满秩动量。

## 3. 实验设计

- **模型与任务覆盖**：
  - **RoBERTa-large（350M）**：SST-2、SST-5、SNLI、MNLI、RTE、TREC；设置 \(k=16\) 与 \(k=512\) 两种少样本规模。
  - **OPT 系列（13B、30B、66B）**：SST-2、RTE、CB、BoolQ、WSC、WiC、MultiRC、COPA、ReCoRD、SQuAD、DROP 等，涵盖分类、多项选择、生成/阅读理解。
  - **LLaMA 系列（7B、13B、70B）**：SST-2、WiC、COPA、SQuAD、WinoGrande 等。
  - **消融实验**：在 OPT-1.3B 上考察秩 \(r\) 与惰性采样间隔 \(\nu\) 对 SST-2、COPA、RTE 的影响。
- **对比基线**：
  - 零样本（Zero-shot）、上下文学习（ICL）；
  - MeZO、MeZO-LoRA；
  - 动量/自适应变体：MeZO-M、MeZO-Adam；
  - 一阶方法：全参数微调 FT（Adam）、FT-LoRA。
- **评价指标**：主要使用下游任务准确率；同时报告训练损失收敛曲线、实际显存消耗和部分 wall-clock 时间曲线。
- **公平性设置**：论文称对 MeZO 及其变体进行完整网格搜索以选取最佳结果；RoBERTa 实验使用 5 个随机种子取均值；统一 batch size、训练步数等配置，并给出超参数搜索网格。

## 4. 资源与算力

- 文中明确提到使用 **A800 GPU**，并在显存表中给出不同方法所需的最小 GPU 配置，例如：
  - OPT-13B 上 LOZO/MeZO 约 27 GB，可单卡 A800 运行；FT 需约 250–315 GB、4×A800。
  - LLaMA-7B 上 LOZO 约 14.1 GB、单卡 A800；LLaMA-70B 上 LOZO 约 135.5 GB、2×A800。
- 训练步数有报告：RoBERTa 100K 步、每 10K 评估；OPT 20K 步、每 4K 评估；LLaMA 20K 步、每 500 评估。
- **未明确报告**：总 GPU 小时、具体训练时长、不同实验的总算力消耗、GPU 集群规模等。因此只能确认硬件型号和最小显存配置，无法量化完整算力成本。

## 5. 实验数量与充分性

- **实验规模较大**：
  - RoBERTa-large：6 个数据集 × 2 种 \(k\) 设置 × 多种方法；
  - OPT-13B：11 个下游任务；
  - OPT-30B/66B：各 6 个 SuperGLUE 任务；
  - LLaMA-7B/13B/70B：多个任务与规模；
  - 另有 \(r,\nu\) 消融、显存对比、收敛曲线、动量变体对比等。
- **充分性**：
  - 覆盖分类、自然语言推理、多项选择、阅读理解/生成等多类任务，模型规模从 350M 到 70B，实验覆盖面较广。
  - 包含与 MeZO、MeZO-LoRA、FT/FT-LoRA 的对比，并报告显存和收敛速度，能较好支撑“性能接近 FO、显存接近 MeZO”的主张。
- **客观性与公平性**：
  - 对 MeZO 进行网格搜索、RoBERTa 使用 5 个种子，较规范。
  - 但大模型实验未明确多随机种子与方差报告，部分结果可能受单次运行波动影响；LLaMA-70B 因资源限制缺少 FT 完整结果。
  - 对比的 ZO 变体主要集中在 MeZO 系列，未系统比较 Sparse-MeZO、ZO-SVRG、HiZOO 等其他 ZO 改进方法，覆盖仍有提升空间。

## 6. 主要结论与发现

- **低秩结构假设有效**：论文通过梯度奇异值分析显示 LLM 微调梯度在训练步和不同层上均呈低秩；LGE 能显式匹配该结构。
- **LOZO/LOZO-M 优于现有 ZO 方法**：在多数数据集上超过 MeZO 和 MeZO-LoRA，并缩小与 FT 的差距；在 RoBERTa-large、OPT-13B/30B/66B、LLaMA 等模型上均有提升。
- **收敛更快**：多个任务上 LOZO 达到相同训练损失所需 epoch 少于 MeZO，且损失震荡更小；wall-clock 曲线也显示一定加速。
- **动量几乎无额外内存**：LOZO-M 相比 LOZO 仅增加极小显存，而 MeZO-M 的显存显著上升；LOZO-M 性能通常优于 LOZO 或与之相当。
- **LOZO 与 MeZO-LoRA 的本质差异**：LOZO 直接优化全参数 \(X\) 的低秩子空间更新，而 MeZO-LoRA 只优化低秩适配器 \(A,B\)，这解释了 LOZO 在多数任务上的优势。

## 7. 优点

- **方法新颖且针对性强**：将“LLM 梯度低秩”这一经验/理论观察直接转化为 ZO 梯度估计器设计，思路清晰。
- **理论支撑较完整**：证明 LGE 的渐近无偏性，并将 LOZO 解释为 ZO 子空间优化，给出收敛率。
- **内存效率突出**：保持与 MeZO 相近的存储开销，同时使动量技术可用且额外内存可忽略；随机种子技巧进一步降低存储。
- **惰性采样设计合理**：兼顾低秩子空间探索与参数稳定更新，消融实验说明 \(\nu\) 过小会损害收敛。
- **实验覆盖广**：从 350M 到 70B 模型、多类任务、多种基线，并报告显存与收敛曲线，证据较全面。

## 8. 不足与局限

- **理论假设与实际实现的差距**：收敛分析假设 \(V^\top V=nI\) 或 Haar/随机坐标分布，实际常用高斯采样只是近似满足；有限 \(\epsilon\) 下 LGE 也非严格无偏。
- **超参数敏感性**：秩 \(r\) 和采样间隔 \(\nu\) 对性能有影响；\(r=1\) 表现较差，\(\nu\) 过小会阻碍收敛，实际应用需调参。
- **实验公平性与统计性**：大模型实验未明确报告多随机种子和方差；部分任务上 LOZO-M 并非总优于 LOZO；LLaMA-70B 缺少完整 FT 对比。
- **基线覆盖有限**：主要与 MeZO/MeZO-LoRA 对比，未充分比较其他 ZO 改进算法（如方差缩减、稀疏 ZO、二阶 ZO 等）。
- **长上下文动机未直接验证**：论文强调长上下文激活存储问题，但实验任务主要是常规下游任务，未专门设计长上下文微调实验来量化优势。
- **应用限制**：尚未解决与 Adam 结合而不增加内存的问题；训练末期存在轻微损失波动；方法仍需全参数可访问的前向计算，适用场景受模型部署接口限制。

（完）
