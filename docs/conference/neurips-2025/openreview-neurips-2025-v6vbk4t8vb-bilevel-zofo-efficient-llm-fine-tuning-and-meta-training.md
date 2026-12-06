---
title: "Bilevel ZOFO: Efficient LLM Fine-Tuning and Meta-Training"
title_zh: Bilevel ZOFO：高效的大语言模型微调与元训练
authors: "Reza Shirkavand, Peiran Yu, Qi He, Heng Huang"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/5f999632c48f87cffb214e575581e4a9-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 仅用前向传播的双层零阶大模型微调，并结合参数高效调优
tldr: 一阶优化器微调大模型计算开销大，参数高效微调虽省资源却难以匹敌全量微调；而零阶方法仅用前向传播估计梯度，却收敛缓慢且对任务提示敏感。作者提出双层零阶框架 ZOFO，上层学习提示、下层用零阶估计微调全量参数，并支持元训练。实验表明该方法在保持零阶显存优势的同时提升收敛速度与下游任务表现。其意义在于把零阶全量微调与提示、参数高效策略有效结合。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-v6vbk4t8vb
canonical_id: "work:c48ddd9d6716b1f8fc7614a9"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/5f999632c48f87cffb214e575581e4a9-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/5f999632c48f87cffb214e575581e4a9-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-001.webp\", \"caption\": \"\", \"page\": 2, \"index\": 1, \"width\": 3200, \"height\": 1760}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-002.webp\", \"caption\": \"\", \"page\": 6, \"index\": 2, \"width\": 1678, \"height\": 934}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-003.webp\", \"caption\": \"\", \"page\": 8, \"index\": 3, \"width\": 780, \"height\": 222}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-004.webp\", \"caption\": \"\", \"page\": 8, \"index\": 4, \"width\": 1200, \"height\": 600}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-005.webp\", \"caption\": \"\", \"page\": 8, \"index\": 5, \"width\": 1200, \"height\": 600}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-006.webp\", \"caption\": \"\", \"page\": 8, \"index\": 6, \"width\": 1000, \"height\": 500}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-007.webp\", \"caption\": \"\", \"page\": 24, \"index\": 7, \"width\": 2844, \"height\": 1522}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-008.webp\", \"caption\": \"\", \"page\": 24, \"index\": 8, \"width\": 2864, \"height\": 1536}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-v6vbk4t8vb/fig-009.webp\", \"caption\": \"\", \"page\": 24, \"index\": 9, \"width\": 3792, \"height\": 1992}]"
motivation: 一阶微调开销大，参数高效微调难以达到全量微调性能，零阶方法又收敛慢且对提示敏感。
method: 提出双层零阶框架，上层学习任务提示，下层用仅前向的零阶梯度估计微调全量参数。
result: 在保持零阶显存优势的同时加快收敛并提升下游任务表现，可扩展至元训练。
conclusion: 为仅前向的大模型零阶微调提供了与提示优化结合的可行方案。
---

## 摘要
使用一阶（FO）优化器对预训练大语言模型（LLM）进行下游任务微调会带来显著的计算挑战。参数高效微调（PEFT）方法已被提出以应对这些挑战：冻结大多数模型参数，仅训练一小部分参数。尽管 PEFT 高效，但在需要高任务特定性能时，它可能无法超越全量微调。零阶（ZO）方法提供了一种替代方案，可仅利用前向传播近似梯度来微调整个预训练模型，从而消除反向传播的计算负担，但其收敛速度极慢，且对任务提示的选择非常敏感。我们通过 Bilevel-ZOFO 弥合这两类方法，这是一种基于惩罚的双层优化形式，将适配器参数视为下层学习器，并与完整骨干网络的上层 ZO 优化器耦合。这种双环优化策略仅需要 PEFT 模型的梯度和基础模型的前向传播。我们为 Bilevel ZOFO 提供了理论收敛保证。实验上，我们证明 Bilevel-ZOFO 显著优于现有 ZO 方法，训练速度提升 2–4 倍，并降低了对提示的敏感性。Bilevel-ZOFO 在保持相近内存效率的同时，也优于 FO PEFT 方法。此外，我们展示了其在元学习方面的强大潜力。

## Abstract
Fine-tuning pre-trained Large Language Models (LLMs) for downstream tasks using First-Order (FO) optimizers presents significant computational challenges. Parameter-Efficient Fine-Tuning~(PEFT) methods have been proposed to address these challenges by freezing most model parameters and training only a small subset. While PEFT is efficient, it may not outperform full fine-tuning when high task-specific performance is required.
Zeroth-Order (ZO) methods offer an alternative for fine-tuning the entire pre-trained model by approximating gradients using only the forward pass, thus eliminating the computational burden of back-propagation,
% in first-order methods, 
but they converge painfully slowly and are very sensitive to the choice of task prompts.
We bridge these worlds with Bilevel‑ZOFO, a penalty‑based bilevel formulation that treats adapter parameters as a lower‑level learner coupled to an upper‑level ZO optimizer of the full backbone. This double-loop optimization strategy only requires the gradient of the PEFT model and the forward pass of the base model. We provide theoretical convergence guarantees for Bilevel ZOFO. Empirically, we demonstrate that Bilevel-ZOFO significantly outperforms existing ZO methods, achieves 2–4$\times$ faster training, and reduces sensitivity to prompts. Bilevel-ZOFO also outperforms FO PEFT methods while maintaining similar memory efficiency. Additionally, we show its strong potential for meta learning.

---

## 论文详细总结（自动生成）

# Bilevel ZOFO：高效的大语言模型微调与元训练 —— 论文结构化总结

## 1. 核心问题与整体含义（研究动机与背景）

- **一阶微调的内存瓶颈**：使用 Adam 等一阶（FO）优化器微调 LLM 需要反向传播，梯度计算所需内存可达推理阶段的约 12 倍，模型越大问题越突出，资源受限场景难以承受。
- **PEFT 的容量局限**：LoRA、Prompt Tuning、Prefix Tuning 等参数高效微调只训练极少量参数，虽显著降低显存与计算，但在需要高任务精度、复杂适配或领域知识的任务上往往不及全量微调。
- **ZO 方法的固有缺陷**：MeZO 等零阶方法仅用前向传播估计梯度，可实现全模型微调且内存友好，但存在两大痛点：(i) 收敛极慢（MeZO 常需约 10 倍迭代才能追平 PEFT）；(ii) 对任务提示（prompt）极度敏感（如 SST-2 上带提示 89.6% 与不带提示 51.9%，相差约 38.6%）。
- **核心研究问题**：能否将 ZO 全模型微调与 FO-PEFT 平滑结合、相互增强，在保持各自内存效率的同时，实现更强的提示鲁棒性、更快收敛和更优性能？论文面向三类场景：(i) 全 FO 微调因显存/吞吐不可行；(ii) 纯 PEFT 容量不足；(iii) 纯 ZO 慢且提示敏感。
- **整体含义**：提出 **Bilevel-ZOFO** 双层优化框架，把"快速、低内存的局部 FO-PEFT 适配"（内层）与"稳定、省内存的全骨干 ZO 更新"（外层）耦合，兼取两者之长，并进一步扩展到少样本元学习场景。

## 2. 方法论

### 2.1 核心思想
- 将 LLM 微调建模为**双层优化**：内层用 FO 梯度快速求解 PEFT 参数 \(p\)，外层用 ZO 估计更新全模型骨干参数 \(\theta\)。
- 内层快速适配可**降低 ZO 梯度估计的方差、稳定搜索方向**，从而缓解 ZO 对提示的敏感性并加速收敛；外层全模型 ZO 更新则**为 PEFT 提供更强的泛化与全模型容量**。

### 2.2 问题形式化
- 记 \(F(\theta,p;D)\) 为数据集 \(D\) 上的平均损失，\(p\in\mathbb{R}^{d'}\) 为 PEFT 参数，\(\theta\in\mathbb{R}^{d}\) 为骨干参数。
- 将数据划分为内层数据集 \(D_p\)（调 PEFT）与外层数据集 \(D_f\)（调骨干），构造双层问题：
  \[
  \min_{\theta}\ F(\theta,p;D_f)\quad \text{s.t.}\quad p\in\arg\min_{s}F(\theta,s;D_p).
  \]
- 为避免计算 Hessian-vector 乘积，采用**惩罚法**转化为约束问题，再写成 **minimax** 形式：
  \[
  \min_{\theta,p}\max_{s}\ G_\lambda(\theta,p,s)=F(\theta,p(\theta);D_f)+\lambda\big(F(\theta,p;D_p)-F(\theta,s;D_p)\big).
  \]
  当 \(\lambda\) 增大时，惩罚问题的最优解逼近原双层问题（附录 Lemma B.4 给出显式关系）。

### 2.3 算法流程（Algorithm 2）
- **内层循环**（每个外层步之间执行 \(T\) 次）：固定 \((\theta_k,p_k)\)，用 SGD 更新辅助变量 \(s\)（仅需 \(p\) 维度上的 FO 梯度，因 \(d'\ll d\)）：
  \[
  s_{t+1}=s_t-\eta\nabla_s F(\theta_k,s_t;\mathcal{B}_{t,p}).
  \]
- **外层更新**：采样小批量 \(\mathcal{B}_f\subset D_f\)、\(\mathcal{B}_p\subset D_p\)，用 **SPSA** 零阶估计器近似对 \(\theta\) 的梯度：
  \[
  \hat{\nabla}_\theta F(\theta_k,p_k;x)=\frac{F(\theta_k+\epsilon z_k,p_k;x)-F(\theta_k-\epsilon z_k,p_k;x)}{2\epsilon}z_k,\quad z_k\sim\mathcal{N}(0,I_d).
  \]
  然后分别更新：
  \[
  p_{k+1}=p_k-\zeta\big(\nabla_p F(\theta_k,p_k;\mathcal{B}_f)+\lambda_k\nabla_p F(\theta_k,p_k;\mathcal{B}_p)\big),
  \]
  \[
  \theta_{k+1}=\theta_k-\zeta\big(\hat{\nabla}_\theta F(\theta_k,p_k;\mathcal{B}_f)+\lambda_k(\hat{\nabla}_\theta F(\theta_k,p_k;\mathcal{B}_p)-\hat{\nabla}_\theta F(\theta_k,s_{k+1};\mathcal{B}_p))\big).
  \]
- **关键点**：\(p\) 维度小，可计算精确 FO 梯度；\(\theta\) 维度大，用 ZO 前向估计规避反向传播。

### 2.4 理论保证
- 在强凸下界目标、\(G\) 光滑、采样无偏等假设（Assumption B.1）及**有效低秩假设**（Assumption B.5）下，定理 B.6 证明算法可返回 \(\epsilon\)-稳定点，收敛率 \(O(\epsilon^{-2})\)。
- 总 ZO 梯度计算次数为 \(O(\sigma^2\kappa^2 r\epsilon^{-4}\log(\kappa\epsilon^{-1}))\)，**与维度 \(d\) 无关**（得益于低秩假设），与已有 ZO minimax 算法复杂度同阶，但求解的是双层问题。

## 3. 实验设计

### 3.1 数据集与场景
- **单任务微调**：BoolQ、CB、COPA、ReCoRD、RTE、SST-2、WiC、WinoGrande、WSC（分类/多项选择），每任务随机采样 1000 训练 / 500 验证 / 1000 测试。
- **提示敏感性实验**：SST-2、COPA，比较"带任务提示 vs 不带提示"。
- **元学习**：GPT2-Large 为基座，采用 MetaICL 的四种设置——分类→分类、非分类→分类、QA→QA、非 QA→QA；子任务来自 CROSSFIT 与 UNIFIEDQA，共 142 个子任务。
- **补充任务**：GSM8K、Math500、HumanEval（Qwen2-7B，数学/代码），以及 DePT 变体实验。

### 3.2 模型与基准
- 基座模型：OPT-1.3B、Llama2-7B、GPT2-Large、Qwen2-7B。
- PEFT 变体：Prompt Tuning、Prefix Tuning、LoRA（另加 DePT）。
- 对比基线：
  - **ZO 类**：MeZO（全模型 FT）、MeZO + LoRA/Prefix/Prompt。
  - **FO-PEFT 类**：LoRA、Prefix、Prompt 的一阶版本。
  - **全量 FO 微调（FO-FT）**：附录补充，用于说明资源受限场景下不可行。
  - **元学习**：MetaICL、Zero-shot、In-context Learning (ICL)。
  - **消融对照**：Bilevel-ZOZO、两阶段流水线（Two-Stage Pipeline）、联合优化（Jointly Optimized）。

### 3.3 评价指标
- 分类任务用准确率或 F1；元学习用 Macro-averaged F1；数学/代码用 accuracy / pass@1。
- 同时报告 wall-clock 时间、显存占用、收敛曲线。

## 4. 资源与算力

- **单任务实验**：单张 **A6000 Ada 48GB GPU**，bfloat16 精度，batch size 8（附录另称 16，存在前后不一致）。
- **元学习实验**：单张 **RTX6000 Ada GPU**，batch size 4。
- **训练步数**：MeZO 训练 10,000 步；FO 与 Bilevel-ZOFO 训练 5,000 步；MetaICL 训练 30,000 步；Bilevel-ZOFO 元训练 50,000 迭代。
- **未明确说明**：论文未给出所有实验的 GPU 总卡数、总 GPU 小时数或整体算力预算，也未汇总多次随机种子运行的累计开销；仅按单次运行报告单卡配置。

## 5. 实验数量与充分性

- **实验规模较大**：
  - 2 个主模型（OPT-1.3B、Llama2-7B）× 9 个/4 个任务 × 3 种 PEFT × 3 个随机种子，报告均值与标准差。
  - 提示敏感性：2 个任务 × 2 种方法。
  - 元学习：4 种迁移设置 × 多种基线，5 个测试种子。
  - 消融：\(\lambda\)、内层步数、上下层数据比例、Bilevel-ZOZO vs ZOFO、两阶段流水线、联合优化。
  - 补充：GSM8K/Math500/HumanEval、DePT 变体、FO-FT 对照、GSM8K 提示敏感性。
- **充分性评价**：
  - **优点**：覆盖多模型、多任务、多 PEFT、多基线，消融设计针对性强（尤其两阶段流水线与联合优化对照，能排除"只是多调了参数"的质疑）；报告标准差，统计上较规范。
  - **不足**：模型规模最大仅到 7B，未验证更大模型（作者在 Limitations 中承认）；理论假设（强凸、低秩）在真实 LLM 上未必严格成立；部分实验仅单卡、单次配置，超参数搜索受资源限制（主要只扫学习率）。
  - **公平性**：在相同内存预算、相同步数下对比，并额外报告 FO-FT 与两阶段基线，整体较客观；但元学习中 Bilevel-ZOFO 训练 50,000 步 vs MetaICL 30,000 步，训练预算不完全对等（作者以"内存更省、单步更快"作为辩护）。

## 6. 主要结论与发现

- **性能超越两类基线**：Bilevel-ZOFO 在多数任务和平均值上优于 MeZO 与对应 FO-PEFT，且在 OPT-1.3B 与 Llama2-7B 上均成立（如 OPT-1.3B 平均 0.7158 vs MeZO 0.6529、FO-PEFT 0.6977；Llama2-7B 平均 0.8638 vs MeZO 0.7983、FO-PEFT 0.8524）。
- **训练加速 2–4×**：达到相同或更高精度所需时间显著少于 MeZO，位于精度-时间 Pareto 前沿。
- **显著缓解提示敏感性**：SST-2 上有/无提示差距从 MeZO 的 −38.6% 降至 −0.4%；COPA 从 −15.2% 降至 −3.1%。
- **内存与 PEFT 相当**：总显存约为 max(PEFT, MeZO) 水平，未额外增加内存负担；单步 wall-clock 接近 FO-PEFT，远快于 MeZO。
- **双层结构本身是关键**：两阶段流水线在第二阶段反而性能下降（COPA 74.33→51.66/70.33 等），而双层结构提升至 76.33，说明收益来自嵌套优化而非单纯多调参数。
- **元学习潜力**：零样本下已优于 Zero-shot；经 10 步 LoRA 轻量适配后，在几乎所有超任务上超过 ICL 与 MetaICL，且显存（12GB vs 32GB）与单步时间（0.18–0.19s vs 0.48s）大幅占优。
- **理论收敛**：给出 \(O(\epsilon^{-2})\) 收敛保证与与维度无关的复杂度。

## 7. 优点

- **方法设计巧妙**：将 ZO 与 FO-PEFT 组织为双层嵌套，内层降方差、外层保容量，二者互补而非简单拼接，动机与机制解释清晰。
- **理论扎实**：提供完整收敛分析，且通过低秩假设使复杂度不依赖参数量 \(d\)，对 LLM 场景有实际意义。
- **内存效率突出**：无需对骨干反向传播，显存与 PEFT 同级，适合资源受限环境。
- **实用性强**：显著缓解 ZO 的提示敏感性问题，降低对人工 prompt 工程的依赖。
- **实验对照严谨**：设置两阶段流水线、联合优化、Bilevel-ZOZO 等消融，有效隔离"双层结构"与"多调参数"的贡献；报告均值±标准差。
- **可扩展性好**：框架与具体 PEFT/ZO 估计器解耦，可换用 DePT 等更强 PEFT 仍保持增益；并展示元学习、数学/代码任务上的迁移能力。
- **元学习效率高**：相比 MetaICL 显存降约 2.7×、单步快约 2.5×，且推理无需演示样例。

## 8. 不足与局限

- **模型规模覆盖有限**：最大仅验证到 7B（Llama2-7B、Qwen2-7B），未测试 13B/70B 等更大模型，作者亦在 Limitations 中承认受资源限制。
- **理论假设较强**：收敛保证依赖下层强凸、有效低秩等假设，真实 LLM 损失面未必满足；论文仅以实验说明"不严格满足时仍稳健"，缺乏理论上的松弛。
- **超参数敏感**：\(\lambda\) 的影响呈非线性，需在 10–100 量级间调参；内层步数与上下层数据比例也影响性能，实际部署需额外调优成本。
- **内存并非真正降低**：总显存为 max(PEFT, MeZO)，相比纯 PEFT 并无优势，只是"不额外增加"；ZO 步骤本身延迟仍高于 FO 步骤。
- **元学习预算不完全对等**：Bilevel-ZOFO 训练 50,000 步而 MetaICL 30,000 步，虽以单步更快/更省显存辩护，但严格公平性存疑；且未观察到性能饱和，说明结果可能未达最优。
- **任务覆盖偏英文与分类/QA**：主要实验集中在英文分类、多项选择与 QA，数学/代码仅作为补充；多语言、生成式长文本、强化学习等场景未充分验证。
- **提示敏感性未完全消除**：GSM8K 上带提示 0.762 vs 原始格式 0.744，仍有约 1.8 个点差距，鲁棒性提升但非彻底解决。
- **实现细节存在不一致**：正文称 batch size 8，附录 D.1 又称 16；部分实验配置描述前后略有出入，可能影响复现。
- **代码未公开**：论文称"录用后提供代码"，当前无法直接复现；所有数据集虽开源，但完整实验脚本缺失。

（完）
