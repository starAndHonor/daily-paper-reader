---
title: "HELENE: Hessian Layer-wise Clipping and Gradient Annealing for Accelerating Fine-tuning LLM with Zeroth-order Optimization"
title_zh: HELENE：Hessian逐层裁剪与梯度退火用于零阶优化加速LLM微调
authors: "Huaqin Zhao, Jiaxi Li, Yi Pan, Shizhe Liang, Xiaofeng Yang, Fei Dou, Tianming Liu, Jin Lu"
date: 2025-11-01
pdf: "https://aclanthology.org/2025.emnlp-main.1323.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 基于MeZO的零阶优化器，用对角Hessian预条件与逐层裁剪加速收敛
tldr: MeZO以零阶优化把微调显存降到推理水平，但因参数曲率差异导致收敛缓慢。HELENE引入退火A-GNB梯度、对角Hessian估计与逐层裁剪作为二阶预条件子，并给出降低对总参数空间依赖的收敛性保证。在RoBERTa-large与OPT等模型上的实验显示其显著加速并稳定了收敛。该工作为零阶LLM微调提供了可扩展的显存高效优化器。
source: EMNLP-2025-Main
selection_source: topic_research
id: anthology-2025.emnlp-main.1323
canonical_id: "work:d16e1073dc525f3a9094267a"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-001.webp\", \"caption\": \"\", \"page\": 16, \"index\": 1, \"width\": 3205, \"height\": 2915}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-002.webp\", \"caption\": \"\", \"page\": 16, \"index\": 2, \"width\": 3178, \"height\": 2915}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-003.webp\", \"caption\": \"\", \"page\": 16, \"index\": 3, \"width\": 3205, \"height\": 2915}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-004.webp\", \"caption\": \"\", \"page\": 17, \"index\": 4, \"width\": 432, \"height\": 402}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-005.webp\", \"caption\": \"\", \"page\": 17, \"index\": 5, \"width\": 1005, \"height\": 217}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1323/fig-006.webp\", \"caption\": \"\", \"page\": 24, \"index\": 6, \"width\": 1897, \"height\": 995}]"
motivation: MeZO零阶微调显存低但受参数曲率差异影响而收敛缓慢。
method: 集成退火A-GNB梯度、对角Hessian估计与逐层裁剪的二阶预条件优化器。
result: 理论证明并实验验证其加速与稳定收敛，依赖最大层维度而非总参数量。
conclusion: HELENE为显存高效的零阶LLM微调提供了可扩展加速方案。
---

## 摘要
微调大语言模型（LLMs）因反向传播的高开销而面临显著的内存挑战。MeZO通过零阶（ZO）优化解决该问题，使内存占用与推理相当，但由于模型参数间曲率变化而收敛缓慢。为克服这一局限，我们提出HELENE，一种可扩展且内存高效的优化器，它将退火A-GNB梯度与对角Hessian估计和逐层裁剪相结合，作为二阶预条件器。HELENE可证明地通过降低对总参数空间的依赖、并随最大层维度扩展，来加速和稳定收敛。在RoBERTa-large和OPT-1.3B上的实验表明，相较于MeZO最高实现20倍加速，平均准确率提升1.5%。HELENE支持全参数和参数高效微调，优于多种最先进的优化器。

## Abstract
Fine-tuning large language models (LLMs) faces significant memory challenges due to the high cost of back-propagation. MeZO addresses this using zeroth-order (ZO) optimization, matching memory usage to inference but suffering from slow convergence due to varying curvatures across model parameters. To overcome this limitation, We propose HELENE, a scalable and memory-efficient optimizer that integrates annealed A-GNB gradients with diagonal Hessian estimation and layer-wise clipping as a second-order pre-conditioner. HELENE provably accelerates and stabilizes convergence by reducing dependence on total parameter space and scaling with the largest layer dimension. Experiments on RoBERTa-large and OPT-1.3B show up to a 20× speedup over MeZO with an average accuracy improvement of 1.5%. HELENE supports full and parameter-efficient fine-tuning, outperforming several state-of-the-art optimizers.

---

## 论文详细总结（自动生成）

# HELENE 论文结构化总结

## 一、核心问题与整体含义（研究动机与背景）

- **背景**：微调大语言模型（LLM）时，反向传播带来巨大的显存开销，使全参数微调在消费级/单卡环境下难以开展。
- **已有方案**：MeZO 采用零阶（ZO）优化，用两次前向传播的 SPSA 估计梯度，将显存压到接近推理水平，但**收敛极慢**。
- **核心痛点**：深度网络各层、各参数的**曲率高度异质（heterogeneous curvature）**，而 MeZO 类一阶 ZO 方法无法感知曲率差异，导致训练效率低、解次优。
- **二阶信息的困境**：在 ZO 框架下直接算 Hessian 几乎不可行；已有 GNB/Sophia 类方法依赖**标签采样**引入额外噪声，且全局统一裁剪对异质曲率不友好。
- **整体含义**：论文试图在"显存高效（仅前向）"与"收敛快速稳定（利用二阶曲率）"之间取得平衡，提出一个可扩展到现代深层架构的 ZO 优化器。

## 二、方法论

### 核心思想
将**退火 EMA 梯度**、**免标签采样的对角 Hessian 估计（A-GNB）**、**逐层自适应裁剪**三者结合，构成 ZO 场景下的二阶预条件优化器；并给出收敛步数从 O(d) 降至 O(max_i d_i) 的理论保证。

### 关键技术细节与算法流程（Algorithm 1）
1. **ZO 梯度估计**：用 SPSA 计算 g_t（式 1，两次前向、随机扰动 z∼N(0,I)、扰动尺度 ε）。
2. **退火因子**：α = β₁ + (1−β₁)·exp(−t/T)。随训练推进 α 递减，**动态降低新采样梯度在动量中的权重**——因为接近局部最优时 SPSA 噪声会超过真实梯度信号。
3. **退火 EMA 动量**：m_t = β₁·m_{t−1} + α·g_t。
4. **A-GNB 对角 Hessian 估计器**（每 k 步更新一次）：
   - 用**真实标签 y_b** 替代 GNB 中从模型输出采样的标签 ŷ_b；
   - ĥ_t = Σ_b [g(θ,x_b,y_b)] ⊙ [g(θ,x_b,y_b)]（逐元素平方求和）；
   - 可证明当 B→∞ 时渐近收敛到真实 Gauss-Newton 矩阵的对角，**消除标签采样噪声**，在类别不均衡时尤为有利。
5. **Hessian 的 EMA**：h_t = β₂·h_{t−k} + (1−β₂)·ĥ_t（非更新步沿用 h_{t−1}）。
6. **逐层裁剪**：clip(h_i) = max(h_i, λ_i)，每层独立阈值 λ_i，仅保留正对角项；相较 Sophia 对 H⁻¹g 做全局裁剪，直接裁剪 H 更能保留二阶信息、减少偏差。
7. **参数更新**：θ_{t+1,i} = θ_{t,i} − η_t · m_{t,i} / (γ·max(h_{t,i}, λ_i) + ε)。
8. **理论结果（Theorem 1）**：在严格凸、Hessian 局部乘性连续（半径 R_i 内谱范数比 ≤2）假设下，取 η=1/2、λ_i=R_i/(2√d_i)，达到 ε 损失所需步数 T ≤ max_i { d_i·(L(θ_{0,i})−min L) + ln(μ_i R_i²/(32 d_i ε)) }，即 **O(max_i d_i)**，而 Sophia 为 **O(d)**。
9. **HELENE-F**：借鉴 Adafactor/SMMF，对动量与 Hessian 做**低秩因子化压缩/解压**（Algorithm 3–5），降低显存。

## 三、实验设计

- **模型**：RoBERTa-large（350M）、OPT-1.3B、OPT-13B、LLaMA-2-7B。
- **数据集/场景**：
  - RoBERTa：SST-2、SST-5、SNLI、MNLI、RTE、TREC（k=16 少样本）。
  - 自回归 LLM：SuperGLUE（SST-2、RTE、CB、WSC、WIC、COPA、ReCoRD）、BoolQ、SQuAD；1,000 examples 设置；约 20,000 步训练。
- **微调方式**：全参数微调（FT）、LoRA、Prefix-tuning，均与 ZO 结合测试。
- **对比基线**：
  - ZO 类：MeZO、ZO-AdaMU、MeZO-SVRG、ZO-SGD、ZO-SGD-MMT、ZO-SGD-Cons、ZO-SGD-Sign、ZO-Adam、Forward-Grad；
  - 一阶/参考：FO-SGD、Adam、AdamW、Lion、ICL、Linear Probing、Zero-shot、FT。
- **评价指标**：准确率（5 次运行均值±标准差）、F1（非可微目标）、收敛步数、墙钟时间、显存占用。
- **基准（benchmark）**：以 MeZO 原始实验设置为参照系，主要在 SuperGLUE/GLUE 类任务上横向比较。

## 四、资源与算力

- 论文**未明确给出总算力预算**（GPU 总卡时、训练总时长汇总等）。
- 仅从内存分析表（Table 12）可见硬件为 **NVIDIA A100**：
  - 13B 全参微调：MeZO 1×A100（26GB）、HELENE 1×A100（79GB）、HELENE-F 1×A100（39GB）；Adam 全参需 4×A100（316GB）。
- Table 3 给出部分收敛时间：RoBERTa-Large MeZO 400 分钟 vs HELENE 20 分钟；OPT-1.3B 95 vs 45 分钟；LLaMA-7B 300 vs 80 分钟。
- **结论**：算力信息不完整，仅有单点内存/时间数据，缺乏可复现的完整算力说明。

## 五、实验数量与充分性

- **规模**：4 个模型 × 10+ 数据集 × 3 种微调方式 × 10+ 基线，另含多个消融与敏感性实验，实验体量较大。
- **消融与专项分析**：
  - 逐模块消融（momentum → annealing → clipping 逐步叠加，Fig 6/8）；
  - 裁剪阈值网格搜索（[0.8, 0.9, 1.5, 2, 2.5, 3]，Fig 7）；
  - Hessian 更新频率与步数预算敏感性（Table 4）；
  - 各层 Hessian 标准差随训练变化分析（Fig 5）；
  - Sophia 裁剪触发频率与不收敛关系分析（E.3）；
  - 显存/批大小/与一阶 LoRA 对比（Table 5–7、12）；
  - 非可微目标 F1 实验（Table 11）。
- **客观性/公平性**：
  - 优点：结果报告 5 次均值±标准差；与 MeZO 同设置对比；多基线覆盖较全。
  - 隐忧：部分对比（如与 MeZO-SVRG、ZO-AdaMU）步数预算与超参调优是否完全对齐未充分说明；HELENE 使用更多显存与额外超参 λ_i，横向比较的"同资源"公平性有限；部分数据集上 HELENE 并非最优（MNLI、TREC、SST-5、ReCoRD 等）。

## 六、主要结论与发现

- 相对 MeZO **最高 20× 加速**，平均准确率提升 **1.5%**（13B 上约 +1.5%，非可微目标平均 +4%）。
- 收敛复杂度由 O(d) 降至 **O(max_i d_i)**，对层数多、层维度差异大的深层模型更可扩展。
- 逐层裁剪 + 退火 EMA 能显著缓解异质曲率与 SPSA 噪声导致的训练不稳定/后期发散。
- HELENE-F 在显存增加 <25% 的前提下基本保持性能，且是首个将因子化压缩与曲率/动量感知结合的 ZO 算法。
- 与全参数微调、LoRA、Prefix-tuning 均兼容，并在多任务上优于多个 SOTA 优化器。

## 七、优点

- **方法设计针对性强**：A-GNB 去除标签采样噪声，理论上渐近无偏；退火 EMA 针对 ZO 噪声随训练增大的特性；逐层裁剪契合异质曲率。
- **理论贡献清晰**：给出显式步数上界，并证明相对 Sophia 的维度依赖改进。
- **工程友好**：仅需前向传播；HELENE-F 提供低秩实现；超参敏感性实验显示对 T、f 较稳健。
- **实验覆盖广**：多模型、多任务、多微调范式、多基线，含 toy example 直观说明。
- **分析细致**：对 Sophia 失败原因（裁剪过触发）、各层 Hessian 尺度差异做了实证剖析。

## 八、不足与局限

- **近似粗糙**：对角 Hessian 在 off-diagonal 项显著（强耦合参数）时是粗近似（作者自述，未来拟做块对角/结构化）。
- **显存仍高于 MeZO**：HELENE 全量版本需存储动量与 Hessian，13B 上约为 MeZO 的 3 倍；HELENE-F 虽有改善但仍非零开销。
- **假设较强**：收敛分析依赖严格凸、唯一极小点、Hessian 局部乘性连续等假设，与 LLM 实际非凸训练存在差距。
- **超参成本**：λ_i 需逐层网格搜索（如 norm 层 2.0、QKV 层 1.0），实际部署调参负担较重。
- **性能并非全面领先**：在 MNLI、TREC、SST-5、ReCoRD 等任务上不及 MeZO 或 FT，加速比在不同模型间波动大（RoBERTa 20× vs OPT-1.3B 2.11×）。
- **算力与可复现性**：未报告完整算力预算，实验细节（随机种子、调参协议）披露有限。
- **应用限制**：主要面向分类/生成类下游微调，尚未验证更大规模（如 70B）与长上下文场景。

（完）
