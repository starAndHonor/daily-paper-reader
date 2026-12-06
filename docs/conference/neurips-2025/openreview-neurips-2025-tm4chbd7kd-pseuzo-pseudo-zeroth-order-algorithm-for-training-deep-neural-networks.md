---
title: "PseuZO: Pseudo-Zeroth-Order Algorithm for Training Deep Neural Networks"
title_zh: PseuZO：训练深度神经网络的伪零阶算法
authors: "Pengyun Yue, Xuanlin Yang, Mingqing Xiao, Zhouchen Lin"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/9a9afa70eead1805f00e3a0df2a41157-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 伪零阶框架缓解维度相关方差，实现显存高效的大模型微调
tldr: 零阶优化已成为显存高效微调大模型的重要范式，但现有零阶梯度估计器的方差随维度以 Θ(d) 增长，导致收敛率依赖参数规模，难以用于超大模型。作者提出伪零阶框架 PseuZO，针对复合目标函数构造新的估计方式以抑制维度相关方差。理论分析给出不依赖维度的收敛保证，并在大规模训练任务上验证有效性。该工作为零阶微调的方差缩减与高维可扩展性提供了系统方案。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-tm4chbd7kd
canonical_id: "work:32b9aa37672b5360a2791dc0"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/9a9afa70eead1805f00e3a0df2a41157-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/9a9afa70eead1805f00e3a0df2a41157-Abstract-Conference.html"
conference_acceptance_status: accepted
motivation: 零阶估计器方差随维度以 Θ(d) 增长，使收敛率依赖参数规模，难以支撑超大模型微调。
method: 提出面向复合目标函数的伪零阶框架，构造新的梯度估计以消除维度相关的方差缩放。
result: 获得不依赖维度的收敛率，并在大规模模型训练任务上验证有效性。
conclusion: 为零阶微调的方差缩减与高维可扩展性提供了理论与算法方案。
---

## 摘要
零阶优化（ZO）在机器学习中受到广泛关注，尤其是在计算完整梯度代价高昂甚至不可行时。最近，ZO已成为大语言模型（LLM）内存高效微调的重要范式，规避了反向传播的内存开销。然而，现有ZO梯度估计器的方差随维度按 Θ(d) 缩放，在不对目标函数作进一步假设时导致收敛率依赖于维度，这对大规模LLM参数而言难以承受。为解决该问题，我们提出伪零阶（PseuZO）框架，用于优化复合目标函数，尤其是大规模模型：$ \min_{\mathbf{x} \in \mathcal{X}} \mathcal{F}(\mathbf{x})= \mathbb{E}_{\mathbf{z}} g\circ h(\mathbf{x};\mathbf{z}) $，其中 $h$ 表示复杂的高维表示，$g$ 为任务特定损失。现有零阶方法利用最终损失函数估计梯度，而我们的PseuZO算法利用模型输出 $\mathbf{o}= h(\mathbf{x})$ 估计 $h(\mathbf{x})$ 的雅可比矩阵，并利用损失函数对模型输出的梯度 $\mathbf{e} = \nabla_{\mathbf{o}} g(\mathbf{o})$，同时对雅可比估计器应用指数移动平均以降低方差。此外，我们使用滑动窗口技术降低内存开销。我们的算法达到 $O( \max \lbrace \alpha_1 L\epsilon^{-2}, \alpha_1 L \sigma_2^2\epsilon^{-4} \rbrace )$ 的收敛率，其中 $\alpha_1$ 是 $\mathcal{F}$ 的有效维度。实验结果表明，在全参数和PEFT微调设置下，PseuZO在分类、多项选择和生成任务中均优于MeZO和MeZO-SVRG，通过在训练早期加速收敛。例如，在相同计算时间下，对于SST2任务，PseuZO比MeZO准确率高9.8%（91.2% 对 82.4%）。借助滑动窗口技术，对于不同模型规模，PseuZO相比FO-SGD实现70%~80%的内存降低，因为PseuZO仅引入少量与维度无关的内存开销，从而能够高效扩展模型规模。代码见 https://github.com/YangBigMn/PseuZO。

## Abstract
Zeroth-order Optimization (ZO) has received wide attention in machine learning, especially when computing full gradient is expensive or even impossible. Recently, ZO has emerged as an important paradigm for memory-efficient fine-tuning of large language models (LLMs), circumventing the memory overhead of backpropagation. However, existing ZO gradient estimators exhibit dimension-dependent variance scaling as $\Theta(d)$, leading to dimension-dependent convergence rates without further assumptions on the objective function, which is prohibitive for large-scale LLM parameters. To address this problem, we present a Pseudo-Zeroth-Order (PseuZO) framework for optimizing composite objective functions, especially large-scale models: $ \min_{\mathbf{x} \in \mathcal{X}} \mathcal{F}(\mathbf{x})= \bbE_{\mathbf{z}} g\circ h(\mathbf{x};\mathbf{z}) $, where $h$ represents complex, high-dimensional representations and $g$ is a task-specific loss. While existing zeroth-order methods estimate gradients with final loss functions, our PseuZO algorithm estimate the Jacobian matrix of $h(\mathbf{x})$ with the model output $\mathbf{o}= h(\mathbf{x})$, and the gradient of the loss function on model output $\mathbf{e} = \nabla_{\mathbf{o}} g(\mathbf{o})$, and apply exponential moving average on Jacobian estimators to reduce the variance. Moreover, we use the sliding window technique to reduce memory costs. Our algorithm achieves an $O( \max \lbrace \alpha_1 L\epsilon^{-2}, \alpha_1 L \sigma_2^2\epsilon^{-4} \rbrace )$ convergence rate, where $\alpha_1$ is the effective dimension of $\mathcal{F}$.
  Experimental results demonstrate that PseuZO outperforms MeZO and MeZO-SVRG in classification, multiple choice and generation tasks in both full-parameter and PEFT fine-tuning settings by boosting convergence in the early stages of training. For instance, under the same computation time, with respect to SST2 task, PesuZO gets 9.8\% higher accuracy than MeZO (91.2\% v.s. 82.4\%). With the sliding window technique, our PseuZO achieves $70\%\sim80\%$ memory reduction compared to FO-SGD for different model sizes as PseuZO only introduced a small dimension-independent memory overhead, which enables efficient scaling of the model size. The code is available at https://github.com/YangBigMn/PseuZO.
$\newcommand{\bbE}{\mathbb{E}}$

---

## 论文详细总结（自动生成）

# PseuZO：训练深度神经网络的伪零阶算法 —— 论文结构化总结

## 1. 核心问题与研究动机

- **背景**：零阶优化（ZO）仅依赖函数值、无需反向传播，是大语言模型（LLM）显存高效微调的重要范式（代表工作如 MeZO）。它规避了反向传播中激活值和优化器状态的巨大内存开销。
- **核心痛点**：现有 ZO 梯度估计器（RGE/CGE）的**方差随参数维度 $d$ 以 $\Theta(d)$ 缩放**，在无额外假设时收敛率显式依赖维度，而现代 LLM 的参数维度常超过 $10^{10}$，导致收敛极慢、实用性受限。
- **关键观察**：复合目标 $F(x)=\mathbb{E}_z\, g\circ h(x;z)$ 具有**非对称可微性**——外层损失 $g$ 的梯度（对模型输出）可闭式高效计算，而内层高维表示 $h$ 的雅可比矩阵难以通过反向传播获得。论文据此重新设计 ZO 估计方式，以缓解维度相关方差。

## 2. 方法论

### 核心思想
不再直接用最终损失做两点差分估计完整梯度，而是：
1. 用**模型输出** $o=h(x;z)$ 的有限差分来估计内层雅可比 $J_h$；
2. 用**外层损失的精确梯度** $e=\nabla_o g(o)$ 与之相乘得到梯度估计；
3. 对雅可比估计施加**指数移动平均（EMA）** 以降低方差；
4. 用**滑动窗口技术**降低显存。

### 关键公式与流程（Algorithm 1）
- 采样 $\omega\sim\mathcal N(0,I)$，前向差分 $\Delta o=\dfrac{h(x+\mu\omega;z)-h(x;z)}{\mu}$；
- 雅可比估计 $B_t=\Delta o\,\omega^\top$；
- 动量平滑：$A_t=(1-\beta_t)B_t+\beta_t A_{t-1}$；
- 计算外层梯度 $e_t=\nabla_o g(h(x;z_t))$；
- 梯度投影 $\hat\nabla^{\text{PZO}}_\mu F(x_t;z_t)=A_t^\top e_t$，再执行参数更新 $x_{t+1}=x_t-\eta\hat\nabla$。
- 当 $\mu\to0$ 时该估计是无偏的，且相比 MeZO 具有更小的偏差（无 $g$ 曲率引入的偏差项）与更小方差。

### 工程优化（Algorithm 2，Sliding-Window PseuZO）
- **滑动窗口**：只保存最近 $L$ 步的随机种子与输出张量；用相同种子重采样 $\omega$，无需存储随机向量；按 EMA 展开系数 $u_k=\beta^{k-1}(1-\beta)$ 加权累加。
- **改变存储对象**：存储最后一层隐状态（如 OPT-1.3B 为 2048 维）而非词表级输出（>50000），进一步省内存。
- **周期性 $\beta(t)$ 调度**：$\beta$ 周期性下降至 0，此时算法退化为 MeZO，从而将额外时间开销从约 2 倍降至接近 MeZO。

### 理论结果
在 Hessian 有界、$\mathrm{tr}(H)\le\alpha_1 L$ 及雅可比噪声可分解假设下，算法以
$O\!\left(\max\{\alpha_1 L\varepsilon^{-2},\ \alpha_1 L\sigma_2^2\varepsilon^{-4}\}\right)$
次函数值计算找到 $\varepsilon$-稳定点，其中 $\alpha_1$ 为有效维度，**不显式依赖参数维度**（最坏情况 $\alpha_1=d_p$）。

## 3. 实验设计

- **模型**：OPT-1.3B、OPT-6.7B（另在内存实验中涉及 OPT-2.7B）。
- **数据集/场景**：GLUE 与 SuperGLUE 共 10 个任务——SST-2、RTE、CB、BoolQ、WSC、WiC、MultiRC、COPA、ReCoRD、DROP，覆盖分类、多项选择、生成三类任务。
- **对比方法**：Zero-shot、ICL、MeZO（10K/20K 步）、MeZO-SVRG、HiZOO-L、FO-SGD（作为上界参照）。
- **PEFT 实验**：与 LoRA、Prefix-tuning 组合，对比 MeZO+PEFT。
- **从零训练实验**：MNIST、CIFAR-10、CIFAR-100，对比 SPSA、ZOsp、BP（含 local learning 变体）。
- **评测协议**：1024 训练样本 / 512 评估样本，batch size 16，每 2K 步评估一次；SST-2 上做消融（窗口长度 $L$、每周期步数 $t_{\text{PseuZO}}$、周期数 $R$、$\beta(t)$ 下降公式）。
- **资源对比**：不同模型规模、batch size、上下文长度下的峰值显存，以及与 MeZO 相同计算时间下的步数换算。

## 4. 资源与算力

- 文中明确说明：**所有实验在单块 NVIDIA A800 40GiB GPU 上运行**。
- 训练步数：MeZO 与 PseuZO 分别跑 10K 和 20K 步；HiZOO-L、MeZO-SVRG 每 2K 步评估。
- **未明确说明**：总实验时长、总 GPU 卡数/机时、各实验的具体 wall-clock 时间与总能耗。论文仅给出相对时间关系（PseuZO 单 epoch 约为 MeZO 的 2 倍，大模型上差距缩小），未给出绝对算力统计。

## 5. 实验数量与充分性

- **实验组数**：约 10 个下游任务 × 多种基线（6 种左右）× 2 个模型规模；另有 PEFT 两组（LoRA、Prefix）× 10 任务、从零训练 3 数据集 × 4 方法、显存对比（2 模型 × 多配置）、时间换算表、4 类超参消融。
- **充分性**：覆盖面较广，任务类型（分类/多选/生成）、训练范式（全参微调/PEFT/从零训练）、资源维度（精度/显存/时间）均有涉及，消融较系统地考察了滑动窗口各超参。
- **公平性**：在 MeZO 框架下统一实现各基线并做适配，使用相同 prompt 设计与数据划分，对比条件较一致；给出与 FO-SGD 的差距参照，也如实报告了 PseuZO 在部分任务上不如 FO-SGD。
- **不足**：主表（Table 1–3、5、6）**仅报告单次运行结果，无误差棒/置信区间**（仅 Table 7 报告了 5 次不同种子的均值±标准差），统计显著性支撑偏弱；模型仅限 OPT 系列，未覆盖 LLaMA 等其他架构。

## 6. 主要结论与发现

- **收敛率与维度解耦**：理论证明 PseuZO 的收敛率仅依赖有效维度 $\alpha_1$，而非显式依赖参数规模，相比标准 ZO 具有优势。
- **精度提升**：相同计算时间下，SST-2 上比 MeZO 高 9.8%（91.2% vs 82.4%）；在 10 个任务上整体优于 MeZO、MeZO-SVRG、HiZOO-L，部分任务甚至超过 FO-SGD（如 COPA 78.0 vs 76.0）。
- **显存优势**：相比 FO-SGD 降低 70%~80% 显存；相比 MeZO 仅增加少量**与模型规模无关**的额外开销，因而可扩展到与 MeZO 相当的模型规模（MeZO-SVRG 在 6.7B 上 OOM，PseuZO 仍可运行）。
- **与 PEFT 兼容**：PseuZO+LoRA、PseuZO+Prefix 均优于对应 MeZO 组合（如 Prefix 下 SST-2 提升约 9.7 个百分点）。
- **从零训练潜力**：在 Node Perturbation 重构下显著优于 SPSA/ZOsp，结合 local learning 可接近 BP 水平。
- **消融发现**：性能对滑动窗口参数（$L$、$t_{\text{PseuZO}}$、$R$）不敏感；$\beta(t)$ 的下降公式影响明显（常数 $\beta$ 退化为类 MeZO，倒数型 $\beta(t)=\beta_{\max}/(1+0.5t)$ 最佳，达 91.2%）。

## 7. 优点

- **思路新颖**：利用复合函数的非对称可微性，将“难算的雅可比”与“易算的外层梯度”分离，从根源上重塑 ZO 估计，而非简单调参。
- **理论与实践闭环**：给出不显式依赖维度的收敛率，并指出相比 MeZO 偏差更小、方差更小（附录 D 有理论对照）。
- **工程落地性强**：滑动窗口 + 改存隐状态 + 周期性 $\beta$ 调度，兼顾显存与时间，使额外开销与模型规模无关，具备实际扩展性。
- **实验覆盖较全面**：涵盖全参微调、PEFT、从零训练三类场景，同时报告精度、显存、时间三个维度，并给出与一阶方法 FO-SGD 的差距参照。
- **开源可复现**：提供代码链接，附录给出实现细节。

## 8. 不足与局限

- **显存敏感性**：作者自述滑动窗口带来的额外显存对 **batch size 与最大序列长度较敏感**（Table 5 显示 bs、cl 增大时显存上升明显），在长上下文场景下优势可能被削弱。
- **时间开销**：单 epoch 计算约为 MeZO 的 2 倍；虽可通过 $\beta$ 调度缓解，但调度设计本身引入额外超参（$L$、$t_{\text{PseuZO}}$、$R$、$\beta(t)$ 形式），调参成本上升。
- **统计严谨性不足**：主实验未报告多次运行的均值与方差，单次结果存在随机性风险；作者解释为算力受限。
- **模型与任务覆盖有限**：仅测试 OPT 系列（1.3B/6.7B），未涉及更大规模或不同架构（如 LLaMA、MoE）；数据集均为英文 NLU 基准，缺少多语言、长文本生成等场景。
- **理论假设较强**：收敛性依赖 Hessian 有界、有效维度 $\alpha_1$ 有限、噪声可分解等假设；最坏情况 $\alpha_1=d_p$ 时理论优势退化，实际有效性依赖模型结构确实具有低有效维度。
- **仍需 prompt 设计**：从零训练虽在 Node Perturbation 下有效，但指令微调仍依赖合适的 prompt 引导，方法对任务形式有一定敏感性。
- **潜在结构改动风险**：作者提出“增加低维辅助层作为新存储目标”的改进方向，但承认这会改变模型结构、可能削弱表示能力。

（完）
