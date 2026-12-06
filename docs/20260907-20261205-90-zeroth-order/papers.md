# zeroth-order · 90天

以下为本次精选论文最终清单，按相关性评分降序排列。

- **研究需求**：使用仅前向梯度估计、无需反向传播的大语言模型零阶微调，包括 MeZO 及其扩展，涵盖方差缩减、扰动尺度自适应、查询高效梯度估计、低秩/稀疏/分块/子空间扰动、与 LoRA/适配器等参数高效方法结合，以及零阶与一阶微调在收敛性、任务性能、显存、前向评估次数和训练时间方面的比较。
- **覆盖范围**：arXiv 2026-09-07 ~ 2026-12-05

## 精读区（22 篇）

1. [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/abs/2612.03361v1) · `Arxiv2612` · 分数 9.0
   - 中文标题：通过单侧估计与专家回放稳定混合专家模型的零阶微调
   - 核心亮点：面向MoE大模型、仅用前向损失查询的零阶微调
2. [Understanding Clipping In Zeroth-Order Optimization](https://arxiv.org/abs/2611.33062v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：理解零阶优化中的裁剪
   - 核心亮点：系统研究大模型零阶微调中两点梯度估计的裁剪机制
3. [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](https://arxiv.org/abs/2611.28476v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：PAMS：面向零阶大语言模型微调的预条件激活度量子空间
   - 核心亮点：基于前向激活的大模型零阶微调，采用结构化子空间扰动与方差重加权
4. [Contrastive Activation-Guided Zeroth-Order Preference Optimisation for Memory-Efficient LLM Alignment](https://arxiv.org/abs/2611.20635v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：面向内存高效 LLM 对齐的对比激活引导零阶偏好优化
   - 核心亮点：结合低秩搜索子空间的零阶偏好优化与显存高效
5. [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](https://arxiv.org/abs/2611.16317v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：Wanda引导的稀疏扰动用于高效零阶优化
   - 核心亮点：WIS-MeZO 稀疏扰动扩展 MeZO 用于大模型微调
6. [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](https://arxiv.org/abs/2611.10792v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：面向LLM微调的固定秩流形零阶黎曼优化
   - 核心亮点：面向大模型微调的零阶低秩流形更新，无需反向传播
7. [ENGINE: Endogenous Variational MultiScale Optimization for Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2611.03293v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：ENGINE：面向零阶大语言模型微调的内生变分多尺度优化
   - 核心亮点：方差缩减的零阶LLM微调
8. [Lower Bounds for Smooth Nonconvex Zeroth-Order Optimization: The Price of Determinism under Low Curvature Trace](https://arxiv.org/abs/2610.27550v2) · `Arxiv2610` · 分数 9.0
   - 中文标题：光滑非凸零阶优化的下界：低曲率迹下确定性的代价
   - 核心亮点：低曲率迹下零阶优化下界，解释随机零阶在LLM微调中的可扩展性
9. [StructZO: Structured Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/abs/2610.16451v1) · `Arxiv2610` · 分数 9.0
   - 中文标题：StructZO：面向内存高效大语言模型微调的结构化零阶优化
   - 核心亮点：面向显存高效LLM微调的结构化零阶优化
10. [Zeroth-Order Fine-Tuning of LLMs in Learnable Low-Rank Subspaces](https://arxiv.org/abs/2610.15225v1) · `Arxiv2610` · 分数 10.0
   - 中文标题：可学习低秩子空间中的大语言模型零阶微调
   - 核心亮点：仅前向零阶微调结合可学习低秩子空间并缓解方差
11. [Sample-Adaptive Zeroth-Order Post-Training](https://arxiv.org/abs/2610.12566v1) · `Arxiv2610` · 分数 10.0
   - 中文标题：样本自适应的零阶后训练
   - 核心亮点：样本自适应零阶优化，降低大模型微调中的估计方差
12. [Probe-Space Preconditioning for Fast and Stable Zero-Order Training](https://arxiv.org/abs/2609.38095v1) · `Arxiv2609` · 分数 9.0
   - 中文标题：面向快速稳定零阶训练的探针空间预条件
   - 核心亮点：匹配显存与算力配置下零阶训练与反向传播的对比
13. [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2609.35257v1) · `Arxiv2609` · 分数 9.0
   - 中文标题：AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护
   - 核心亮点：将零阶扰动限制在激活感知低维子空间的大模型微调
14. [TerMeZO: Ternary Sparse Zeroth-Order Optimization for Fine-tuning BitNet Models at the Edge](https://arxiv.org/abs/2609.33548v1) · `Arxiv2609` · 分数 9.0
   - 中文标题：TerMeZO：用于在边缘端微调 BitNet 模型的三值稀疏零阶优化
   - 核心亮点：MeZO 扩展，三值感知的稀疏零阶微调
15. [MpSub: A Momentum &#36;p&#36;-Dimensional Subspace Trust-Region Method for Derivative-Free Fine-Tuning of Large Language Models](https://arxiv.org/abs/2609.07666v1) · `Arxiv2609` · 分数 9.0
   - 中文标题：MpSub：一种用于大语言模型无导数微调的动量 &#36;p&#36; 维子空间信赖域方法
   - 核心亮点：面向LLM的无导数零阶子空间微调
16. [AutoClip-DPZO: Practical Private Clipping Selection for Differentially Private Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2611.30352v1) · `Arxiv2611` · 分数 8.0
   - 中文标题：AutoClip-DPZO：面向差分隐私零阶大语言模型微调的实用隐私裁剪选择
   - 核心亮点：差分隐私零阶大模型微调，仅前向梯度估计
17. [Spherical-Design Oracles for Zeroth-Order Optimisation: Deterministic, Variance-Free Gradient Estimation](https://arxiv.org/abs/2610.24373v1) · `Arxiv2610` · 分数 8.0
   - 中文标题：用于零阶优化的球面设计预言机：确定性、无方差的梯度估计
   - 核心亮点：确定性无方差的零阶梯度估计与收敛性分析
18. [ZOIF: Zeroth-Order Influence Function Estimation for LLM Data Selection Using Only Forward Passes](https://arxiv.org/abs/2610.15336v1) · `Arxiv2610` · 分数 8.0
   - 中文标题：ZOIF：仅使用前向传播的LLM数据选择零阶影响函数估计
   - 核心亮点：仅用前向传播的零阶影响函数估计，无需反向传播
19. [Federated Zeroth-Order Optimization with Direction Aggregation and Variance Reduction](https://arxiv.org/abs/2610.11821v1) · `Arxiv2610` · 分数 8.0
   - 中文标题：基于方向聚合与方差缩减的联邦零阶优化
   - 核心亮点：通过方向聚合实现方差缩减的零阶优化
20. [Scaling Zero-Order Pretraining through Model Sharding](https://arxiv.org/abs/2609.37899v1) · `Arxiv2609` · 分数 8.0
   - 中文标题：通过模型分片扩展零阶预训练
   - 核心亮点：无需反向传播的零阶SPSA训练，用模型分片抑制扰动方差
21. [ZOCheck: CPU-Shadow Checkpointing for Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2609.27189v1) · `Arxiv2609` · 分数 8.0
   - 中文标题：ZOCheck：用于零阶 LLM 微调的 CPU 影子检查点机制
   - 核心亮点：零阶大模型微调的容错训练系统
22. [Adaptively Incorporating Directional Hints into Zeroth-Order Optimization](https://arxiv.org/abs/2609.08277v1) · `Arxiv2609` · 分数 8.0
   - 中文标题：自适应地将方向性提示融入零阶优化
   - 核心亮点：控制变量零阶估计器降低梯度估计方差

## 速读区（9 篇）

1. [Distributed Zeroth-Order Composite Finite-Sum Optimization via Incremental Variance Reduction](https://arxiv.org/abs/2610.41615v1) · `Arxiv2610` · 分数 7.0
   - 中文标题：基于增量方差缩减的分布式零阶复合有限和优化
   - 核心亮点：仅用函数取值的方差缩减零阶优化
2. [Approaching Backpropagation Accuracy with Weight Perturbation on MNIST](https://arxiv.org/abs/2610.21665v1) · `Arxiv2610` · 分数 7.0
   - 中文标题：在 MNIST 上利用权重扰动逼近反向传播精度
   - 核心亮点：权重扰动用随机参数扰动估计更新方向，无需反向传播
3. [On Global Joint Lower Bounds in Zeroth-Order Nonconvex Optimization](https://arxiv.org/abs/2610.19652v1) · `Arxiv2610` · 分数 7.0
   - 中文标题：关于零阶非凸优化中的全局联合下界
   - 核心亮点：零阶非凸优化的维度相关下界
4. [How Low Can You Go: Fine-Tuning LLMs with Bayesian Optimization (LlMBO)](https://arxiv.org/abs/2610.18504v1) · `Arxiv2610` · 分数 7.0
   - 中文标题：能低到什么程度：使用贝叶斯优化微调大语言模型（LlMBO）
   - 核心亮点：仅用少量参数、基于贝叶斯优化的无梯度低显存大模型微调
5. [Adaptive two-points zero-order accelerated methods for stochastic convex optimization problems](https://arxiv.org/abs/2610.15202v1) · `Arxiv2610` · 分数 7.0
   - 中文标题：随机凸优化问题的自适应两点零阶加速方法
   - 核心亮点：两点零阶方法与自适应平滑半径及收敛速率
6. [A Parameter-Free Zeroth-Order Method with Covariance Matrix Adaptation and Effective Dimension](https://arxiv.org/abs/2609.38561v1) · `Arxiv2609` · 分数 7.0
   - 中文标题：一种基于协方差矩阵自适应和有效维度的无参数零阶方法
   - 核心亮点：零阶优化中用梯度估计构造协方差进行各向异性随机扰动采样
7. [Minimax Call Complexity, Rounds and Admissible Noise in Zeroth-Order Optimization of Highly Smooth Functions](https://arxiv.org/abs/2610.05517v1) · `Arxiv2610` · 分数 6.0
   - 中文标题：高度光滑函数零阶优化中的极小极大调用复杂度、轮数与容许噪声
   - 核心亮点：零阶优化的调用复杂度、轮数与可容许噪声
8. [Lower Bounds For Gradient-Free Convex Optimization And Convex-Concave Saddle-Point Problems](https://arxiv.org/abs/2610.00345v1) · `Arxiv2610` · 分数 6.0
   - 中文标题：无梯度凸优化与凸-凹鞍点问题的下界
   - 核心亮点：高维无梯度优化的查询复杂度下界
9. [Gradient-Free Methods for Stochastic Convex Optimization with Stochastic Functional Constraints](https://arxiv.org/abs/2609.35946v3) · `Arxiv2609` · 分数 6.0
   - 中文标题：带随机函数约束的随机凸优化无梯度方法
   - 核心亮点：无梯度两点评估优化及复杂度保证
