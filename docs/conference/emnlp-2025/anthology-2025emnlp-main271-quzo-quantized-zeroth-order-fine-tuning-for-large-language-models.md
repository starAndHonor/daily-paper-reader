---
title: "QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models"
title_zh: QuZO：面向大语言模型的量化零阶微调
authors: "Jiajun Zhou, Yifan Yang, Kai Zhen, Ziyue Liu, Yequan Zhao, Ershad Banijamali, Athanasios Mouchtaris, Ngai Wong, Zheng Zhang"
date: 2025-11-01
pdf: "https://aclanthology.org/2025.emnlp-main.271.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 量化零阶框架仅用低精度前向传播微调大语言模型
tldr: 大模型常被量化以降低显存与延迟，但量化会损害性能，需在下游任务上微调，而低精度下的反向传播容易出错。作者提出量化零阶框架QuZO，仅通过4位或8位前向传播完成微调，避开需要反向计算的直通估计器，并用优化的随机舍入缓解偏差。该方法在低精度设定下实现了内存友好的零阶微调，拓展了仅前向微调的适用场景。
source: EMNLP-2025-Main
selection_source: topic_research
id: anthology-2025.emnlp-main.271
canonical_id: "work:2654dd1eb080aaa8b54d13c2"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main271/fig-001.webp\", \"caption\": \"\", \"page\": 17, \"index\": 1, \"width\": 612, \"height\": 534}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main271/fig-002.webp\", \"caption\": \"\", \"page\": 17, \"index\": 2, \"width\": 634, \"height\": 562}, {\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main271/fig-003.webp\", \"caption\": \"\", \"page\": 17, \"index\": 3, \"width\": 650, \"height\": 556}]"
motivation: 量化模型需微调恢复性能，但低精度下反向传播易出错且显存开销大。
method: 提出QuZO，仅用4位或8位前向传播做零阶微调，并用优化随机舍入减小偏差。
result: 在低精度设定下实现无需反向传播的微调，缓解量化带来的性能退化。
conclusion: 零阶方法与量化结合可在极低显存下完成大模型的有效微调。
---

## 摘要
大语言模型（LLM）通常被量化到较低精度，以降低推理时的内存开销和延迟。然而，量化往往会降低模型性能，因此需要针对各种下游任务进行微调。随机梯度下降和 Adam 优化等传统微调方法需要反向传播，而在低精度设置下反向传播容易出错。为克服这些限制，我们提出了量化零阶（QuZO）框架，专门用于通过低精度（例如 4 位或 8 位）前向传播对大语言模型进行微调。我们的方法避免了需要反向计算的低精度直通估计器，转而利用优化的随机舍入来缓解偏差增加的问题。QuZO 简化了训练过程，同时在 FP8 中达到与一阶方法相当的结果，并在 INT8 和 INT4 训练中实现更高精度。实验表明，QuZO 在低比特训练下的分类、多选和生成任务（包括零样本推理任务）中取得了有竞争力的性能。值得注意的是，在 LLaMA-7B 微调期间，与量化一阶方法相比，QuZO 产生的额外开销极小，并将内存消耗降低了 2.94×–5.47×。

## Abstract
Large Language Models (LLMs) are often quantized to lower precision to reduce the memory cost and latency in inference. However, quantization often degrades model performance, thus fine-tuning is required for various downstream tasks. Traditional fine-tuning methods such as stochastic gradient descent and Adam optimization require backpropagation, which is error-prone in the low-precision settings. To overcome these limitations, we propose the Quantized Zeroth-Order (QuZO) framework, specifically designed for fine-tuning LLMs through low-precision (e.g., 4- or 8-bit) forward passes. Our method avoids the low-precision straight-through estimator, which requires backward computation, and instead utilizes optimized stochastic rounding to mitigate increased bias. QuZO simplifies the training process, while achieving results comparable to first-order methods in FP8 and superior accuracy in INT8 and INT4 training. Experiments demonstrate that QuZO achieves competitive performance on classification, multi-choice, and generation tasks under low-bit training, including zero-shot reasoning tasks. Notably, QuZO incurs minimal overhead and reduces memory consumption by 2.94 × – 5.47 × compared to quantized first-order methods during LLaMA-7B fine-tuning.

---

## 论文详细总结（自动生成）

# QuZO：面向大语言模型的量化零阶微调——论文总结

## 1. 核心问题与研究动机

- **背景**：大语言模型（LLM）常被量化为低精度（如 4/8 位）以降低推理内存与延迟，但量化会损害模型在下游任务上的性能，因此需要微调来恢复。
- **痛点**：传统一阶（FO）微调（SGD、Adam）依赖反向传播；在低精度设置下，反向传播常借助直通估计器（STE）近似量化梯度，而 STE 在低位宽（尤其 INT4）下会带来不稳定和较大梯度误差。
- **关键问题**：能否**只利用推理级的低精度硬件（仅前向传播）**直接微调低比特 LLM，并保持良好性能？
- **现有方案的不足**：MeZO 实现了内存高效的零阶（ZO）微调，但未考虑低比特量化；朴素地把扰动量化（Q-RGE1）会因量化扰动不再保持单位方差而引入偏差，导致训练发散或精度下降。
- **核心主张**：作者提出 QuZO，证明在 INT8 及以下精度时，量化零阶优化器可**优于一阶量化训练**，同时显著节省内存。

## 2. 方法论

### 2.1 核心思想
- 用**零阶随机梯度估计（RGE）**替代反向传播：仅通过前向传播计算损失对随机扰动的敏感度，估计梯度并直接更新**已量化的模型参数**。
- 关键在于设计一种**无偏的量化 RGE**，消除量化扰动带来的偏差。

### 2.2 关键技术细节
- **朴素量化 RGE（Q-RGE1）的缺陷**：将全精度扰动 $u_i$ 替换为量化版本 $\hat{u}_i=Q(u_i)$ 后，$\mathbb{E}[\hat{u}_i\hat{u}_i^\top]\neq I$，导致估计有偏，训练可能发散。
- **随机舍入量化**：定义
  $$Q(u_i)=\mathrm{clamp}(S_Q, L_{\min}, L_{\max})+z_0,\quad S_Q=\lfloor s_u u_i\rfloor+\mathrm{Ber}(s_u u_i-\lfloor s_u u_i\rfloor)$$
  该随机舍入保证 $\mathbb{E}_Q[Q(u_i)]=\mathbb{E}[u_i]$（无偏）。
- **双随机种子扰动**：对同一 $u_i$ 用两个独立随机种子量化得到 $u_{i,1}=Q_1(u_i)$、$u_{i,2}=Q_2(u_i)$，二者条件独立且各自期望等于 $u_i$。
- **提出的量化 RGE（Q-RGE2）**：
  $$\hat{\nabla}L(\bar w)=\sum_{i=1}^{n}\frac{L_B(\bar w+\epsilon u_{i,1})-L_B(\bar w-\epsilon u_{i,1})}{2n\epsilon}\,u_{i,2}$$
  当 $\epsilon\to0$ 时，$\mathbb{E}[\hat{\nabla}L(\bar w)]\approx\frac{1}{n}\sum_i\mathbb{E}(u_iu_i^\top)\nabla L_B(\bar w)=\nabla L_B(\bar w)$，即保持**无偏性**与渐近收敛性。
- **量化模型更新**：为适配低精度硬件，参数更新也做量化：
  $$\bar w_{t+1}=\bar w_t-Q\Big[\eta_t\cdot\hat{\nabla}L(\bar w_t)\Big]$$
  多查询情形下逐项计算 $\mu_i=\frac{L_B(\bar w+\epsilon u_{i,1})-L_B(\bar w-\epsilon u_{i,1})}{2\epsilon}$，再更新 $\bar w_{t+1}=\bar w_t-\sum_i Q(\frac{\eta_t\mu_i}{n}u_{i,2})$。
- **算法流程（Algorithm 1）**：每个查询做两次前向（正/负扰动）得到 $\mu_i$，恢复参数后用第二个量化扰动 $u_{i,2}$ 生成量化梯度并更新；全程无反向传播、无 STE。
- **QuZO for LoRA**：沿用 QLoRA / LLM.int8() 的量化策略冻结主干，仅用前向传播更新低秩矩阵 $A,B$，并对其也做量化以匹配精度。
- **混合数据类型搜索（附录）**：按层以 MSE 最小化为准则选择 INT（权重）/FP（激活）混合格式，缓解 4-bit 激活敏感问题；另含异常值检测器与 ZO 梯度累积技巧。

## 3. 实验设计

- **模型**：
  - 中等规模：RoBERTa-Large（350M）
  - 解码器 LLM：OPT-1.3B、LLaMA-2 7B / 13B、LLaMA-3 8B、Mistral-v0.3-7B（部分实验到 OPT-30B）
- **数据集/场景**：
  - GLUE 类：SST-2、SST-5、MNLI、SNLI、RTE、TREC
  - SuperGLUE 类：CB、BoolQ、WSC、COPA、MultiRC、ReCoRD
  - 生成/QA：SQuAD、DROP
  - 零样本常识推理：PIQA、ARC-e、ARC-c、HellaSwag、WinoGrande
  - 少样本设置（每类 16/512 样本或 1k 训练/500 验证/1k 测试）
- **对比基线**：
  - 一阶量化训练（FO-SGD/Adam、LLM-QAT）
  - MeZO（全精度 ZO）
  - 量化方法：SmoothQuant、LLM.int8()、QLLM、LLM-FP4、MinMax、QLoRA、QServe、AWQ、QuIP、RTN
  - 梯度无关方法：One-Point Estimator、In-Context Learning
- **精度设置**：FP8、INT8、INT4（部分 INT3 分析），W8A8 / W4A8 / W4A16 / W4A32 等；LoRA rank=8。
- **评测指标**：分类/多选用准确率，QA/生成用 F1；零样本任务用准确率及平均。

## 4. 资源与算力

- 文中明确说明：**所有实验在 NVIDIA A100-40GB GPU 上运行**。
- 附录 C.2 给出 OPT-30B + DROP 的运行时基准：FO(FP32) 用 8×A100（45.61 s/step）、FO(4-bit) 用 2×A100（22.80 s/step）、MeZO 用 2×A100（4.27 s/step）、QuZO(4-bit) 用 **1×A100（2.84 s/step）**，并给出 GPU-hours 估算（QuZO ≈4.04 vs FO(FP32) ≈16.21）。
- **未明确说明**：论文未报告全部实验的累计 GPU 小时数、总训练时长或各实验的具体卡数配置（除上述运行时对比外），也未给出碳排/能耗的量化数据。

## 5. 实验数量与充分性

- **实验规模较大**，可大致分为：
  - 全参数微调：RoBERTa-Large（5 个 GLUE 任务 × 多精度）、LLaMA-2 7B（7 个任务 × FP/INT/W8A8/W4A8）、OPT-1.3B（11 个任务）
  - LoRA 微调：LLaMA-3 8B、Mistral-7B（4 个任务 × 8/4-bit）
  - 零样本推理：LLaMA-3 8B × 5 个基准 × W8A8/W4A16
  - 消融：查询数（1/5/10）、扰动稀疏度（0/50/80%）、Q-RGE1 vs Q-RGE2、One-Point Estimator 对比、混合数据类型、权重-only 量化、梯度累积
  - 内存与运行时对比：多模型多任务内存表、OPT-30B 运行时表
- **充分性**：覆盖分类/多选/生成/零样本推理多类任务，模型跨度从 350M 到 30B，精度覆盖 FP8–INT4，消融较完整，整体较为充分。
- **客观性与公平性存疑之处**：
  - 部分对比的精度组合不完全对齐（如 QuZO 的 W4A16 与 QServe 的 W4A8、LLM-FP4 的 W4A8 比较）。
  - 附录承认将 LLM-FP4 的校准集缩减为 8，可能影响基线表现。
  - 在 LLaMA-2 7B 的 INT W8A8 下 QuZO 仅 7 项中 4 项最优，并非全面领先。
  - 少样本设置样本量小，结果方差可能较大；超参搜索范围对 ZO 与 FO 不完全一致。

## 6. 主要结论与发现

- **精度-效率权衡**：随着量化精度下降，所有方法精度均下降，但 QuZO 下降最缓；在 **INT8/INT4 下持续优于一阶量化训练**，FP8 下与之相当。
- **零样本推理**：LLaMA-3 8B 上 QuZO 相比 FP16 仅下降 0.17%（W8A8）和 0.21%（W4A16），平均准确率最高领先其他量化方法 4.49%。
- **内存优势**：LLaMA-7B 微调中相比量化一阶方法内存降低约 2.94×–5.47×（正文另述 1.43×–2.89×；附录 4-bit OPT-1.3B 上 SST-2 降 2.8×、SQuAD 降 5.47×；8-bit LLaMA-2 7B 上 SST-2 降 3.2×）。
- **梯度估计质量**：Q-RGE2 显著优于 Q-RGE1；INT4 下 Q-RGE1 训练失败而 Q-RGE2 稳定收敛；LLaMA-13B 4-bit 上 Q-RGE2 在 SQuAD 领先超 10%。
- **消融发现**：增加查询数提升精度（DROP 上 1→10 提升 3.6%）；50% 稀疏度基本无损且提速 1.2×–2×，80% 稀疏度在 DROP 上明显退化。
- **运行时**：QuZO(4-bit) 单卡即可完成，总 GPU-hours 与 FO(4-bit) 相当（≈4.04 vs 4.05），相比 FO(FP32) 约降 4×。

## 7. 优点

- **理论严谨**：给出随机舍入无偏性与双扰动条件独立性证明，从数学上保证量化 RGE 的渐近无偏与收敛。
- **硬件友好**：完全规避反向传播与 STE，仅需前向传播，可无缝作为插件接入现有量化推理引擎，适配边缘/低精度硬件。
- **工程细节丰富**：混合 INT/FP 数据类型搜索、异常值检测、ZO 梯度累积、量化扰动与稀疏扰动等实用技巧。
- **实验覆盖面广**：多模型（350M–30B）、多任务类型、多精度、多基线，且同时覆盖全参数微调与 LoRA 两种范式。
- **内存与运行时的双重实证**：不仅有精度对比，还给出内存表与 GPU-hours 对比，实用性强。

## 8. 不足与局限

- **未实现全量化训练内核**：作者自述尚未用低精度 kernel 实现完整的量化训练框架，实际加速依赖后续 CUDA/硬件优化。
- **ZO 固有代价**：零阶方法需要更多训练步数（如 5120 vs 320），虽单步更省，但总步数与收敛效率仍是瓶颈。
- **数据一致性问题**：正文与附录的内存降低倍数（2.94×–5.47× vs 1.43×–2.89×）表述不完全一致，需读者交叉核对。
- **对比公平性风险**：部分基线精度组合不对齐、校准集被缩减、少样本设置方差大，可能影响结论的稳健性。
- **领先幅度有限**：在部分设置（如 LLaMA-2 INT W8A8）并非全面最优，优势主要体现在低比特与特定任务（SQuAD、DROP）。
- **应用限制**：方法依赖随机扰动的多次前向，扰动存储（即使量化后 110–410 MB/步）在大模型上仍有开销；对超低比特（INT3 及以下）仅做了梯度误差分析，未做完整下游验证。
- **评测偏差风险**：部分任务（如 DROP）在低比特下绝对精度仍偏低，实际部署价值需结合具体场景评估。

（完）
