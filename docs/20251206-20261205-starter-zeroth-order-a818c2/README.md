# zeroth-order · 入门导读

<div class="dpr-topic-result-actions"><button type="button" class="arxiv-tool-btn" data-topic-copy="docs/20251206-20261205-starter-zeroth-order-a818c2/papers.md">复制完整清单</button> <a class="arxiv-tool-btn" href="docs/20251206-20261205-starter-zeroth-order-a818c2/papers.md" download data-no-router>下载 Markdown 清单</a></div>

- **研究方向**：使用仅前向梯度估计、无需反向传播的大语言模型零阶微调，包括 MeZO 及其扩展，涵盖方差缩减、扰动尺度自适应、查询高效梯度估计、低秩/稀疏/分块/子空间扰动、与 LoRA/适配器等参数高效方法结合，以及零阶与一阶微调在收敛性、任务性能、显存、前向评估次数和训练时间方面的比较。 保留原需求全部核心边界；本次聚焦已有关键词：zeroth-order fine-tuning 该关键词原语义：forward-only zeroth-order optimization for fine-tuning large language models without backpropagation
- **本次细化**：本次仅聚焦原有关键词「zeroth-order fine-tuning」，不扩展原范围。
- **覆盖范围**：arXiv 2025-12-06 ~ 2026-12-05；顶会近 24 个月（2024-12-06 ~ 2026-12-05）
- **精选论文**：共 50 篇（精读 50 篇 · 速读 0 篇）

> 说明：导读基于窗口内精选论文的标题、摘要与速览整理，不代表完整领域史，关键结论请结合原文核验。

## 方向概览

零阶微调以仅前向的有限差分梯度估计替代反向传播，将大模型微调的显存开销降至推理级别，核心挑战在于高维参数空间中估计方差大、收敛慢且与一阶微调存在性能差距。当前技术脉络沿三条主线展开：一是改进估计器本身（多点查询、方差缩减、无偏构造、方向采样与动量），二是引入结构化先验（低秩子空间、稀疏掩码、逐层/逐块选择、激活信息子空间、曲率预条件），三是与参数高效方法及低精度/隐私/边缘部署场景结合。关键问题包括查询预算与方差的理论权衡、子空间质量与近似偏差、以及零阶与一阶在同等显存或墙钟预算下的公平比较。

**核心代表论文：**

- [MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main432-muzo-leveraging-multiple-queries-and-momentum-for-zeroth-order-fine-tuning-of-large-language-models)（`EMNLP25` · 10.0分） — MUZO：利用多重查询与动量进行大语言模型零阶微调
- [Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning](/conference/neurips-2025/openreview-neurips-2025-tjw0acu3nl-sparse-mezo-less-parameters-for-better-performance-in-zeroth-order-llm-fine-tuning)（`NeurIPS25` · 10.0分） — Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能
- [Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures](/conference/iclr-2025/openreview-iclr-2025-9bivepgmww-enhancing-zeroth-order-fine-tuning-for-language-models-with-low-rank-structures)（`ICLR25` · 9.0分） — 利用低秩结构增强语言模型的零阶微调
- [AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.17261v4-agzo-activation-guided-zeroth-order-optimization-for-llm-fine-tuning)（`Arxiv2601` · 10.0分） — AGZO：用于 LLM 微调的激活引导零阶优化
- [GRZO: Group-Relative Zeroth-Order Optimization for Large Language Model Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2606.02857v2-grzo-group-relative-zeroth-order-optimization-for-large-language-model-fine-tuning)（`Arxiv2606` · 10.0分） — GRZO：用于大语言模型微调的分组相对零阶优化
- [Powering Up Zeroth-Order Training via Subspace Gradient Orthogonalization](/20251206-20261205-starter-zeroth-order-a818c2/2602.17155v2-powering-up-zeroth-order-training-via-subspace-gradient-orthogonalization)（`Arxiv2602` · 9.0分） — 通过子空间梯度正交化提升零阶训练

## 1. 零阶梯度估计器：方差缩减、多点查询与无偏构造

该路线直接改造有限差分估计器本身。MeZO 式两点估计以单方向扰动近似梯度，方差随维度增长；MUZO 通过多次查询取平均并配合动量降低方差，GRZO 则为批内每个样本各采一次伪独立扰动并以组相对归一化聚合，在不增加前向次数的情况下把有效方向数提升到批大小。更理论化的方向包括将方向导数写成裂项级数构造无偏估计器，以及把扰动分布视为可学习策略或推导最小渐近方差的方向对齐扰动。这些工作共同表明：查询如何分配、扰动如何采样，比单纯增加前向次数更能决定零阶微调的效率，但多点查询在墙钟时间与实现复杂度上的代价需与方差收益权衡。

**相关论文：**

- [MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main432-muzo-leveraging-multiple-queries-and-momentum-for-zeroth-order-fine-tuning-of-large-language-models)（`EMNLP25` · 10.0分） — MUZO：利用多重查询与动量进行大语言模型零阶微调
- [GRZO: Group-Relative Zeroth-Order Optimization for Large Language Model Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2606.02857v2-grzo-group-relative-zeroth-order-optimization-for-large-language-model-fine-tuning)（`Arxiv2606` · 10.0分） — GRZO：用于大语言模型微调的分组相对零阶优化
- [On the Optimal Construction of Unbiased Gradient Estimators for Zeroth-Order Optimization](/conference/neurips-2025/openreview-neurips-2025-rvt1gk60nt-on-the-optimal-construction-of-unbiased-gradient-estimators-for-zeroth-order-optimization)（`NeurIPS25` · 8.0分） — 关于零阶优化中无偏梯度估计器的最优构造
- [Revisiting Zeroth-Order Optimization: Minimum-Variance Two-Point Estimators and Directionally Aligned Perturbations](/conference/iclr-2025/openreview-iclr-2025-ywfosit9ik-revisiting-zeroth-order-optimization-minimum-variance-two-point-estimators-and-directionally-aligned-perturbations)（`ICLR25` · 8.0分） — 重新审视零阶优化：最小方差两点估计器与方向对齐扰动
- [Zero-Order Optimization for LLM Fine-Tuning via Learnable Direction Sampling](/20251206-20261205-starter-zeroth-order-a818c2/2602.13659v1-zero-order-optimization-for-llm-fine-tuning-via-learnable-direction-sampling)（`Arxiv2602` · 9.0分） — 基于可学习方向采样的LLM微调零阶优化
- [Steering the Noise: Turning Random Perturbations into Effective Descent for Memory-Efficient LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.04710v2-steering-the-noise-turning-random-perturbations-into-effective-descent-for-memory-efficient-llm-fine-tuning)（`Arxiv2601` · 10.0分） — 引导噪声：将随机扰动转化为面向内存高效 LLM 微调的有效下降方向

## 2. 低秩与激活信息子空间：结构化扰动的几何先验

零阶方法的核心低效在于各向同性扰动浪费查询，而大模型梯度与激活具有显著低秩结构。LOZO 显式引入低秩梯度估计并给出子空间优化收敛保证；AGZO 与 ZO-Act 利用前向激活构造线性层的低维基，将扰动限制在激活张成的子空间内；AIM-ZO 与 PAMS 进一步在线维护高质量子空间并按谱重加权扰动；AdaSub-ZO 则让投影矩阵从有限差分反馈中学习以对齐任务方向。固定秩流形方法从几何上约束更新，AR1-ZO 则指出 LoRA 的秩一原子查询拓扑本身即可解决高秩可观测性问题。该路线的适用边界在于子空间压缩率与近似偏差的平衡：过度压缩会丢失有效方向，维护成本也需控制在推理级显存内。

**相关论文：**

- [Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures](/conference/iclr-2025/openreview-iclr-2025-9bivepgmww-enhancing-zeroth-order-fine-tuning-for-language-models-with-low-rank-structures)（`ICLR25` · 9.0分） — 利用低秩结构增强语言模型的零阶微调
- [AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.17261v4-agzo-activation-guided-zeroth-order-optimization-for-llm-fine-tuning)（`Arxiv2601` · 10.0分） — AGZO：用于 LLM 微调的激活引导零阶优化
- [ZO-Act: Efficient Zeroth-Order Fine-Tuning via One-Shot Activation-Informed Low-Rank Subspaces](/20251206-20261205-starter-zeroth-order-a818c2/2607.01125v1-zo-act-efficient-zeroth-order-fine-tuning-via-one-shot-activation-informed-low-rank-subspaces)（`Arxiv2607` · 9.0分） — ZO-Act：通过一次性激活信息低秩子空间的高效零阶微调
- [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2609.35257v1-aim-zo-activation-informed-subspace-maintenance-for-zeroth-order-llm-fine-tuning)（`Arxiv2609` · 10.0分） — AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护
- [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](/20261106-20261205/2611.28476v1-pams-preconditioned-activation-metric-subspace-for-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 9.0分） — PAMS：面向零阶大语言模型微调的预条件激活度量子空间
- [Zeroth-Order Fine-Tuning of LLMs in Learnable Low-Rank Subspaces](/20260907-20261205-90-zeroth-order/2610.15225v1-zeroth-order-fine-tuning-of-llms-in-learnable-low-rank-subspaces)（`Arxiv2610` · 10.0分） — 可学习低秩子空间中的大语言模型零阶微调
- [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2611.10792v1-zeroth-order-riemannian-optimization-on-fixed-rank-manifolds-for-llm-fine-tuning)（`Arxiv2611` · 9.0分） — 面向LLM微调的固定秩流形上的零阶黎曼优化
- [AR1-ZO: Topology-Aware Rank-1 Zeroth-Order Queries for High-Rank LoRA Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2605.19767v1-ar1-zo-topology-aware-rank-1-zeroth-order-queries-for-high-rank-lora-fine-tuning)（`Arxiv2605` · 10.0分） — AR1-ZO：面向高秩LoRA微调的拓扑感知秩-1零阶查询

## 3. 稀疏、逐层与分块扰动：参数选择与查询预算分配

与低秩子空间互补的另一思路是只扰动一部分坐标或层。Sparse MeZO 发现零阶估计误差在更新大权重时危害更大，因而只在精选子集上扰动；WIS-MeZO 用 Wanda 权重—激活显著性构造任务条件稀疏掩码；CurvZO 从标量反馈在线跟踪曲率以形成逐坐标采样分布并自适应扰动预算；MaZO 将掩码扩展到多任务以缓解任务冲突。层级别上，Dominant-Layer ZO 揭示单个解码层即可主导零阶微调效果，AdaLeZO 把层选择建模为非平稳多臂老虎机以分配扰动预算。这些方法共享同一逻辑：在查询预算固定时，选择“在哪里扰动”比“扰动多少”更关键，但参数选择准则依赖模型与任务，跨模型迁移性仍需验证。

**相关论文：**

- [Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning](/conference/neurips-2025/openreview-neurips-2025-tjw0acu3nl-sparse-mezo-less-parameters-for-better-performance-in-zeroth-order-llm-fine-tuning)（`NeurIPS25` · 10.0分） — Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能
- [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](/20261106-20261205/2611.16317v1-wanda-guided-sparse-perturbations-for-efficient-zeroth-order-optimization)（`Arxiv2611` · 9.0分） — Wanda引导的稀疏扰动用于高效零阶优化
- [CurvZO: Adaptive Curvature-Guided Sparse Zeroth-Order Optimization for Efficient LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2603.21725v1-curvzo-adaptive-curvature-guided-sparse-zeroth-order-optimization-for-efficient-llm-fine-tuning)（`Arxiv2603` · 10.0分） — CurvZO：面向高效LLM微调的自适应曲率引导稀疏零阶优化
- [MaZO: Masked Zeroth-Order Optimization for Multi-Task Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main935-mazo-masked-zeroth-order-optimization-for-multi-task-fine-tuning-of-large-language-models)（`EMNLP25` · 9.0分） — MaZO：面向大语言模型多任务微调的掩码零阶优化
- [Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs](/20251206-20261205-starter-zeroth-order-a818c2/2606.05516v1-dominant-layer-zo-a-single-layer-dominates-zeroth-order-fine-tuning-of-llms)（`Arxiv2606` · 9.0分） — 主导层 ZO：单层主导大语言模型的零阶微调
- [Universally Empowering Zeroth-Order Optimization via Adaptive Layer-wise Sampling](/20251206-20261205-starter-zeroth-order-a818c2/2604.18264v1-universally-empowering-zeroth-order-optimization-via-adaptive-layer-wise-sampling)（`Arxiv2604` · 9.0分） — 通过自适应逐层采样普适地增强零阶优化

## 4. 曲率预条件与二阶信息：改善收敛稳定性

零阶方法在不同参数维度上曲率异质，常导致收敛不稳。HiZOO 首次将对角 Hessian 引入零阶优化器，HELENE 结合退火 A-GNB 梯度、对角 Hessian 估计与逐层裁剪作为二阶预条件子，PaZO 从理论上证明预条件必要性并给出阶数为 -1/2 的最优收敛率。BSZO 用卡尔曼滤波在子空间内融合多方向有限差分观测，形成投影梯度的后验估计。这类方法通常以少量额外状态换取显著加速，但 Hessian 或后验的估计质量在低精度与超大模型下会退化，HiZOO-L 等变体通过压缩二阶状态来控制开销。

**相关论文：**

- [Second-Order Fine-Tuning without Pain for LLMs: A Hessian Informed Zeroth-Order Optimizer](/conference/iclr-2025/openreview-iclr-2025-beqi61ibue-second-order-fine-tuning-without-pain-for-llms-a-hessian-informed-zeroth-order-optimizer)（`ICLR25` · 9.0分） — 大语言模型的无痛二阶微调：一种Hessian信息引导的零阶优化器
- [HELENE: Hessian Layer-wise Clipping and Gradient Annealing for Accelerating Fine-tuning LLM with Zeroth-order Optimization](/conference/emnlp-2025/anthology-2025emnlp-main1323-helene-hessian-layer-wise-clipping-and-gradient-annealing-for-accelerating-fine-tuning-llm-with-zeroth-order-optimization)（`EMNLP25` · 9.0分） — HELENE：Hessian逐层裁剪与梯度退火用于零阶优化加速LLM微调
- [PaZO: Preconditioned Accelerated Zeroth-Order Optimization for Fine-Tuning LLMs](/conference/neurips-2025/openreview-neurips-2025-b2iu6qoofo-pazo-preconditioned-accelerated-zeroth-order-optimization-for-fine-tuning-llms)（`NeurIPS25` · 9.0分） — PaZO：用于大语言模型微调的预条件加速零阶优化
- [Robust and Efficient Zeroth-Order LLM Fine-Tuning via Adaptive Bayesian Subspace Optimizer](/20251206-20261205-starter-zeroth-order-a818c2/2601.01452v4-robust-and-efficient-zeroth-order-llm-fine-tuning-via-adaptive-bayesian-subspace-optimizer)（`Arxiv2601` · 10.0分） — 基于自适应贝叶斯子空间优化器的鲁棒高效零阶LLM微调

## 5. 与参数高效方法、低精度及部署场景的结合

零阶微调要落地，需与 LoRA、量化、边缘推理引擎和隐私约束协同。MobiZO 改造 ExecuTorch 推理引擎并以 Multi-Perturbed LoRA 实现内外循环并行，面向端侧个性化；QuZO 与 CAQ-ZO 研究 4/8 位前向下的零阶微调，前者用随机舍入缓解偏差，后者指出量化查询几何是低精度零阶行为可预测性的关键；Sparse MeZO 的量化扩展与 ZO-Act 的冻结低比特权重方案也属此列。Bilevel ZOFO 将适配器作为下层学习器、全骨干作为上层零阶优化对象，兼顾 PEFT 效率与全量微调表达力；ZOPrO 把零阶拓展到偏好优化等生成任务。该方向的共同挑战是低精度舍入、路由离散性与适配器结构会破坏有限差分的连续性假设。

**相关论文：**

- [MobiZO: Enabling Efficient LLM Fine-Tuning at the Edge via Inference Engines](/conference/emnlp-2025/anthology-2025emnlp-main1022-mobizo-enabling-efficient-llm-fine-tuning-at-the-edge-via-inference-engines)（`EMNLP25` · 9.0分） — MobiZO：通过推理引擎实现边缘端高效 LLM 微调
- [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main271-quzo-quantized-zeroth-order-fine-tuning-for-large-language-models)（`EMNLP25` · 9.0分） — QuZO：面向大语言模型的量化零阶微调
- [Compander-Aligned Query Geometry for Quantized Zeroth-Order Optimization](/20251206-20261205-starter-zeroth-order-a818c2/2605.10673v1-compander-aligned-query-geometry-for-quantized-zeroth-order-optimization)（`Arxiv2605` · 9.0分） — 面向量化零阶优化的压扩器对齐查询几何
- [Zeroth-Order Fine-Tuning of LLMs with Transferable Static Sparsity](/conference/iclr-2025/openreview-iclr-2025-myyzr50xbh-zeroth-order-fine-tuning-of-llms-with-transferable-static-sparsity)（`ICLR25` · 10.0分） — 基于可迁移静态稀疏性的大语言模型零阶微调
- [Bilevel ZOFO: Efficient LLM Fine-Tuning and Meta-Training](/conference/neurips-2025/openreview-neurips-2025-v6vbk4t8vb-bilevel-zofo-efficient-llm-fine-tuning-and-meta-training)（`NeurIPS25` · 9.0分） — Bilevel ZOFO：高效的大语言模型微调与元训练
- [Visualising Policy-Reward Interplay to Inform Zeroth-Order Preference Optimisation of Large Language Models](/conference/acl-2025/anthology-2025findings-acl897-visualising-policy-reward-interplay-to-inform-zeroth-order-preference-optimisation-of-large-language-models)（`ACL25` · 9.0分） — 可视化策略与奖励模型的交互以指导大语言模型的零阶偏好优化
- [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](/20251206-20261205-starter-zeroth-order-a818c2/2612.03361v1-stabilizing-zeroth-order-fine-tuning-of-mixture-of-experts-via-one-sided-estimation-and-expert-replay)（`Arxiv2612` · 9.0分） — 通过单侧估计与专家重放稳定混合专家模型的零阶微调

## 6. 理论刻画、混合优化与零阶—一阶比较

为何零阶能在数十亿参数上奏效，需要超越维度依赖收敛率的解释。核视角工作推导零阶 SGD 的单步动力学，指出经验神经正切核的保真度主要由扰动数而非参数维度决定；稳定性分析则表明零阶均方稳定性依赖整个 Hessian 谱，大学习率主要正则化迹而非最大特征值；下界研究进一步刻画确定性零阶方法相对随机高斯两点法的调用代价。混合路线如 LoHO 与 Hi-ZFO 在层间或层内融合零阶与一阶更新，以显存预算换取精度。这些工作为“同等显存/墙钟预算下零阶与一阶如何比较”提供了理论语言，但多数结论依赖光滑性与曲率迹等假设，向真实微调任务的迁移仍需实证。

**相关论文：**

- [Learning Dynamics of Zeroth-Order Optimization: A Kernel Perspective](/20251206-20261205-starter-zeroth-order-a818c2/2605.03373v1-learning-dynamics-of-zeroth-order-optimization-a-kernel-perspective)（`Arxiv2605` · 8.0分） — 零阶优化的学习动力学：核视角
- [Model Evolution Under Zeroth-Order Optimization: A Neural Tangent Kernel Perspective](/20251206-20261205-starter-zeroth-order-a818c2/2603.21169v1-model-evolution-under-zeroth-order-optimization-a-neural-tangent-kernel-perspective)（`Arxiv2603` · 8.0分） — 零阶优化下的模型演化：神经切线核视角
- [Zeroth-Order Optimization at the Edge of Stability](/20251206-20261205-starter-zeroth-order-a818c2/2604.14669v2-zeroth-order-optimization-at-the-edge-of-stability)（`Arxiv2604` · 8.0分） — 稳定性边缘处的零阶优化
- [Lower Bounds for Smooth Nonconvex Zeroth-Order Optimization: The Price of Determinism under Low Curvature Trace](/20260907-20261205-90-zeroth-order/2610.27550v2-lower-bounds-for-smooth-nonconvex-zeroth-order-optimization-the-price-of-determinism-under-low-curvature-trace)（`Arxiv2610` · 8.0分） — 光滑非凸零阶优化的下界：低曲率迹下确定性的代价
- [Towards Efficient Low-Order Hybrid Optimizer for Language Model Fine-Tuning](/conference/aaai-2025/aaai-2025-34530-towards-efficient-low-order-hybrid-optimizer-for-language-model-fine-tuning)（`AAAI25` · 8.0分） — 面向语言模型微调的高效低阶混合优化器
- [Hi-ZFO: Hierarchical Zeroth- and First-Order LLM Fine-Tuning via Importance-Guided Tensor Selection](/20251206-20261205-starter-zeroth-order-a818c2/2601.05501v1-hi-zfo-hierarchical-zeroth--and-first-order-llm-fine-tuning-via-importance-guided-tensor-selection)（`Arxiv2601` · 9.0分） — Hi-ZFO：通过重要性引导张量选择的分层零阶与一阶LLM微调
- [New Hybrid Fine-Tuning Paradigm for LLMs: Algorithm Design and Convergence Analysis Framework](/20251206-20261205-starter-zeroth-order-a818c2/2604.09940v1-new-hybrid-fine-tuning-paradigm-for-llms-algorithm-design-and-convergence-analysis-framework)（`Arxiv2604` · 8.0分） — 面向大语言模型的新型混合微调范式：算法设计与收敛性分析框架

## 建议阅读路线

按「入门 → 进阶 → 专题」由浅入深编排，点击标题可直接进入站内精读/速读页。

### 第一阶段 · 入门必读

1. [Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning](/conference/neurips-2025/openreview-neurips-2025-tjw0acu3nl-sparse-mezo-less-parameters-for-better-performance-in-zeroth-order-llm-fine-tuning)（Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能）
   - **推荐理由**：以 Sparse MeZO 作为起点，能最快理解 MeZO 的估计误差来源以及“只在部分参数上扰动”这一核心直觉，是后续所有结构化方法的共同出发点。
   - **信息与链接**：`NeurIPS25` · 2025 · 评分 10.0 · [官方论文集](https://papers.neurips.cc/paper_files/paper/2025/hash/1e5c2efbddc02c1d971e2f19ccdb07d0-Abstract-Conference.html) / [原文](https://openreview.net/forum?id=Tjw0ACu3NL)

2. [MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main432-muzo-leveraging-multiple-queries-and-momentum-for-zeroth-order-fine-tuning-of-large-language-models)（MUZO：利用多重查询与动量进行大语言模型零阶微调）
   - **推荐理由**：MUZO 系统展示多点查询与动量如何降低零阶方差并给出收敛保证，适合建立“查询—方差—收敛”的基本分析框架。
   - **信息与链接**：`EMNLP25` · 2025 · 评分 10.0 · [PDF](https://aclanthology.org/2025.emnlp-main.432.pdf) / [原文](https://aclanthology.org/2025.emnlp-main.432/)

3. [Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures](/conference/iclr-2025/openreview-iclr-2025-9bivepgmww-enhancing-zeroth-order-fine-tuning-for-language-models-with-low-rank-structures)（利用低秩结构增强语言模型的零阶微调）
   - **推荐理由**：LOZO 把低秩结构与零阶估计结合并给出子空间优化视角，是进入低秩/子空间路线的第一块理论基石。
   - **信息与链接**：`ICLR25` · 2025 · 评分 9.0 · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9ccc9d814d3dee4750debaf23061e733-Abstract-Conference.html) / [原文](https://openreview.net/forum?id=9BiVepgmWW)

### 第二阶段 · 进阶精读

4. [AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.17261v4-agzo-activation-guided-zeroth-order-optimization-for-llm-fine-tuning)（AGZO：用于 LLM 微调的激活引导零阶优化）
   - **推荐理由**：AGZO 用“线性层梯度位于输入激活子空间”这一简洁命题统一解释激活信息方法，读完可快速把握该子方向的核心论证。
   - **信息与链接**：`Arxiv2601` · 2026-01-24 · 评分 10.0 · [PDF](https://openreview.net/pdf/02e32f9d0486afa4016a72b98a823b10fa2f5bb9.pdf) / [原文](https://openreview.net/forum?id=zfVxpXEZti) / [PDF](https://arxiv.org/pdf/2601.17261v4)

5. [GRZO: Group-Relative Zeroth-Order Optimization for Large Language Model Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2606.02857v2-grzo-group-relative-zeroth-order-optimization-for-large-language-model-fine-tuning)（GRZO：用于大语言模型微调的分组相对零阶优化）
   - **推荐理由**：GRZO 在不增加前向成本的前提下把有效方向数提升到批大小，是理解批内扰动聚合与方差随批大小收缩的典型工作。
   - **信息与链接**：`Arxiv2606` · 2026-06-01 · 评分 10.0 · [PDF](https://arxiv.org/pdf/2606.02857v2)

6. [Second-Order Fine-Tuning without Pain for LLMs: A Hessian Informed Zeroth-Order Optimizer](/conference/iclr-2025/openreview-iclr-2025-beqi61ibue-second-order-fine-tuning-without-pain-for-llms-a-hessian-informed-zeroth-order-optimizer)（大语言模型的无痛二阶微调：一种Hessian信息引导的零阶优化器）
   - **推荐理由**：HiZOO 引入对角 Hessian 处理曲率异质，是连接零阶估计与二阶预条件的关键节点，为阅读 PaZO、HELENE 铺路。
   - **信息与链接**：`ICLR25` · 2025 · 评分 9.0 · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6bf82cc56a5fa0287c438baa8be65a70-Abstract-Conference.html) / [原文](https://openreview.net/forum?id=bEqI61iBue)

7. [HELENE: Hessian Layer-wise Clipping and Gradient Annealing for Accelerating Fine-tuning LLM with Zeroth-order Optimization](/conference/emnlp-2025/anthology-2025emnlp-main1323-helene-hessian-layer-wise-clipping-and-gradient-annealing-for-accelerating-fine-tuning-llm-with-zeroth-order-optimization)（HELENE：Hessian逐层裁剪与梯度退火用于零阶优化加速LLM微调）
   - **推荐理由**：HELENE 把逐层裁剪与 Hessian 预条件结合并给出可扩展收敛界，适合在 HiZOO 之后理解二阶信息如何工程化。
   - **信息与链接**：`EMNLP25` · 2025 · 评分 9.0 · [PDF](https://aclanthology.org/2025.emnlp-main.1323.pdf) / [原文](https://aclanthology.org/2025.emnlp-main.1323/)

8. [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2609.35257v1-aim-zo-activation-informed-subspace-maintenance-for-zeroth-order-llm-fine-tuning)（AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护）
   - **推荐理由**：AIM-ZO 讨论子空间宽度与激活宽度的解耦，是子空间维护类方法中设计最完整的代表之一，适合作为低秩路线的进阶综合阅读。
   - **信息与链接**：`Arxiv2609` · 2026-09-28 · 评分 10.0 · [原文](https://arxiv.org/pdf/2609.35257v1)

### 第三阶段 · 专题拓展

9. [Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs](/20251206-20261205-starter-zeroth-order-a818c2/2606.05516v1-dominant-layer-zo-a-single-layer-dominates-zeroth-order-fine-tuning-of-llms)（主导层 ZO：单层主导大语言模型的零阶微调）
   - **推荐理由**：Dominant-Layer ZO 给出“单层主导”这一反直觉但极简的发现，能帮助重新审视层选择与查询预算分配的价值。
   - **信息与链接**：`Arxiv2606` · 2026-06-03 · 评分 9.0 · [原文](https://openreview.net/forum?id=LEaZsZB1xF) / [PDF](https://arxiv.org/pdf/2606.05516v1)

10. [CurvZO: Adaptive Curvature-Guided Sparse Zeroth-Order Optimization for Efficient LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2603.21725v1-curvzo-adaptive-curvature-guided-sparse-zeroth-order-optimization-for-efficient-llm-fine-tuning)（CurvZO：面向高效LLM微调的自适应曲率引导稀疏零阶优化）
   - **推荐理由**：CurvZO 从标量反馈在线估计曲率并驱动稀疏坐标采样，是稀疏扰动与曲率引导交叉的代表，适合专题深入。
   - **信息与链接**：`Arxiv2603` · 2026-03-23 · 评分 10.0 · [PDF](https://openreview.net/pdf/b14bc1ffc30b2530c9b9ee7f5ce2312a4d67e58f.pdf) / [原文](https://openreview.net/forum?id=L35b2JZ8gS) / [PDF](https://arxiv.org/pdf/2603.21725v1)

11. [Powering Up Zeroth-Order Training via Subspace Gradient Orthogonalization](/20251206-20261205-starter-zeroth-order-a818c2/2602.17155v2-powering-up-zeroth-order-training-via-subspace-gradient-orthogonalization)（通过子空间梯度正交化提升零阶训练）
   - **推荐理由**：ZO-Muon 把子空间投影与谱正交化统一，提供零阶与 Muon 式优化器结合的前沿视角，适合关注优化器设计的读者。
   - **信息与链接**：`Arxiv2602` · 2026-02-19 · 评分 9.0 · [PDF](https://arxiv.org/pdf/2602.17155v2)

12. [AR1-ZO: Topology-Aware Rank-1 Zeroth-Order Queries for High-Rank LoRA Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2605.19767v1-ar1-zo-topology-aware-rank-1-zeroth-order-queries-for-high-rank-lora-fine-tuning)（AR1-ZO：面向高秩LoRA微调的拓扑感知秩-1零阶查询）
   - **推荐理由**：AR1-ZO 从测量拓扑角度重新解释 LoRA 高秩零阶微调的秩悖论，适合已熟悉 LoRA 与零阶结合的读者深入。
   - **信息与链接**：`Arxiv2605` · 2026-05-19 · 评分 10.0 · [原文](https://openreview.net/forum?id=7eOsaBX3qO) / [PDF](https://arxiv.org/pdf/2605.19767v1)

13. [MobiZO: Enabling Efficient LLM Fine-Tuning at the Edge via Inference Engines](/conference/emnlp-2025/anthology-2025emnlp-main1022-mobizo-enabling-efficient-llm-fine-tuning-at-the-edge-via-inference-engines)（MobiZO：通过推理引擎实现边缘端高效 LLM 微调）
   - **推荐理由**：MobiZO 展示推理引擎上的端侧零阶微调工程实现，是把前述算法落到真实部署约束的重要专题阅读。
   - **信息与链接**：`EMNLP25` · 2025 · 评分 9.0 · [PDF](https://aclanthology.org/2025.emnlp-main.1022.pdf) / [原文](https://aclanthology.org/2025.emnlp-main.1022/)

14. [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main271-quzo-quantized-zeroth-order-fine-tuning-for-large-language-models)（QuZO：面向大语言模型的量化零阶微调）
   - **推荐理由**：QuZO 讨论低精度前向下的零阶微调与随机舍入，补足量化场景中有限差分连续性被破坏这一关键边界。
   - **信息与链接**：`EMNLP25` · 2025 · 评分 9.0 · [PDF](https://aclanthology.org/2025.emnlp-main.271.pdf) / [原文](https://aclanthology.org/2025.emnlp-main.271/)

15. [Learning Dynamics of Zeroth-Order Optimization: A Kernel Perspective](/20251206-20261205-starter-zeroth-order-a818c2/2605.03373v1-learning-dynamics-of-zeroth-order-optimization-a-kernel-perspective)（零阶优化的学习动力学：核视角）
   - **推荐理由**：核视角工作解释零阶为何能在高维奏效，放在最后阅读可用统一理论回看前面所有方法的方差与维度问题。
   - **信息与链接**：`Arxiv2605` · 2026-05-05 · 评分 8.0 · [PDF](https://arxiv.org/pdf/2605.03373v1) / [PDF](https://openreview.net/pdf/e8efb98284e2678fc1cf50648cea005ad0dabe80.pdf) / [原文](https://openreview.net/forum?id=UTIylOfVUb)

---

## 完整论文目录

> 缺失会议库存：eccv 2025、emnlp 2026

### 精读区（50 篇）

1. [MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main432-muzo-leveraging-multiple-queries-and-momentum-for-zeroth-order-fine-tuning-of-large-language-models)（`EMNLP25` · 10.0分）
   - MUZO：利用多重查询与动量进行大语言模型零阶微调
   - 免反向传播的多次查询方差缩减零阶大模型微调
2. [Zeroth-Order Fine-Tuning of LLMs with Transferable Static Sparsity](/conference/iclr-2025/openreview-iclr-2025-myyzr50xbh-zeroth-order-fine-tuning-of-llms-with-transferable-static-sparsity)（`ICLR25` · 10.0分）
   - 基于可迁移静态稀疏性的大语言模型零阶微调
   - 仅前向零阶微调，结合静态稀疏与量化降低显存
3. [Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning](/conference/neurips-2025/openreview-neurips-2025-tjw0acu3nl-sparse-mezo-less-parameters-for-better-performance-in-zeroth-order-llm-fine-tuning)（`NeurIPS25` · 10.0分）
   - Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能
   - 稀疏MeZO通过稀疏参数子集降低零阶估计误差，实现仅前向的LLM微调
4. [Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures](/conference/iclr-2025/openreview-iclr-2025-9bivepgmww-enhancing-zeroth-order-fine-tuning-for-language-models-with-low-rank-structures)（`ICLR25` · 9.0分）
   - 利用低秩结构增强语言模型的零阶微调
   - 低秩零阶梯度估计用于免激活存储的大模型微调
5. [Bilevel ZOFO: Efficient LLM Fine-Tuning and Meta-Training](/conference/neurips-2025/openreview-neurips-2025-v6vbk4t8vb-bilevel-zofo-efficient-llm-fine-tuning-and-meta-training)（`NeurIPS25` · 9.0分）
   - Bilevel ZOFO：高效的大语言模型微调与元训练
   - 仅用前向传播的双层零阶大模型微调，并结合参数高效调优
6. [PaZO: Preconditioned Accelerated Zeroth-Order Optimization for Fine-Tuning LLMs](/conference/neurips-2025/openreview-neurips-2025-b2iu6qoofo-pazo-preconditioned-accelerated-zeroth-order-optimization-for-fine-tuning-llms)（`NeurIPS25` · 9.0分）
   - PaZO：用于大语言模型微调的预条件加速零阶优化
   - 面向大模型微调的预条件加速零阶优化
7. [Harmony in Divergence: Towards Fast, Accurate, and Memory-efficient Zeroth-order LLM Fine-tuning](/conference/neurips-2025/openreview-neurips-2025-rx6m16by6l-harmony-in-divergence-towards-fast-accurate-and-memory-efficient-zeroth-order-llm-fine-tuning)（`NeurIPS25` · 9.0分）
   - 分歧中的和谐：迈向快速、准确且内存高效的零阶 LLM 微调
   - 仅前向零阶大模型微调，避免反向传播以节省显存
8. [PseuZO: Pseudo-Zeroth-Order Algorithm for Training Deep Neural Networks](/conference/neurips-2025/openreview-neurips-2025-tm4chbd7kd-pseuzo-pseudo-zeroth-order-algorithm-for-training-deep-neural-networks)（`NeurIPS25` · 9.0分）
   - PseuZO：训练深度神经网络的伪零阶算法
   - 伪零阶框架缓解维度相关方差，实现显存高效的大模型微调
9. [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main271-quzo-quantized-zeroth-order-fine-tuning-for-large-language-models)（`EMNLP25` · 9.0分）
   - QuZO：面向大语言模型的量化零阶微调
   - 量化零阶框架仅用低精度前向传播微调大语言模型
10. [Second-Order Fine-Tuning without Pain for LLMs: A Hessian Informed Zeroth-Order Optimizer](/conference/iclr-2025/openreview-iclr-2025-beqi61ibue-second-order-fine-tuning-without-pain-for-llms-a-hessian-informed-zeroth-order-optimizer)（`ICLR25` · 9.0分）
   - 大语言模型的无痛二阶微调：一种Hessian信息引导的零阶优化器
   - Hessian引导零阶优化器扩展MeZO用于大模型微调
11. [MaZO: Masked Zeroth-Order Optimization for Multi-Task Fine-Tuning of Large Language Models](/conference/emnlp-2025/anthology-2025emnlp-main935-mazo-masked-zeroth-order-optimization-for-multi-task-fine-tuning-of-large-language-models)（`EMNLP25` · 9.0分）
   - MaZO：面向大语言模型多任务微调的掩码零阶优化
   - 面向多任务大模型微调的掩码零阶优化，无需反向传播
12. [HELENE: Hessian Layer-wise Clipping and Gradient Annealing for Accelerating Fine-tuning LLM with Zeroth-order Optimization](/conference/emnlp-2025/anthology-2025emnlp-main1323-helene-hessian-layer-wise-clipping-and-gradient-annealing-for-accelerating-fine-tuning-llm-with-zeroth-order-optimization)（`EMNLP25` · 9.0分）
   - HELENE：Hessian逐层裁剪与梯度退火用于零阶优化加速LLM微调
   - 基于MeZO的零阶优化器，用对角Hessian预条件与逐层裁剪加速收敛
13. [MobiZO: Enabling Efficient LLM Fine-Tuning at the Edge via Inference Engines](/conference/emnlp-2025/anthology-2025emnlp-main1022-mobizo-enabling-efficient-llm-fine-tuning-at-the-edge-via-inference-engines)（`EMNLP25` · 9.0分）
   - MobiZO：通过推理引擎实现边缘端高效 LLM 微调
   - 零阶LLM微调，用多次前向传播近似梯度
14. [Visualising Policy-Reward Interplay to Inform Zeroth-Order Preference Optimisation of Large Language Models](/conference/acl-2025/anthology-2025findings-acl897-visualising-policy-reward-interplay-to-inform-zeroth-order-preference-optimisation-of-large-language-models)（`ACL25` · 9.0分）
   - 可视化策略与奖励模型的交互以指导大语言模型的零阶偏好优化
   - 使用函数评估替代梯度的LLM零阶偏好优化
15. [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](/20251206-20261205-starter-zeroth-order-a818c2/2612.03361v1-stabilizing-zeroth-order-fine-tuning-of-mixture-of-experts-via-one-sided-estimation-and-expert-replay)（`Arxiv2612` · 9.0分）
   - 通过单侧估计与专家重放稳定混合专家模型的零阶微调
   - 通过前向损失查询进行大模型零阶微调并采用单侧估计
16. [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](/20261106-20261205/2611.28476v1-pams-preconditioned-activation-metric-subspace-for-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - PAMS：面向零阶大语言模型微调的预条件激活度量子空间
   - 利用激活度量子空间重加权扰动方差的零阶大模型微调
17. [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](/20261106-20261205/2611.16317v1-wanda-guided-sparse-perturbations-for-efficient-zeroth-order-optimization)（`Arxiv2611` · 9.0分）
   - Wanda引导的稀疏扰动用于高效零阶优化
   - 稀疏零阶扰动提升大模型微调梯度估计
18. [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2611.10792v1-zeroth-order-riemannian-optimization-on-fixed-rank-manifolds-for-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - 面向LLM微调的固定秩流形上的零阶黎曼优化
   - 面向大模型微调的固定秩流形低秩零阶优化
19. [ENGINE: Endogenous Variational MultiScale Optimization for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2611.03293v1-engine-endogenous-variational-multiscale-optimization-for-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - ENGINE：面向零阶大语言模型微调的内生变分多尺度优化
   - 打破全空间高方差与子空间信息丢失权衡的零阶大模型微调
20. [StructZO: Structured Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2610.16451v1-structzo-structured-zeroth-order-optimization-for-memory-efficient-llm-fine-tuning)（`Arxiv2610` · 10.0分）
   - StructZO：面向内存高效大语言模型微调的结构化零阶优化
   - 仅前向结构化零阶优化用于大模型显存高效微调
21. [Zeroth-Order Fine-Tuning of LLMs in Learnable Low-Rank Subspaces](/20260907-20261205-90-zeroth-order/2610.15225v1-zeroth-order-fine-tuning-of-llms-in-learnable-low-rank-subspaces)（`Arxiv2610` · 10.0分）
   - 可学习低秩子空间中的大语言模型零阶微调
   - 在可学习低秩子空间中进行仅前向零阶大模型微调并引入子空间动量
22. [Sample-Adaptive Zeroth-Order Post-Training](/20260907-20261205-90-zeroth-order/2610.12566v1-sample-adaptive-zeroth-order-post-training)（`Arxiv2610` · 9.0分）
   - 样本自适应的零阶后训练
   - 通过查询分配降低估计方差的样本自适应零阶优化
23. [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2609.35257v1-aim-zo-activation-informed-subspace-maintenance-for-zeroth-order-llm-fine-tuning)（`Arxiv2609` · 10.0分）
   - AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护
   - 仅前向零阶微调，采用激活信息引导的子空间扰动
24. [SubZero+: Efficient Zeroth-Order LLM Fine-Tuning via Large Learning Rates](/20251206-20261205-starter-zeroth-order-a818c2/2608.15665v1-subzero-efficient-zeroth-order-llm-fine-tuning-via-large-learning-rates)（`Arxiv2608` · 10.0分）
   - SubZero+：通过大学习率实现高效的零阶LLM微调
   - 低秩子空间多查询方差缩减的零阶大模型微调
25. [Noise-Aware Shrinkage for Differentially Private Zeroth-Order Fine-Tuning of Large Language Models](/20251206-20261205-starter-zeroth-order-a818c2/2608.03277v1-noise-aware-shrinkage-for-differentially-private-zeroth-order-fine-tuning-of-large-language-models)（`Arxiv2608` · 9.0分）
   - 面向大语言模型差分隐私零阶微调的噪声感知收缩方法
   - 仅用前向评估进行差分隐私零阶大模型微调并自适应收缩噪声更新
26. [ZO-Act: Efficient Zeroth-Order Fine-Tuning via One-Shot Activation-Informed Low-Rank Subspaces](/20251206-20261205-starter-zeroth-order-a818c2/2607.01125v1-zo-act-efficient-zeroth-order-fine-tuning-via-one-shot-activation-informed-low-rank-subspaces)（`Arxiv2607` · 9.0分）
   - ZO-Act：通过一次性激活信息低秩子空间的高效零阶微调
   - 将扰动限制在激活导出的低秩子空间、仅用前向损失的零阶微调
27. [Zero-order Parameter-free Optimization for LMO-based Methods: Novel Approach for Efficient Fine-tuning](/20251206-20261205-starter-zeroth-order-a818c2/2606.14970v2-zero-order-parameter-free-optimization-for-lmo-based-methods-novel-approach-for-efficient-fine-tuning)（`Arxiv2606` · 9.0分）
   - 面向基于LMO方法的零阶无参数优化：一种高效微调的新方法
   - 面向显存高效LLM微调的零阶无参数优化，避免反向传播开销
28. [Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs](/20251206-20261205-starter-zeroth-order-a818c2/2606.05516v1-dominant-layer-zo-a-single-layer-dominates-zeroth-order-fine-tuning-of-llms)（`Arxiv2606` · 9.0分）
   - 主导层 ZO：单层主导大语言模型的零阶微调
   - 仅用前向传播的零阶大模型微调，由单层主导
29. [GRZO: Group-Relative Zeroth-Order Optimization for Large Language Model Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2606.02857v2-grzo-group-relative-zeroth-order-optimization-for-large-language-model-fine-tuning)（`Arxiv2606` · 10.0分）
   - GRZO：用于大语言模型微调的分组相对零阶优化
   - 降低零阶梯度估计方差，收敛界优于MeZO
30. [AR1-ZO: Topology-Aware Rank-1 Zeroth-Order Queries for High-Rank LoRA Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2605.19767v1-ar1-zo-topology-aware-rank-1-zeroth-order-queries-for-high-rank-lora-fine-tuning)（`Arxiv2605` · 10.0分）
   - AR1-ZO：面向高秩LoRA微调的拓扑感知秩-1零阶查询
   - 将零阶查询与LoRA适配器结合，用秩一原子扰动实现低显存微调
31. [Compander-Aligned Query Geometry for Quantized Zeroth-Order Optimization](/20251206-20261205-starter-zeroth-order-a818c2/2605.10673v1-compander-aligned-query-geometry-for-quantized-zeroth-order-optimization)（`Arxiv2605` · 9.0分）
   - 面向量化零阶优化的压扩器对齐查询几何
   - 量化零阶查询几何，服务仅前向的显存高效适配
32. [On Adaptivity in Zeroth-Order Optimization](/20251206-20261205-starter-zeroth-order-a818c2/2605.03869v1-on-adaptivity-in-zeroth-order-optimization)（`Arxiv2605` · 9.0分）
   - 论零阶优化中的自适应性
   - 分析面向内存受限大模型微调的自适应零阶优化并提出单标量自适应 MEAZO
33. [Universally Empowering Zeroth-Order Optimization via Adaptive Layer-wise Sampling](/20251206-20261205-starter-zeroth-order-a818c2/2604.18264v1-universally-empowering-zeroth-order-optimization-via-adaptive-layer-wise-sampling)（`Arxiv2604` · 9.0分）
   - 通过自适应逐层采样普适地增强零阶优化
   - 面向零阶LLM微调的自适应逐层采样，降低估计方差与训练墙钟时间
34. [CurvZO: Adaptive Curvature-Guided Sparse Zeroth-Order Optimization for Efficient LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2603.21725v1-curvzo-adaptive-curvature-guided-sparse-zeroth-order-optimization-for-efficient-llm-fine-tuning)（`Arxiv2603` · 10.0分）
   - CurvZO：面向高效LLM微调的自适应曲率引导稀疏零阶优化
   - 曲率引导的稀疏零阶更新以缓解高方差与收敛慢
35. [Powering Up Zeroth-Order Training via Subspace Gradient Orthogonalization](/20251206-20261205-starter-zeroth-order-a818c2/2602.17155v2-powering-up-zeroth-order-training-via-subspace-gradient-orthogonalization)（`Arxiv2602` · 9.0分）
   - 通过子空间梯度正交化提升零阶训练
   - 子空间投影降低零阶方差，梯度正交化提升查询效率，用于省显存微调
36. [Zero-Order Optimization for LLM Fine-Tuning via Learnable Direction Sampling](/20251206-20261205-starter-zeroth-order-a818c2/2602.13659v1-zero-order-optimization-for-llm-fine-tuning-via-learnable-direction-sampling)（`Arxiv2602` · 9.0分）
   - 基于可学习方向采样的LLM微调零阶优化
   - 面向零阶大模型微调的可学习方向采样策略以降低方差
37. [AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.17261v4-agzo-activation-guided-zeroth-order-optimization-for-llm-fine-tuning)（`Arxiv2601` · 10.0分）
   - AGZO：用于 LLM 微调的激活引导零阶优化
   - 仅前向零阶大模型微调，利用激活引导子空间扰动
38. [Hi-ZFO: Hierarchical Zeroth- and First-Order LLM Fine-Tuning via Importance-Guided Tensor Selection](/20251206-20261205-starter-zeroth-order-a818c2/2601.05501v1-hi-zfo-hierarchical-zeroth--and-first-order-llm-fine-tuning-via-importance-guided-tensor-selection)（`Arxiv2601` · 9.0分）
   - Hi-ZFO：通过重要性引导张量选择的分层零阶与一阶LLM微调
   - 面向生成任务的零阶与一阶混合LLM微调，缓解零阶估计方差
39. [Steering the Noise: Turning Random Perturbations into Effective Descent for Memory-Efficient LLM Fine-Tuning](/20251206-20261205-starter-zeroth-order-a818c2/2601.04710v2-steering-the-noise-turning-random-perturbations-into-effective-descent-for-memory-efficient-llm-fine-tuning)（`Arxiv2601` · 10.0分）
   - 引导噪声：将随机扰动转化为面向内存高效 LLM 微调的有效下降方向
   - 零阶大模型微调，通过扰动筛选降低梯度估计方差
40. [Robust and Efficient Zeroth-Order LLM Fine-Tuning via Adaptive Bayesian Subspace Optimizer](/20251206-20261205-starter-zeroth-order-a818c2/2601.01452v4-robust-and-efficient-zeroth-order-llm-fine-tuning-via-adaptive-bayesian-subspace-optimizer)（`Arxiv2601` · 10.0分）
   - 基于自适应贝叶斯子空间优化器的鲁棒高效零阶LLM微调
   - 贝叶斯子空间零阶优化器，降低大模型微调中的估计方差
41. [Refining Adaptive Zeroth-Order Optimization at Ease](/conference/icml-2025/openreview-icml-2025-npiibrg361-refining-adaptive-zeroth-order-optimization-at-ease)（`ICML25` · 8.0分）
   - 轻松改进自适应零阶优化
   - 利用一阶矩方差缩减与二阶矩修正改进自适应零阶优化
42. [Natural Perturbations for Black-box Training of Neural Networks by Zeroth-Order Optimization](/conference/icml-2025/openreview-icml-2025-ulaq9gmjlo-natural-perturbations-for-black-box-training-of-neural-networks-by-zeroth-order-optimization)（`ICML25` · 8.0分）
   - 基于零阶优化的神经网络黑箱训练中的自然扰动
   - 零阶黑盒训练与熵最大化自然扰动采样
43. [On the Optimal Construction of Unbiased Gradient Estimators for Zeroth-Order Optimization](/conference/neurips-2025/openreview-neurips-2025-rvt1gk60nt-on-the-optimal-construction-of-unbiased-gradient-estimators-for-zeroth-order-optimization)（`NeurIPS25` · 8.0分）
   - 关于零阶优化中无偏梯度估计器的最优构造
   - 构造无偏零阶梯度估计器并优化方差与扰动尺度
44. [Towards Efficient Low-Order Hybrid Optimizer for Language Model Fine-Tuning](/conference/aaai-2025/aaai-2025-34530-towards-efficient-low-order-hybrid-optimizer-for-language-model-fine-tuning)（`AAAI25` · 8.0分）
   - 面向语言模型微调的高效低阶混合优化器
   - 融合零阶与一阶优化器进行大模型微调并比较相对 MeZO 的显存与精度权衡
45. [Revisiting Zeroth-Order Optimization: Minimum-Variance Two-Point Estimators and Directionally Aligned Perturbations](/conference/iclr-2025/openreview-iclr-2025-ywfosit9ik-revisiting-zeroth-order-optimization-minimum-variance-two-point-estimators-and-directionally-aligned-perturbations)（`ICLR25` · 8.0分）
   - 重新审视零阶优化：最小方差两点估计器与方向对齐扰动
   - 推导最小方差两点零阶估计器，并提出方向对齐的扰动分布
46. [Lower Bounds for Smooth Nonconvex Zeroth-Order Optimization: The Price of Determinism under Low Curvature Trace](/20260907-20261205-90-zeroth-order/2610.27550v2-lower-bounds-for-smooth-nonconvex-zeroth-order-optimization-the-price-of-determinism-under-low-curvature-trace)（`Arxiv2610` · 8.0分）
   - 光滑非凸零阶优化的下界：低曲率迹下确定性的代价
   - 低曲率迹条件下随机与确定性零阶方法的复杂度下界，动机来自大模型零阶微调
47. [Learning Dynamics of Zeroth-Order Optimization: A Kernel Perspective](/20251206-20261205-starter-zeroth-order-a818c2/2605.03373v1-learning-dynamics-of-zeroth-order-optimization-a-kernel-perspective)（`Arxiv2605` · 8.0分）
   - 零阶优化的学习动力学：核视角
   - 用经验神经正切核解释零阶优化为何能微调十亿参数大模型
48. [Zeroth-Order Optimization at the Edge of Stability](/20251206-20261205-starter-zeroth-order-a818c2/2604.14669v2-zeroth-order-optimization-at-the-edge-of-stability)（`Arxiv2604` · 8.0分）
   - 稳定性边缘处的零阶优化
   - 零阶两点估计器在深度学习中的稳定性与步长理论
49. [New Hybrid Fine-Tuning Paradigm for LLMs: Algorithm Design and Convergence Analysis Framework](/20251206-20261205-starter-zeroth-order-a818c2/2604.09940v1-new-hybrid-fine-tuning-paradigm-for-llms-algorithm-design-and-convergence-analysis-framework)（`Arxiv2604` · 8.0分）
   - 面向大语言模型的新型混合微调范式：算法设计与收敛性分析框架
   - 混合框架以零阶与一阶联合更新LLM与PEFT模块，并给出收敛分析
50. [Model Evolution Under Zeroth-Order Optimization: A Neural Tangent Kernel Perspective](/20251206-20261205-starter-zeroth-order-a818c2/2603.21169v1-model-evolution-under-zeroth-order-optimization-a-neural-tangent-kernel-perspective)（`Arxiv2603` · 8.0分）
   - 零阶优化下的模型演化：神经切线核视角
   - 刻画仅前向零阶训练动力学与扰动矩的神经零阶核理论
