---
title: Visualising Policy-Reward Interplay to Inform Zeroth-Order Preference Optimisation of Large Language Models
title_zh: 可视化策略与奖励模型的交互以指导大语言模型的零阶偏好优化
authors: "Alessio Galatolo, Zhenbang Dai, Katie Winkle, Meriem Beloucif"
date: 2025-07-01
pdf: "https://aclanthology.org/2025.findings-acl.897.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 使用函数评估替代梯度的LLM零阶偏好优化
tldr: 该文针对一阶反向传播微调大模型计算开销大、零阶优化虽省显存却在高维模型上收敛慢且多用于分类的问题，提出面向偏好优化的零阶算法ZOPrO。方法先分析传统偏好优化中策略与奖励模型的交互模式，再据此适配同时扰动随机近似。实验将零阶微调拓展到生成式偏好任务，为低显存、无反向传播的大模型优化提供新途径。
source: ACL-2025-Findings
selection_source: topic_research
id: anthology-2025.findings-acl.897
canonical_id: "work:609ab9d648e144380dd20f77"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-001.webp\", \"caption\": \"\", \"page\": 5, \"index\": 1, \"width\": 637, \"height\": 512}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-002.webp\", \"caption\": \"\", \"page\": 5, \"index\": 2, \"width\": 705, \"height\": 693}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-003.webp\", \"caption\": \"\", \"page\": 5, \"index\": 3, \"width\": 600, \"height\": 546}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-004.webp\", \"caption\": \"\", \"page\": 5, \"index\": 4, \"width\": 683, \"height\": 695}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-005.webp\", \"caption\": \"\", \"page\": 5, \"index\": 5, \"width\": 1200, \"height\": 1000}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-006.webp\", \"caption\": \"\", \"page\": 5, \"index\": 6, \"width\": 1200, \"height\": 1000}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-007.webp\", \"caption\": \"\", \"page\": 13, \"index\": 7, \"width\": 1000, \"height\": 500}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-008.webp\", \"caption\": \"\", \"page\": 13, \"index\": 8, \"width\": 1000, \"height\": 500}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-009.webp\", \"caption\": \"\", \"page\": 13, \"index\": 9, \"width\": 1000, \"height\": 500}, {\"url\": \"assets/figures/acl-2025-findings/anthology-2025findings-acl897/fig-010.webp\", \"caption\": \"\", \"page\": 14, \"index\": 10, \"width\": 800, \"height\": 500}]"
motivation: 一阶反向传播微调大模型计算开销大，零阶优化虽省显存但高维收敛慢且多用于分类。
method: 提出ZOPrO，分析策略与奖励模型交互，并适配同时扰动随机近似进行偏好优化。
result: 在LLM偏好优化任务上实现基于函数评估的零阶微调，拓展到生成式任务。
conclusion: 表明零阶优化可用于复杂LLM偏好微调，为无反向传播训练提供低显存替代方案。
---

## 摘要
使用反向传播等一阶方法对大语言模型（LLMs）进行微调计算开销很大。零阶（ZO）优化使用函数评估而非梯度，降低了内存占用，但在高维模型中收敛缓慢。因此，LLMs 中的零阶研究大多集中于分类任务，忽视了更复杂的生成任务。本文提出 ZOPrO，一种面向 LLMs 偏好优化的新型零阶算法。我们首先分析传统（一阶）偏好优化过程中策略模型与奖励模型之间的交互，揭示二者相对更新中的模式。基于这些洞见，我们将同时扰动随机逼近（SPSA）与定向采样策略相结合，以加速收敛。通过在摘要、机器翻译和对话助手上的实验，我们证明该方法能够持续增强奖励信号，同时实现与一阶方法相当的收敛时间。尽管它尚未达到某些最先进方法的水平，但我们的工作是首次将零阶方法应用于 LLMs 的偏好优化，超越了分类任务，并为这一尚待深入探索的研究方向铺平了道路。代码与可视化结果见 https://github.com/alessioGalatolo/VisZOPrO。

## Abstract
Fine-tuning Large Language Models (LLMs) with first-order methods like back-propagation is computationally intensive. Zeroth-Order (ZO) optimisation uses function evaluations instead of gradients, reducing memory usage, but suffers from slow convergence in high-dimensional models. As a result, ZO research in LLMs has mostly focused on classification, overlooking more complex generative tasks. In this paper, we introduce ZOPrO, a novel ZO algorithm designed for *Preference Optimisation* in LLMs. We begin by analysing the interplay between policy and reward models during traditional (first-order) Preference Optimisation, uncovering patterns in their relative updates. Guided by these insights, we adapt Simultaneous Perturbation Stochastic Approximation (SPSA) with a targeted sampling strategy to accelerate convergence. Through experiments on summarisation, machine translation, and conversational assistants, we demonstrate that our method consistently enhances reward signals while achieving convergence times comparable to first-order methods. While it falls short of some state-of-the-art methods, our work is the first to apply Zeroth-Order methods to Preference Optimisation in LLMs, going beyond classification tasks and paving the way for a largely unexplored research direction. Code and visualisations are available at https://github.com/alessioGalatolo/VisZOPrO.

---

## 论文详细总结（自动生成）

# 论文总结：Visualising Policy-Reward Interplay to Inform Zeroth-Order Preference Optimisation of Large Language Models

## 1. 核心问题与整体含义

- **研究动机**：使用反向传播等一阶方法微调大语言模型（LLM）需要存储参数、激活和梯度，计算与显存开销大，尤其对大规模模型不友好。
- **零阶优化的机会与瓶颈**：零阶（ZO）优化仅用前向函数评估近似梯度，可显著降低显存需求，并天然适合非可微目标（如人类偏好）。但 ZO 在高维 LLM 上收敛慢，现有 LLM 零阶研究多集中于分类或问答任务，尚未系统探索生成式偏好优化。
- **核心问题**：能否将零阶优化用于 LLM 的偏好优化，并利用策略模型与奖励模型在训练中的交互规律来加速收敛？
- **整体含义**：论文首次将零阶方法拓展到 LLM 偏好优化，提出 ZOPrO，为低显存、无反向传播的 LLM 对齐提供可行性证据，并开辟“零阶偏好优化”这一研究方向。

## 2. 方法论

### 2.1 先验分析：策略-奖励交互可视化

- 在 Llama-3.2 1B 上，使用 HH-RLHF 数据、LoRA 和迭代训练框架，分析 PPO、RLOO 与 Online DPO 的训练轨迹。
- 保存每轮及轮内 checkpoint，用 t-SNE、UMAP 将权重更新投影到 2D/3D；并用 Procrustes disparity、距离相关、相对夹角、Pearson 相关等定量指标分析策略与奖励模型的更新关系。
- 主要经验发现：
  - 策略相邻迭代更新 \(\Delta \pi_{t+1}\) 与 \(\Delta \pi_t\) 高度相似；
  - 策略更新 \(\Delta \pi_t\) 与奖励更新 \(\Delta R_t\) 近似正交，权重向量夹角多在 \(90^\circ \pm 5^\circ\)；
  - Online DPO 轨迹较稳定，RLOO 更波动；优化轨迹呈非线性，挑战线性外推/模型合并假设。

### 2.2 ZOPrO：面向偏好优化的零阶算法

- **基础框架**：以 SPSA 为梯度估计器，以 RLOO 为策略优化目标。SPSA 用两次前向评估估计梯度：
  \[
  \hat g_i \approx \frac{J(\theta_i+\varepsilon_i z_i)-J(\theta_i-\varepsilon_i z_i)}{2\varepsilon_i}z_i
  \]
  其中 \(z_i\) 为扰动方向。
- **核心思想**：不采用完全随机的扰动方向，而是利用上一轮策略更新 \(\Delta \pi_t\) 作为确定性引导，并将随机探索限制在奖励更新 \(\Delta R_t\) 的正交补空间。
- **扰动采样公式**：
  \[
  z_i=\alpha_i\Delta\pi_t+\sqrt{1-\alpha_i^2}\frac{u_i}{\|u_i\|}\|\Delta\pi_t\|
  \]
  其中 \(u_i\) 是从标准高斯噪声投影到 \(\{\Delta R_t\}^{\perp}\) 得到的向量；\(\alpha_i\) 从 1 衰减到 0。
- **关键细节**：
  - 早期依赖 \(\Delta \pi_t\) 稳定搜索，后期随机探索占主导；
  - 将随机分量 \(u_i\) 归一化到 \(\Delta \pi_t\) 的尺度，而非反过来归一化 \(\Delta \pi_t\)，因为 \(\Delta \pi_t\) 通常远小于随机噪声，反向归一化会导致训练不稳定；
  - 该策略利用“策略更新连续相似”和“策略-奖励更新近似正交”的经验规律。
- **算法流程**：每轮迭代中，先用当前奖励模型和 ZOPrO 优化策略；再对每个 prompt 生成两个回复，由外部 judge（Llama 3.1 8B Instruct）选出 accepted/rejected；最后用 Bradley-Terry 奖励模型更新奖励模型，以适配策略分布漂移；重复多轮。
- **收敛性讨论**：作者不提供完整证明，但论证修改不破坏 SPSA 收敛保证：\(\alpha\) 衰减使随机探索最终主导；正交投影保持策略更新不干扰奖励模型；奖励模型更新较慢；目标函数在局部邻域内可视为平滑。

## 3. 实验设计

- **任务与数据集**：
  - 对话助手：HH-RLHF（161K 训练、8K 测试，英文）；
  - 摘要：Summarize from Feedback（93K 训练、86K 验证）；
  - 机器翻译：WMT20 en-de（7K 训练、1K 验证）。
- **模型**：Llama-3.2 1B、Qwen2.5 1.5B、Gemma 2 2.4B；Gemma 2 官方仅支持英文，多语言任务有标注限制。
- **训练设置**：LoRA 作用于所有线性层，\(r=64,\alpha=128\)；半精度 bfloat16；batch size 64；最大序列长度 1024，最大生成长度 53；迭代式策略优化与奖励模型精炼。
- **评价指标**：一轮迭代后的平均奖励变化、单迭代耗时、奖励/时间、峰值显存；主要用奖励进展衡量效果。
- **对比方法**：
  - 主实验对比 PPO、RLOO 与 ZOPrO；
  - Online DPO 仅用于可视化/动态分析，因其目标不同未直接比较；
  - PPO 在初步测试中出现崩溃（只生成 eos），可视化分析改用 RLOO。
- **Benchmark 性质**：论文没有采用统一标准 benchmark，而是以三类生成任务上的奖励提升、时间和显存作为综合评估。

## 4. 资源与算力

- 实验主要在 **4×A100 40GB VRAM** 上完成，使用 DDP 加速；半精度 bfloat16。
- 单迭代运行时间示例：
  - ZOPrO：对话 1h20m，摘要 14m，翻译 6m；
  - RLOO：对话 5h，摘要 42m，翻译 36m；
  - PPO：对话 5h30m，摘要 49m，翻译 1h15m；
  - DPO：对话 1h49m。
- 峰值显存：PPO/RLOO 约 18/18.5GB，ZOPrO 约 12GB。
- 计算资源由瑞典 NAISS 的 Alvis、C3SE（Chalmers）提供。论文未明确报告所有实验的总 GPU 小时数或总能耗。

## 5. 实验数量与充分性

- **实验规模**：
  - 主表约 3 个任务 × 3 个方法（PPO/RLOO/ZOPrO）的对比；
  - 9 组超参数组合（\(\eta,\varepsilon\in\{10^{-3},10^{-4},10^{-5}\}\)）搜索；
  - 额外 2 个模型家族 × 3 个任务的验证；
  - 可视化分析覆盖 Online DPO 与 RLOO，使用 t-SNE/UMAP 及多项定量指标；
  - 附录包含距离相关、夹角、Pearson 相关等多组分析。
- **充分性**：作为“首次可行性验证”较有覆盖性，横跨三类任务和三个模型家族；但主实验多为单迭代比较，缺少完整收敛曲线和最终质量评估，且没有对 \(\alpha\) 调度、正交投影、归一化等关键组件做消融，因果归因有限。
- **客观与公平性**：实验尽量保持同起点、同数据、同 LoRA 配置和 batch size；但一阶方法与零阶方法的优化预算、目标函数和每步信息量不同，直接比较需谨慎；Online DPO 因目标差异未直接比较；超参数搜索主要针对 ZOPrO，基线使用固定学习率，公平性有限但基本合理。

## 6. 主要结论与发现

- 可视化表明偏好优化中策略与奖励模型轨迹具有结构化动态：Online DPO 较稳定，RLOO 更波动；策略更新在相邻迭代间高度相似，策略更新与奖励更新近似正交；优化轨迹非线性，线性外推/模型合并假设不一定成立。
- ZOPrO 在对话、摘要、机器翻译及 Llama、Qwen、Gemma 上均能持续提升奖励信号。
- 相比一阶方法，ZOPrO 显存更低（约 12GB vs 18–18.5GB），单迭代耗时更短；但每步奖励提升更小、噪声更大，总体仍未达到部分 SOTA 方法。
- 若按同等训练时间调整，ZOPrO 可表现出与 RLOO 竞争的潜力；但“收敛时间可比”主要指单迭代时间，而非达到同等奖励所需时间。
- 超参数建议：先选较小学习率（如 \(10^{-5}\)）并匹配扰动率，避免崩溃，再逐步增大扰动率和学习率。
- 论文证明零阶优化

可用于 LLM 偏好优化场景，并说明“策略更新连续相似、策略—奖励更新近似正交”的经验规律可以转化为具体的扰动采样设计；但这一证明主要是实验层面的可行性证据，而非严格的理论保证。更准确地说，论文贡献在于提出并验证了一种低显存、无反向传播的偏好优化范式，同时揭示了策略与奖励模型交互中的结构化动态，为后续零阶对齐算法提供了设计依据。

## 7. 局限与待解决问题

- **理论保证不足**：论文对 ZOPrO 的收敛性只做了启发式论证，说明 \(\alpha\) 衰减、正交投影和奖励模型慢更新“不破坏”SPSA 框架，但没有给出收敛率、方差界或偏差分析。正交补投影在高维参数空间中如何影响梯度估计方差，也缺少形式化刻画。
- **实验证据仍偏初步**：主实验以单迭代奖励进展、耗时和显存为主，缺少完整收敛曲线、最终生成质量评估和统计显著性检验。单迭代比较能说明效率优势，但不足以证明 ZOPrO 在长期训练后能达到与一阶方法相当的对齐质量。
- **关键组件缺少消融**：\(\alpha\) 调度、正交投影、尺度归一化、奖励模型更新频率等设计均未系统消融，因而难以判断性能收益具体来自哪一机制；这也削弱了“策略—奖励交互先验确实加速 ZO”的因果归因。
- **基线与预算公平性有限**：一阶方法与零阶方法每步可用信息量不同，固定学习率基线未针对零阶方法做同等强度调参；Online DPO 因目标不同未直接比较，PPO 又出现崩溃，导致主对比覆盖不完整。
- **模型与任务规模有限**：实验集中在 1B–2.4B 模型和 LoRA 微调，尚未验证 7B 以上模型、全参数微调或更长训练轮次下的表现。零阶方法在高维全参数空间中的方差问题可能更突出。
- **评价依赖奖励模型与外部 judge**：奖励提升本身可能受奖励模型偏差、judge 选择偏差和 reward hacking 影响；缺少人工偏好评估或标准对齐 benchmark，结论的生态效度有限。
- **多语言与任务覆盖仍有边界**：Gemma 2 的多语言能力受限，翻译任务规模较小；摘要和对话任务的数据分布、生成长度也会影响零阶扰动的有效性。
- **工程与能耗报告不完整**：论文报告了单迭代耗时和峰值显存，但未给出总 GPU 小时、总能耗和多次运行方差，难以全面评估实际部署成本与稳定性。

## 8. 启示与后续方向

- **低资源对齐的可行路径**：ZOPrO 表明，在显存受限或无法反向传播的场景中，仍可利用前向奖励信号进行偏好优化，对黑盒模型、边缘设备、隐私敏感场景具有潜在价值。
- **“先验引导零阶优化”的方法论价值**：将训练轨迹可视化得到的结构规律转化为扰动方向设计，是一条值得推广的思路；未来可进一步研究策略子空间、奖励子空间和低秩结构，以降低 SPSA 在高维空间中的方差。
- **混合优化策略**：可探索零阶与一阶方法的混合，例如在低秩子空间使用一阶更新、在不可微奖励上使用零阶估计，或自适应切换扰动主导与确定性引导。
- **更严格的理论与实证**：后续工作应补充收敛性分析、方差—偏差权衡、\(\alpha\) 自适应调度和组件消融，并在更大模型、更多任务、标准 benchmark 和人工评估上验证。
- **奖励模型鲁棒性**：在线迭代中奖励模型会随策略分布漂移而更新，如何避免奖励模型过拟合、judge 偏差和 reward hacking，是零阶偏好优化走向实用化的关键问题。

## 9. 总体评价

总体而言，这是一篇问题意识清晰、方法设计有洞见、实验覆盖较广但证据强度仍属初步的工作。其最大贡献不是证明 ZOPrO 已优于一阶偏好优化，而是首次系统展示零阶方法用于 LLM 偏好优化的可行性，并把“策略—奖励交互可视化”与“扰动采样设计”连接起来。论文在显存和单迭代时间上的优势明确，但奖励提升幅度、收敛质量和理论保证仍有明显提升空间。作为开辟方向的前沿探索，它具备较高启发性；作为成熟的对齐算法评估，则仍需更完整的消融、更大规模验证和更严格的公平比较。

（完）
