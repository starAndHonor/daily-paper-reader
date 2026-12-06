# zeroth-order · 大礼包

以下为本次精选论文最终清单，按相关性评分降序排列。

- **研究需求**：使用仅前向梯度估计、无需反向传播的大语言模型零阶微调，包括 MeZO 及其扩展，涵盖方差缩减、扰动尺度自适应、查询高效梯度估计、低秩/稀疏/分块/子空间扰动、与 LoRA/适配器等参数高效方法结合，以及零阶与一阶微调在收敛性、任务性能、显存、前向评估次数和训练时间方面的比较。 保留原需求全部核心边界；本次聚焦已有关键词：zeroth-order fine-tuning 该关键词原语义：forward-only zeroth-order optimization for fine-tuning large language models without backpropagation
- **本次细化**：本次仅聚焦原有关键词「zeroth-order fine-tuning」，不扩展原范围。
- **覆盖范围**：arXiv 2025-12-06 ~ 2026-12-05；顶会近 24 个月（2024-12-06 ~ 2026-12-05）

## 精读区（50 篇）

1. [MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models](https://aclanthology.org/2025.emnlp-main.432/) · `EMNLP25` · 分数 10.0
   - 中文标题：MUZO：利用多重查询与动量进行大语言模型零阶微调
   - 核心亮点：免反向传播的多次查询方差缩减零阶大模型微调
2. [Zeroth-Order Fine-Tuning of LLMs with Transferable Static Sparsity](https://proceedings.iclr.cc/paper_files/paper/2025/hash/266983d0949aed78a16fa4782237dea7-Abstract-Conference.html) · `ICLR25` · 分数 10.0
   - 中文标题：基于可迁移静态稀疏性的大语言模型零阶微调
   - 核心亮点：仅前向零阶微调，结合静态稀疏与量化降低显存
3. [Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning](https://papers.neurips.cc/paper_files/paper/2025/hash/1e5c2efbddc02c1d971e2f19ccdb07d0-Abstract-Conference.html) · `NeurIPS25` · 分数 10.0
   - 中文标题：Sparse MeZO：以更少参数在零阶LLM微调中获得更优性能
   - 核心亮点：稀疏MeZO通过稀疏参数子集降低零阶估计误差，实现仅前向的LLM微调
4. [Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9ccc9d814d3dee4750debaf23061e733-Abstract-Conference.html) · `ICLR25` · 分数 9.0
   - 中文标题：利用低秩结构增强语言模型的零阶微调
   - 核心亮点：低秩零阶梯度估计用于免激活存储的大模型微调
5. [Bilevel ZOFO: Efficient LLM Fine-Tuning and Meta-Training](https://papers.neurips.cc/paper_files/paper/2025/hash/5f999632c48f87cffb214e575581e4a9-Abstract-Conference.html) · `NeurIPS25` · 分数 9.0
   - 中文标题：Bilevel ZOFO：高效的大语言模型微调与元训练
   - 核心亮点：仅用前向传播的双层零阶大模型微调，并结合参数高效调优
6. [PaZO: Preconditioned Accelerated Zeroth-Order Optimization for Fine-Tuning LLMs](https://papers.neurips.cc/paper_files/paper/2025/hash/a14193e9d9fb0b03af0b717de1cac8ac-Abstract-Conference.html) · `NeurIPS25` · 分数 9.0
   - 中文标题：PaZO：用于大语言模型微调的预条件加速零阶优化
   - 核心亮点：面向大模型微调的预条件加速零阶优化
7. [Harmony in Divergence: Towards Fast, Accurate, and Memory-efficient Zeroth-order LLM Fine-tuning](https://papers.neurips.cc/paper_files/paper/2025/hash/ffd4f5a2ea6b93e9bf5af9264d568cf2-Abstract-Conference.html) · `NeurIPS25` · 分数 9.0
   - 中文标题：分歧中的和谐：迈向快速、准确且内存高效的零阶 LLM 微调
   - 核心亮点：仅前向零阶大模型微调，避免反向传播以节省显存
8. [PseuZO: Pseudo-Zeroth-Order Algorithm for Training Deep Neural Networks](https://papers.neurips.cc/paper_files/paper/2025/hash/9a9afa70eead1805f00e3a0df2a41157-Abstract-Conference.html) · `NeurIPS25` · 分数 9.0
   - 中文标题：PseuZO：训练深度神经网络的伪零阶算法
   - 核心亮点：伪零阶框架缓解维度相关方差，实现显存高效的大模型微调
9. [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](https://aclanthology.org/2025.emnlp-main.271/) · `EMNLP25` · 分数 9.0
   - 中文标题：QuZO：面向大语言模型的量化零阶微调
   - 核心亮点：量化零阶框架仅用低精度前向传播微调大语言模型
10. [Second-Order Fine-Tuning without Pain for LLMs: A Hessian Informed Zeroth-Order Optimizer](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6bf82cc56a5fa0287c438baa8be65a70-Abstract-Conference.html) · `ICLR25` · 分数 9.0
   - 中文标题：大语言模型的无痛二阶微调：一种Hessian信息引导的零阶优化器
   - 核心亮点：Hessian引导零阶优化器扩展MeZO用于大模型微调
11. [MaZO: Masked Zeroth-Order Optimization for Multi-Task Fine-Tuning of Large Language Models](https://aclanthology.org/2025.emnlp-main.935/) · `EMNLP25` · 分数 9.0
   - 中文标题：MaZO：面向大语言模型多任务微调的掩码零阶优化
   - 核心亮点：面向多任务大模型微调的掩码零阶优化，无需反向传播
12. [HELENE: Hessian Layer-wise Clipping and Gradient Annealing for Accelerating Fine-tuning LLM with Zeroth-order Optimization](https://aclanthology.org/2025.emnlp-main.1323/) · `EMNLP25` · 分数 9.0
   - 中文标题：HELENE：Hessian逐层裁剪与梯度退火用于零阶优化加速LLM微调
   - 核心亮点：基于MeZO的零阶优化器，用对角Hessian预条件与逐层裁剪加速收敛
13. [MobiZO: Enabling Efficient LLM Fine-Tuning at the Edge via Inference Engines](https://aclanthology.org/2025.emnlp-main.1022/) · `EMNLP25` · 分数 9.0
   - 中文标题：MobiZO：通过推理引擎实现边缘端高效 LLM 微调
   - 核心亮点：零阶LLM微调，用多次前向传播近似梯度
14. [Visualising Policy-Reward Interplay to Inform Zeroth-Order Preference Optimisation of Large Language Models](https://aclanthology.org/2025.findings-acl.897/) · `ACL25` · 分数 9.0
   - 中文标题：可视化策略与奖励模型的交互以指导大语言模型的零阶偏好优化
   - 核心亮点：使用函数评估替代梯度的LLM零阶偏好优化
15. [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/abs/2612.03361v1) · `Arxiv2612` · 分数 9.0
   - 中文标题：通过单侧估计与专家重放稳定混合专家模型的零阶微调
   - 核心亮点：通过前向损失查询进行大模型零阶微调并采用单侧估计
16. [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](https://arxiv.org/abs/2611.28476v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：PAMS：面向零阶大语言模型微调的预条件激活度量子空间
   - 核心亮点：利用激活度量子空间重加权扰动方差的零阶大模型微调
17. [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](https://arxiv.org/abs/2611.16317v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：Wanda引导的稀疏扰动用于高效零阶优化
   - 核心亮点：稀疏零阶扰动提升大模型微调梯度估计
18. [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](https://arxiv.org/abs/2611.10792v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：面向LLM微调的固定秩流形上的零阶黎曼优化
   - 核心亮点：面向大模型微调的固定秩流形低秩零阶优化
19. [ENGINE: Endogenous Variational MultiScale Optimization for Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2611.03293v1) · `Arxiv2611` · 分数 9.0
   - 中文标题：ENGINE：面向零阶大语言模型微调的内生变分多尺度优化
   - 核心亮点：打破全空间高方差与子空间信息丢失权衡的零阶大模型微调
20. [StructZO: Structured Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/abs/2610.16451v1) · `Arxiv2610` · 分数 10.0
   - 中文标题：StructZO：面向内存高效大语言模型微调的结构化零阶优化
   - 核心亮点：仅前向结构化零阶优化用于大模型显存高效微调
21. [Zeroth-Order Fine-Tuning of LLMs in Learnable Low-Rank Subspaces](https://arxiv.org/abs/2610.15225v1) · `Arxiv2610` · 分数 10.0
   - 中文标题：可学习低秩子空间中的大语言模型零阶微调
   - 核心亮点：在可学习低秩子空间中进行仅前向零阶大模型微调并引入子空间动量
22. [Sample-Adaptive Zeroth-Order Post-Training](https://arxiv.org/abs/2610.12566v1) · `Arxiv2610` · 分数 9.0
   - 中文标题：样本自适应的零阶后训练
   - 核心亮点：通过查询分配降低估计方差的样本自适应零阶优化
23. [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](https://arxiv.org/abs/2609.35257v1) · `Arxiv2609` · 分数 10.0
   - 中文标题：AIM-ZO：用于零阶LLM微调的激活信息引导子空间维护
   - 核心亮点：仅前向零阶微调，采用激活信息引导的子空间扰动
24. [SubZero+: Efficient Zeroth-Order LLM Fine-Tuning via Large Learning Rates](https://arxiv.org/abs/2608.15665v1) · `Arxiv2608` · 分数 10.0
   - 中文标题：SubZero+：通过大学习率实现高效的零阶LLM微调
   - 核心亮点：低秩子空间多查询方差缩减的零阶大模型微调
25. [Noise-Aware Shrinkage for Differentially Private Zeroth-Order Fine-Tuning of Large Language Models](https://arxiv.org/abs/2608.03277v1) · `Arxiv2608` · 分数 9.0
   - 中文标题：面向大语言模型差分隐私零阶微调的噪声感知收缩方法
   - 核心亮点：仅用前向评估进行差分隐私零阶大模型微调并自适应收缩噪声更新
26. [ZO-Act: Efficient Zeroth-Order Fine-Tuning via One-Shot Activation-Informed Low-Rank Subspaces](https://arxiv.org/abs/2607.01125v1) · `Arxiv2607` · 分数 9.0
   - 中文标题：ZO-Act：通过一次性激活信息低秩子空间的高效零阶微调
   - 核心亮点：将扰动限制在激活导出的低秩子空间、仅用前向损失的零阶微调
27. [Zero-order Parameter-free Optimization for LMO-based Methods: Novel Approach for Efficient Fine-tuning](https://arxiv.org/abs/2606.14970v2) · `Arxiv2606` · 分数 9.0
   - 中文标题：面向基于LMO方法的零阶无参数优化：一种高效微调的新方法
   - 核心亮点：面向显存高效LLM微调的零阶无参数优化，避免反向传播开销
28. [Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs](https://arxiv.org/abs/2606.05516v1) · `Arxiv2606` · 分数 9.0
   - 中文标题：主导层 ZO：单层主导大语言模型的零阶微调
   - 核心亮点：仅用前向传播的零阶大模型微调，由单层主导
29. [GRZO: Group-Relative Zeroth-Order Optimization for Large Language Model Fine-Tuning](https://arxiv.org/abs/2606.02857v2) · `Arxiv2606` · 分数 10.0
   - 中文标题：GRZO：用于大语言模型微调的分组相对零阶优化
   - 核心亮点：降低零阶梯度估计方差，收敛界优于MeZO
30. [AR1-ZO: Topology-Aware Rank-1 Zeroth-Order Queries for High-Rank LoRA Fine-Tuning](https://arxiv.org/abs/2605.19767v1) · `Arxiv2605` · 分数 10.0
   - 中文标题：AR1-ZO：面向高秩LoRA微调的拓扑感知秩-1零阶查询
   - 核心亮点：将零阶查询与LoRA适配器结合，用秩一原子扰动实现低显存微调
31. [Compander-Aligned Query Geometry for Quantized Zeroth-Order Optimization](https://arxiv.org/abs/2605.10673v1) · `Arxiv2605` · 分数 9.0
   - 中文标题：面向量化零阶优化的压扩器对齐查询几何
   - 核心亮点：量化零阶查询几何，服务仅前向的显存高效适配
32. [On Adaptivity in Zeroth-Order Optimization](https://arxiv.org/abs/2605.03869v1) · `Arxiv2605` · 分数 9.0
   - 中文标题：论零阶优化中的自适应性
   - 核心亮点：分析面向内存受限大模型微调的自适应零阶优化并提出单标量自适应 MEAZO
33. [Universally Empowering Zeroth-Order Optimization via Adaptive Layer-wise Sampling](https://arxiv.org/abs/2604.18264v1) · `Arxiv2604` · 分数 9.0
   - 中文标题：通过自适应逐层采样普适地增强零阶优化
   - 核心亮点：面向零阶LLM微调的自适应逐层采样，降低估计方差与训练墙钟时间
34. [CurvZO: Adaptive Curvature-Guided Sparse Zeroth-Order Optimization for Efficient LLM Fine-Tuning](https://arxiv.org/abs/2603.21725v1) · `Arxiv2603` · 分数 10.0
   - 中文标题：CurvZO：面向高效LLM微调的自适应曲率引导稀疏零阶优化
   - 核心亮点：曲率引导的稀疏零阶更新以缓解高方差与收敛慢
35. [Powering Up Zeroth-Order Training via Subspace Gradient Orthogonalization](https://arxiv.org/abs/2602.17155v2) · `Arxiv2602` · 分数 9.0
   - 中文标题：通过子空间梯度正交化提升零阶训练
   - 核心亮点：子空间投影降低零阶方差，梯度正交化提升查询效率，用于省显存微调
36. [Zero-Order Optimization for LLM Fine-Tuning via Learnable Direction Sampling](https://arxiv.org/abs/2602.13659v1) · `Arxiv2602` · 分数 9.0
   - 中文标题：基于可学习方向采样的LLM微调零阶优化
   - 核心亮点：面向零阶大模型微调的可学习方向采样策略以降低方差
37. [AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning](https://arxiv.org/abs/2601.17261v4) · `Arxiv2601` · 分数 10.0
   - 中文标题：AGZO：用于 LLM 微调的激活引导零阶优化
   - 核心亮点：仅前向零阶大模型微调，利用激活引导子空间扰动
38. [Hi-ZFO: Hierarchical Zeroth- and First-Order LLM Fine-Tuning via Importance-Guided Tensor Selection](https://arxiv.org/abs/2601.05501v1) · `Arxiv2601` · 分数 9.0
   - 中文标题：Hi-ZFO：通过重要性引导张量选择的分层零阶与一阶LLM微调
   - 核心亮点：面向生成任务的零阶与一阶混合LLM微调，缓解零阶估计方差
39. [Steering the Noise: Turning Random Perturbations into Effective Descent for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/abs/2601.04710v2) · `Arxiv2601` · 分数 10.0
   - 中文标题：引导噪声：将随机扰动转化为面向内存高效 LLM 微调的有效下降方向
   - 核心亮点：零阶大模型微调，通过扰动筛选降低梯度估计方差
40. [Robust and Efficient Zeroth-Order LLM Fine-Tuning via Adaptive Bayesian Subspace Optimizer](https://arxiv.org/abs/2601.01452v4) · `Arxiv2601` · 分数 10.0
   - 中文标题：基于自适应贝叶斯子空间优化器的鲁棒高效零阶LLM微调
   - 核心亮点：贝叶斯子空间零阶优化器，降低大模型微调中的估计方差
41. [Refining Adaptive Zeroth-Order Optimization at Ease](https://proceedings.mlr.press/v267/shu25b.html) · `ICML25` · 分数 8.0
   - 中文标题：轻松改进自适应零阶优化
   - 核心亮点：利用一阶矩方差缩减与二阶矩修正改进自适应零阶优化
42. [Natural Perturbations for Black-box Training of Neural Networks by Zeroth-Order Optimization](https://proceedings.mlr.press/v267/sawada25a.html) · `ICML25` · 分数 8.0
   - 中文标题：基于零阶优化的神经网络黑箱训练中的自然扰动
   - 核心亮点：零阶黑盒训练与熵最大化自然扰动采样
43. [On the Optimal Construction of Unbiased Gradient Estimators for Zeroth-Order Optimization](https://papers.neurips.cc/paper_files/paper/2025/hash/7f7eade8b69c853e3137cab80df3ccf6-Abstract-Conference.html) · `NeurIPS25` · 分数 8.0
   - 中文标题：关于零阶优化中无偏梯度估计器的最优构造
   - 核心亮点：构造无偏零阶梯度估计器并优化方差与扰动尺度
44. [Towards Efficient Low-Order Hybrid Optimizer for Language Model Fine-Tuning](https://ojs.aaai.org/index.php/AAAI/article/view/34530) · `AAAI25` · 分数 8.0
   - 中文标题：面向语言模型微调的高效低阶混合优化器
   - 核心亮点：融合零阶与一阶优化器进行大模型微调并比较相对 MeZO 的显存与精度权衡
45. [Revisiting Zeroth-Order Optimization: Minimum-Variance Two-Point Estimators and Directionally Aligned Perturbations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2345275663a15ee92a06bc957be54a2c-Abstract-Conference.html) · `ICLR25` · 分数 8.0
   - 中文标题：重新审视零阶优化：最小方差两点估计器与方向对齐扰动
   - 核心亮点：推导最小方差两点零阶估计器，并提出方向对齐的扰动分布
46. [Lower Bounds for Smooth Nonconvex Zeroth-Order Optimization: The Price of Determinism under Low Curvature Trace](https://arxiv.org/abs/2610.27550v2) · `Arxiv2610` · 分数 8.0
   - 中文标题：光滑非凸零阶优化的下界：低曲率迹下确定性的代价
   - 核心亮点：低曲率迹条件下随机与确定性零阶方法的复杂度下界，动机来自大模型零阶微调
47. [Learning Dynamics of Zeroth-Order Optimization: A Kernel Perspective](https://arxiv.org/abs/2605.03373v1) · `Arxiv2605` · 分数 8.0
   - 中文标题：零阶优化的学习动力学：核视角
   - 核心亮点：用经验神经正切核解释零阶优化为何能微调十亿参数大模型
48. [Zeroth-Order Optimization at the Edge of Stability](https://arxiv.org/abs/2604.14669v2) · `Arxiv2604` · 分数 8.0
   - 中文标题：稳定性边缘处的零阶优化
   - 核心亮点：零阶两点估计器在深度学习中的稳定性与步长理论
49. [New Hybrid Fine-Tuning Paradigm for LLMs: Algorithm Design and Convergence Analysis Framework](https://arxiv.org/abs/2604.09940v1) · `Arxiv2604` · 分数 8.0
   - 中文标题：面向大语言模型的新型混合微调范式：算法设计与收敛性分析框架
   - 核心亮点：混合框架以零阶与一阶联合更新LLM与PEFT模块，并给出收敛分析
50. [Model Evolution Under Zeroth-Order Optimization: A Neural Tangent Kernel Perspective](https://arxiv.org/abs/2603.21169v1) · `Arxiv2603` · 分数 8.0
   - 中文标题：零阶优化下的模型演化：神经切线核视角
   - 核心亮点：刻画仅前向零阶训练动力学与扰动矩的神经零阶核理论
