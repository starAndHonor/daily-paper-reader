# zeroth-order · 90天

<div class="dpr-topic-result-actions"><button type="button" class="arxiv-tool-btn" data-topic-copy="docs/20260907-20261205-90-zeroth-order/papers.md">复制完整清单</button> <a class="arxiv-tool-btn" href="docs/20260907-20261205-90-zeroth-order/papers.md" download data-no-router>下载 Markdown 清单</a></div>

- **研究方向**：使用仅前向梯度估计、无需反向传播的大语言模型零阶微调，包括 MeZO 及其扩展，涵盖方差缩减、扰动尺度自适应、查询高效梯度估计、低秩/稀疏/分块/子空间扰动、与 LoRA/适配器等参数高效方法结合，以及零阶与一阶微调在收敛性、任务性能、显存、前向评估次数和训练时间方面的比较。
- **覆盖范围**：arXiv 2026-09-07 ~ 2026-12-05
- **精选论文**：共 31 篇（精读 22 篇 · 速读 9 篇）

## 完整论文目录

### 精读区（22 篇）

1. [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](/20260907-20261205-90-zeroth-order/2612.03361v1-stabilizing-zeroth-order-fine-tuning-of-mixture-of-experts-via-one-sided-estimation-and-expert-replay)（`Arxiv2612` · 9.0分）
   - 通过单侧估计与专家回放稳定混合专家模型的零阶微调
   - 面向MoE大模型、仅用前向损失查询的零阶微调
2. [Understanding Clipping In Zeroth-Order Optimization](/20260907-20261205-90-zeroth-order/2611.33062v1-understanding-clipping-in-zeroth-order-optimization)（`Arxiv2611` · 9.0分）
   - 理解零阶优化中的裁剪
   - 系统研究大模型零阶微调中两点梯度估计的裁剪机制
3. [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](/20261106-20261205/2611.28476v1-pams-preconditioned-activation-metric-subspace-for-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - PAMS：面向零阶大语言模型微调的预条件激活度量子空间
   - 基于前向激活的大模型零阶微调，采用结构化子空间扰动与方差重加权
4. [Contrastive Activation-Guided Zeroth-Order Preference Optimisation for Memory-Efficient LLM Alignment](/20261106-20261205/2611.20635v1-contrastive-activation-guided-zeroth-order-preference-optimisation-for-memory-efficient-llm-alignment)（`Arxiv2611` · 9.0分）
   - 面向内存高效 LLM 对齐的对比激活引导零阶偏好优化
   - 结合低秩搜索子空间的零阶偏好优化与显存高效
5. [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](/20261106-20261205/2611.16317v1-wanda-guided-sparse-perturbations-for-efficient-zeroth-order-optimization)（`Arxiv2611` · 9.0分）
   - Wanda引导的稀疏扰动用于高效零阶优化
   - WIS-MeZO 稀疏扰动扩展 MeZO 用于大模型微调
6. [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2611.10792v1-zeroth-order-riemannian-optimization-on-fixed-rank-manifolds-for-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - 面向LLM微调的固定秩流形零阶黎曼优化
   - 面向大模型微调的零阶低秩流形更新，无需反向传播
7. [ENGINE: Endogenous Variational MultiScale Optimization for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2611.03293v1-engine-endogenous-variational-multiscale-optimization-for-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 9.0分）
   - ENGINE：面向零阶大语言模型微调的内生变分多尺度优化
   - 方差缩减的零阶LLM微调
8. [Lower Bounds for Smooth Nonconvex Zeroth-Order Optimization: The Price of Determinism under Low Curvature Trace](/20260907-20261205-90-zeroth-order/2610.27550v2-lower-bounds-for-smooth-nonconvex-zeroth-order-optimization-the-price-of-determinism-under-low-curvature-trace)（`Arxiv2610` · 9.0分）
   - 光滑非凸零阶优化的下界：低曲率迹下确定性的代价
   - 低曲率迹下零阶优化下界，解释随机零阶在LLM微调中的可扩展性
9. [StructZO: Structured Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2610.16451v1-structzo-structured-zeroth-order-optimization-for-memory-efficient-llm-fine-tuning)（`Arxiv2610` · 9.0分）
   - StructZO：面向内存高效大语言模型微调的结构化零阶优化
   - 面向显存高效LLM微调的结构化零阶优化
10. [Zeroth-Order Fine-Tuning of LLMs in Learnable Low-Rank Subspaces](/20260907-20261205-90-zeroth-order/2610.15225v1-zeroth-order-fine-tuning-of-llms-in-learnable-low-rank-subspaces)（`Arxiv2610` · 10.0分）
   - 可学习低秩子空间中的大语言模型零阶微调
   - 仅前向零阶微调结合可学习低秩子空间并缓解方差
11. [Sample-Adaptive Zeroth-Order Post-Training](/20260907-20261205-90-zeroth-order/2610.12566v1-sample-adaptive-zeroth-order-post-training)（`Arxiv2610` · 10.0分）
   - 样本自适应的零阶后训练
   - 样本自适应零阶优化，降低大模型微调中的估计方差
12. [Probe-Space Preconditioning for Fast and Stable Zero-Order Training](/20260907-20261205-90-zeroth-order/2609.38095v1-probe-space-preconditioning-for-fast-and-stable-zero-order-training)（`Arxiv2609` · 9.0分）
   - 面向快速稳定零阶训练的探针空间预条件
   - 匹配显存与算力配置下零阶训练与反向传播的对比
13. [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2609.35257v1-aim-zo-activation-informed-subspace-maintenance-for-zeroth-order-llm-fine-tuning)（`Arxiv2609` · 9.0分）
   - AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护
   - 将零阶扰动限制在激活感知低维子空间的大模型微调
14. [TerMeZO: Ternary Sparse Zeroth-Order Optimization for Fine-tuning BitNet Models at the Edge](/20260907-20261205-90-zeroth-order/2609.33548v1-termezo-ternary-sparse-zeroth-order-optimization-for-fine-tuning-bitnet-models-at-the-edge)（`Arxiv2609` · 9.0分）
   - TerMeZO：用于在边缘端微调 BitNet 模型的三值稀疏零阶优化
   - MeZO 扩展，三值感知的稀疏零阶微调
15. [MpSub: A Momentum &#36;p&#36;-Dimensional Subspace Trust-Region Method for Derivative-Free Fine-Tuning of Large Language Models](/20260907-20261205-90-zeroth-order/2609.07666v1-mpsub-a-momentum-p-dimensional-subspace-trust-region-method-for-derivative-free-fine-tuning-of-large-language-models)（`Arxiv2609` · 9.0分）
   - MpSub：一种用于大语言模型无导数微调的动量 &#36;p&#36; 维子空间信赖域方法
   - 面向LLM的无导数零阶子空间微调
16. [AutoClip-DPZO: Practical Private Clipping Selection for Differentially Private Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2611.30352v1-autoclip-dpzo-practical-private-clipping-selection-for-differentially-private-zeroth-order-llm-fine-tuning)（`Arxiv2611` · 8.0分）
   - AutoClip-DPZO：面向差分隐私零阶大语言模型微调的实用隐私裁剪选择
   - 差分隐私零阶大模型微调，仅前向梯度估计
17. [Spherical-Design Oracles for Zeroth-Order Optimisation: Deterministic, Variance-Free Gradient Estimation](/20260907-20261205-90-zeroth-order/2610.24373v1-spherical-design-oracles-for-zeroth-order-optimisation-deterministic-variance-free-gradient-estimation)（`Arxiv2610` · 8.0分）
   - 用于零阶优化的球面设计预言机：确定性、无方差的梯度估计
   - 确定性无方差的零阶梯度估计与收敛性分析
18. [ZOIF: Zeroth-Order Influence Function Estimation for LLM Data Selection Using Only Forward Passes](/20260907-20261205-90-zeroth-order/2610.15336v1-zoif-zeroth-order-influence-function-estimation-for-llm-data-selection-using-only-forward-passes)（`Arxiv2610` · 8.0分）
   - ZOIF：仅使用前向传播的LLM数据选择零阶影响函数估计
   - 仅用前向传播的零阶影响函数估计，无需反向传播
19. [Federated Zeroth-Order Optimization with Direction Aggregation and Variance Reduction](/20260907-20261205-90-zeroth-order/2610.11821v1-federated-zeroth-order-optimization-with-direction-aggregation-and-variance-reduction)（`Arxiv2610` · 8.0分）
   - 基于方向聚合与方差缩减的联邦零阶优化
   - 通过方向聚合实现方差缩减的零阶优化
20. [Scaling Zero-Order Pretraining through Model Sharding](/20260907-20261205-90-zeroth-order/2609.37899v1-scaling-zero-order-pretraining-through-model-sharding)（`Arxiv2609` · 8.0分）
   - 通过模型分片扩展零阶预训练
   - 无需反向传播的零阶SPSA训练，用模型分片抑制扰动方差
21. [ZOCheck: CPU-Shadow Checkpointing for Zeroth-Order LLM Fine-Tuning](/20260907-20261205-90-zeroth-order/2609.27189v1-zocheck-cpu-shadow-checkpointing-for-zeroth-order-llm-fine-tuning)（`Arxiv2609` · 8.0分）
   - ZOCheck：用于零阶 LLM 微调的 CPU 影子检查点机制
   - 零阶大模型微调的容错训练系统
22. [Adaptively Incorporating Directional Hints into Zeroth-Order Optimization](/20260907-20261205-90-zeroth-order/2609.08277v1-adaptively-incorporating-directional-hints-into-zeroth-order-optimization)（`Arxiv2609` · 8.0分）
   - 自适应地将方向性提示融入零阶优化
   - 控制变量零阶估计器降低梯度估计方差

### 速读区（9 篇）

1. [Distributed Zeroth-Order Composite Finite-Sum Optimization via Incremental Variance Reduction](/20260907-20261205-90-zeroth-order/2610.41615v1-distributed-zeroth-order-composite-finite-sum-optimization-via-incremental-variance-reduction)（`Arxiv2610` · 7.0分）
   - 基于增量方差缩减的分布式零阶复合有限和优化
   - 仅用函数取值的方差缩减零阶优化
2. [Approaching Backpropagation Accuracy with Weight Perturbation on MNIST](/20260907-20261205-90-zeroth-order/2610.21665v1-approaching-backpropagation-accuracy-with-weight-perturbation-on-mnist)（`Arxiv2610` · 7.0分）
   - 在 MNIST 上利用权重扰动逼近反向传播精度
   - 权重扰动用随机参数扰动估计更新方向，无需反向传播
3. [On Global Joint Lower Bounds in Zeroth-Order Nonconvex Optimization](/20260907-20261205-90-zeroth-order/2610.19652v1-on-global-joint-lower-bounds-in-zeroth-order-nonconvex-optimization)（`Arxiv2610` · 7.0分）
   - 关于零阶非凸优化中的全局联合下界
   - 零阶非凸优化的维度相关下界
4. [How Low Can You Go: Fine-Tuning LLMs with Bayesian Optimization (LlMBO)](/20260907-20261205-90-zeroth-order/2610.18504v1-how-low-can-you-go-fine-tuning-llms-with-bayesian-optimization-llmbo)（`Arxiv2610` · 7.0分）
   - 能低到什么程度：使用贝叶斯优化微调大语言模型（LlMBO）
   - 仅用少量参数、基于贝叶斯优化的无梯度低显存大模型微调
5. [Adaptive two-points zero-order accelerated methods for stochastic convex optimization problems](/20260907-20261205-90-zeroth-order/2610.15202v1-adaptive-two-points-zero-order-accelerated-methods-for-stochastic-convex-optimization-problems)（`Arxiv2610` · 7.0分）
   - 随机凸优化问题的自适应两点零阶加速方法
   - 两点零阶方法与自适应平滑半径及收敛速率
6. [A Parameter-Free Zeroth-Order Method with Covariance Matrix Adaptation and Effective Dimension](/20260907-20261205-90-zeroth-order/2609.38561v1-a-parameter-free-zeroth-order-method-with-covariance-matrix-adaptation-and-effective-dimension)（`Arxiv2609` · 7.0分）
   - 一种基于协方差矩阵自适应和有效维度的无参数零阶方法
   - 零阶优化中用梯度估计构造协方差进行各向异性随机扰动采样
7. [Minimax Call Complexity, Rounds and Admissible Noise in Zeroth-Order Optimization of Highly Smooth Functions](/20260907-20261205-90-zeroth-order/2610.05517v1-minimax-call-complexity-rounds-and-admissible-noise-in-zeroth-order-optimization-of-highly-smooth-functions)（`Arxiv2610` · 6.0分）
   - 高度光滑函数零阶优化中的极小极大调用复杂度、轮数与容许噪声
   - 零阶优化的调用复杂度、轮数与可容许噪声
8. [Lower Bounds For Gradient-Free Convex Optimization And Convex-Concave Saddle-Point Problems](/20260907-20261205-90-zeroth-order/2610.00345v1-lower-bounds-for-gradient-free-convex-optimization-and-convex-concave-saddle-point-problems)（`Arxiv2610` · 6.0分）
   - 无梯度凸优化与凸-凹鞍点问题的下界
   - 高维无梯度优化的查询复杂度下界
9. [Gradient-Free Methods for Stochastic Convex Optimization with Stochastic Functional Constraints](/20260907-20261205-90-zeroth-order/2609.35946v3-gradient-free-methods-for-stochastic-convex-optimization-with-stochastic-functional-constraints)（`Arxiv2609` · 6.0分）
   - 带随机函数约束的随机凸优化无梯度方法
   - 无梯度两点评估优化及复杂度保证
