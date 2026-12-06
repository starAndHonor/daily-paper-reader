---
title: "MUZO: Leveraging Multiple Queries and Momentum for Zeroth-Order Fine-Tuning of Large Language Models"
title_zh: MUZO：利用多重查询与动量进行大语言模型零阶微调
authors: "Yuezhang Peng, Yuxin Liu, Fei Wen, Xie Chen"
date: 2025-11-01
pdf: "https://aclanthology.org/2025.emnlp-main.432.pdf"
tags: ["query:zeroth-order"]
score: 10.0
evidence: 免反向传播的多次查询方差缩减零阶大模型微调
tldr: 大模型规模增长使一阶微调因需存储激活值而显存开销巨大，MeZO 以有限差分实现免反向传播但梯度估计方差偏高。本文提出 MUZO，采用多次查询的方差缩减策略并对多个梯度估计取平均，同时结合动量以稳定更新过程。摘要表明该方法在保持 MeZO 低显存优势的同时改善了零阶微调的梯度估计质量。这为零阶大模型微调提供了更有效的查询利用与动量稳定方案。
source: EMNLP-2025-Main
selection_source: topic_research
id: anthology-2025.emnlp-main.432
canonical_id: "work:ac3dee6562473e6e254795f9"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
motivation: 模型规模增大后，一阶微调需存储激活值导致显存开销过大，而 MeZO 的零阶梯度估计方差偏高。
method: 提出多次查询的零阶优化方法，基于方差缩减的多查询梯度估计取平均，并引入动量。
result: 在保持免反向传播低显存优势的前提下，提升了零阶微调的梯度估计质量与训练稳定性。
conclusion: 多查询与动量结合为免反向传播的大模型零阶微调提供了更有效的实现路径。
---

## 摘要
在下游任务上微调预训练大语言模型（LLM）已在多个领域取得显著成功。然而，随着模型规模增大，传统一阶微调算法由于需要为反向传播（BP）存储激活值，会带来大量内存开销。无需 BP 的内存高效零阶优化（MeZO）方法通过有限差分估计梯度，避免存储激活值，已被证明是微调大语言模型的一种可行方法。本文提出多重查询内存高效零阶（MUZO）方法，该方法基于方差缩减的多重查询来获得梯度估计的平均值。当与 Adam 优化器结合时，MUZO-Adam 在微调多种 LLM 时展现出优越性能。此外，我们为 MUZO-Adam 优化器的收敛性提供了理论保证。大量实验表明，MUZO-Adam 比 MeZO-SGD 收敛得更好，并在下游分类、多项选择和生成任务上达到接近一阶优化器的性能。

## Abstract
Fine-tuning pre-trained large language models (LLMs) on downstream tasks has achieved significant success across various domains. However, as model sizes grow, traditional first-order fine-tuning algorithms incur substantial memory overhead due to the need for activation storage for back-propagation (BP). The BP-free Memory-Efficient Zeroth-Order Optimization (MeZO) method estimates gradients through finite differences, avoiding the storage of activation values, and has been demonstrated as a viable approach for fine-tuning large language models. This work proposes the Multiple-query Memory Efficient Zeroth-Order (MUZO) method, which is based on variance-reduced multiple queries to obtain the average of gradient estimates. When combined with Adam optimizer, MUZO-Adam demonstrates superior performance in fine-tuning various LLMs. Furthermore, we provide theoretical guarantees for the convergence of the MUZO-Adam optimizer. Extensive experiments empirically demonstrate that MUZO-Adam converges better than MeZO-SGD and achieves near first-order optimizer performance on downstream classification, multiple-choice, and generation tasks.

---

## 论文详细总结（自动生成）

# MUZO 论文中文结构化总结

## 1. 核心问题与研究动机

- **背景**：大语言模型（LLM）在下游任务微调已成为主流范式，但模型规模增长使显存成为核心瓶颈。
- **一阶微调的痛点**：反向传播（BP）需存储激活值。文中举例，用 Adam 全参微调 7B 的 Llama-2 至少需 70GB 显存，远超消费级 GPU 上限。
- **PEFT 的局限**：LoRA、Prefix-Tuning 等虽只训练不到 1% 参数，但仍需为 BP 存储激活值，显存开销仍可达推理的数倍。
- **MeZO 的贡献与不足**：MeZO 用两次前向的有限差分估计梯度，免除 BP 与激活缓存，实现“推理显存微调”。但其配套 ZO-SGD 直接用当前步梯度更新，存在不稳定、收敛慢的问题；ZO-Adam 虽引入一阶/二阶矩平滑，但零阶梯度估计噪声极大，矩估计同样被噪声污染，性能受限。
- **本文目标**：在保持 MeZO 低显存优势的前提下，降低零阶梯度估计方差，并让动量类优化器（Adam、SGD-Momentum）能高效用于多次查询（multi-query）零阶微调。

## 2. 方法论

### 2.1 核心思想
- 提出 **MUZO（Multiple-query Memory-Efficient Zeroth-Order）**：每个训练步用 q 次独立查询的有限差分梯度估计取平均，以方差缩减方式获得更完整的梯度估计。
- 关键创新是**逐层随机种子缓存**：让多次查询的完整梯度估计可以在时间与内存上都高效地重建，从而兼容动量优化器。

### 2.2 算法流程（两步循环）
- **梯度估计阶段**：对 j = 1…q 次查询，依次执行“加扰动 ϵz → 前向得 ℓ+ → 减 2ϵz → 前向得 ℓ− → 恢复扰动”，计算投影梯度 `proj_grad = (ℓ+ − ℓ−)/2ϵ`；同时为每个“查询-层”对采样并缓存随机种子，存入二维数组 `seeds`。
- **权重更新阶段**：对每个权重矩阵 θᵢ，用缓存的种子以 **O(1)** 时间复杂度和内存重建扰动向量 z，累加 q 次查询的 `z · proj_grad` 并取平均，得到该层完整梯度，再送入优化器更新。

### 2.3 与常规 q-SPSA MeZO 的对比
- 常规 q-SPSA 需缓存所有参数规模的梯度，或引入第三层循环导致更新复杂度扩大 N 倍；且因扰动按顺序生成，取某个 θᵢ 的 z 需先遍历前 i−1 层，复杂度 O(N)。
- MUZO 通过逐层种子缓存将复杂度降为 O(1)，从而可把完整 q 查询梯度直接喂给 Adam 等动量优化器。

### 2.4 MUZO-Adam 与 MUZO-QAdam
- **MUZO-Adam**：用 q 查询平均梯度 ĝ⁽ᑫ⁾ 替代单查询梯度，更新一阶矩 `mₜ = β₁mₜ₋₁ + (1−β₁)ĝ⁽ᑫ⁾`、二阶矩 `vₜ = β₂vₜ₋₁ + (1−β₂)(ĝ⁽ᑫ⁾)²`，再做逐坐标更新 `V̂ₜ = diag(max(vₜ, vₜ₋₁))`、`θₜ₊₁ = θₜ − ηV̂ₜ⁻¹ᐟ²mₜ`。
- **MUZO-QAdam**：将 Adam 的一阶/二阶矩量化到 **FP8** 存储（含 clamp 到 FP8 表示范围、量化、计算时反量化），权重扰动与前向仍保持 FP16/FP32。动机是零阶梯度本身噪声大，矩只需近似方向，无需高精度。

### 2.5 理论保证
- **引理 4.1**：q 查询平均估计是无偏的。
- **引理 4.2**：方差上界从 σ² 降为 σ²/q。
- **引理 4.3**：MUZO-Adam 一阶矩稳态方差降为 MeZO-Adam 的 1/q；二阶矩方差中两项分别按 1/q 与 1/q² 缩减。
- **定理 4.4**：在 L-光滑与有界方差假设下，MUZO-Adam 收敛率为 `O(d/√T + d²/T)`（d 为参数维度，T 为迭代步数）。

### 2.6 低秩扩展（附录 D）
- 将 MUZO 与 LoZO 结合：对频繁采样的 Uᵢ 用随机种子技巧，对惰性采样的 Wᵢ 保留缓存，得到低秩 MUZO，可进一步压缩内存。

## 3. 实验设计

### 3.1 模型
- RoBERTa-Large（350M，掩码语言模型）
- OPT-13B、Llama-2-7B、Vicuna-V1.5-7B（自回归模型）

### 3.2 数据集与场景
- **RoBERTa-Large**：GLUE/SuperGLUE 子集 SST-2、SST-5、SNLI、MNLI、RTE、TREC，分 few-shot（k=16）与 many-shot（k=512）两种设定。
- **自回归模型**：SST-2、RTE、CB、BoolQ、WSC、WIC、MultiRC、COPA、ReCoRD、SQuAD、DROP，覆盖分类、多项选择、生成三类任务；每任务随机采样 1000/500/1000 作为训练/验证/测试。
- 大模型实验结合 LoRA 进行。

### 3.3 对比基准
- Zero-shot、MeZO-SGD、MeZO-SGD-M（SGD-Momentum）、MeZO-Adam、LoZO-SGD、LoZO-SGD-M、MUZO-SGD、MUZO-Adam、MUZO-QAdam，以及一阶 Adam 全参微调（FT，作为上界参考）。
- 所有 ZO 方法统一控制**总前向次数**（2×q×训练步数）：RoBERTa 上 MeZO 设 100,000 步、MUZO 设 100,000/q 步；OPT-13B 上 MeZO 20,000 步、MUZO 20,000/q 步；FT 统一 1,000 步。

### 3.4 额外分析实验
- **内存对比**（表 4）：OPT-2.7B 在 SST-2 上测 GPU 峰值显存（含/不含 LoRA）。
- **计算成本**（表 5）：RoBERTa-Large 在 RTE 上测 GPU 小时与总前向次数。
- **查询数消融**（表 6、图 3）：q ∈ {1, 2, 4, 8, 16, 32}，在 SNLI/RTE/TREC 上评估。
- **损失曲线**（图 2）：MNLI、RTE、TREC 上不同方法的训练损失随前向次数变化。

## 4. 资源与算力

- 文中明确提到实验在 **Nvidia GeForce RTX 3090 与 A800 GPU** 上运行，但**未说明 GPU 数量、具体训练总时长或总算力规模**。
- 表 5 给出了 RoBERTa-Large 在 RTE（batch=64）上的 GPU 小时：MeZO-SGD 21.3 h、MUZO-QAdam 6.51 h、FO-Adam 2.12 h（FO-Adam 因显存需 4 步梯度累积，故前向次数为训练步数的 4 倍）。
- 大模型（OPT-13B、Llama-2-7B、Vicuna-7B）的 GPU 小时未逐一报告。

## 5. 实验数量与充分性

### 5.1 实验规模（粗略统计）
- **表 1**：RoBERTa-Large × 6 数据集 × 2 种 shot 设定 × 10 种方法 ≈ 120 组配置。
- **表 2**：OPT-13B × 11 任务 × 6 种方法 ≈ 66 组配置。
- **表 3**：Llama-2-7B 与 Vicuna-7B × 2 任务 × 7 种方法 ≈ 28 组配置。
- **表 6**：查询数消融 3 数据集 × 6 个 q 值 = 18 组。
- 另有内存（表 4）、计算成本（表 5）、损失曲线（图 2、图 3）等分析。
- 合计上百组训练配置，覆盖 4 个模型、约 15 个数据集/任务、3 类任务形态。

### 5.2 充分性与公平性评估
- **充分性较高**：覆盖小模型到大模型、分类/选择/生成三类任务、全参与 LoRA 两种微调模式、few-shot 与 many-shot 两种数据规模，并配有查询数消融与内存/耗时分析。
- **公平性措施**：
  - 统一总前向次数，避免 MUZO 因更多前向而“天然占优”；
  - 作者声明“重新跑了所有实验以获得公平比较，报告数字为多次平均”；
  - 表中用灰色标注 FT 上界，加粗/下划线区分最优与次优；
  - 对 MeZO、LoZO、MUZO 使用统一超参网格搜索（表 7、表 8）。
- **仍存在的潜在偏差**：
  - 超参网格较窄（如学习率仅 2–3 个候选），且 MUZO 刻意使用更高学习率，可能放大其优势；
  - FT 只跑 1,000 步，与 ZO 方法的步数预算差异大，性能对比更多是“参考上界”而非严格等算力比较；
  - 部分任务（如 DROP）所有 ZO 方法均接近 zero-shot，区分度有限。

## 6. 主要结论与发现

- **MUZO-Adam / MUZO-QAdam 在大多数任务上优于 MeZO-SGD、MeZO-Adam 与 LoZO**，在 few-shot 设定下优势尤其明显，性能接近一阶 FT。
- **动量补偿了欠训练**：MUZO-SGD 在 many-shot 下有时不如 MeZO-SGD（如 SST-5），原因是相同前向预算下训练步数减少；而 MUZO-Adam 通过动量平滑持续优于单查询方法。
- **收敛特性**：MUZO-Adam 需要较慢的 warmup 才能找到优化方向，早期可能落后于 ZO-SGD（如 RTE），但随步数累积收敛显著加速；MUZO-QAdam 曲线与 MUZO-Adam 几乎一致，仅在 loss < 1e−5 时因 FP8 精度提前收敛。
- **方差缩减有效**：图 3 显示查询数增加使损失曲线更平滑；但 q 过大时因固定前向预算导致 epoch 减少，性能反而下降，q=8 左右较优。
- **内存优势**：结合 LoRA 时，MUZO-Adam 仅需约 13.1GB，与 MeZO-SGD 的 13.0GB 几乎持平；不结合 LoRA 时 MUZO-Adam 需 35.2GB，MUZO-QAdam 降至 18.5GB（MeZO-SGD 为 13.6GB），量化显著降低优化器状态开销。
- **计算成本**：MUZO-Adam 相比 MeZO 减少约 70% 的 GPU 小时与前向次数，但仍需约 3 倍于 FO-Adam 的 GPU 小时。

## 7. 优点

- **问题切中要害**：针对 MeZO 方差大、难以与 Adam 结合的核心缺陷，提出可落地的多查询 + 动量方案。
- **工程技巧优雅**：逐层随机种子缓存把“重建完整 q 查询梯度”的复杂度从 O(N) 降到 O(1)，是让 q-RGE 真正兼容 Adam 的关键。
- **理论完整**：给出无偏性、方差缩减（1/q、1/q²）、矩稳态方差与收敛率证明，理论与算法设计对应紧密。
- **实用性强**：MUZO-QAdam 用 FP8 量化矩状态，在几乎不损失收敛速度的前提下大幅降低显存；与 LoRA 结合可做到“推理显存微调”。
- **实验覆盖广**：4 个模型、15 个左右任务、分类/选择/生成三类场景，且统一前向预算、重跑基线，公平性意识较强。
- **分析维度全**：除精度外，还报告内存、GPU 小时、损失曲线、查询数消融，便于读者判断实际部署代价。
- **可扩展**：方法可推广到 SGD-Momentum、LoZO 低秩采样、Sparse-MeZO 等变体。

## 8. 不足与局限

- **与一阶方法仍有明显差距**：作者自述 MUZO-Adam 相比 FO-Adam 仍有约 2% 精度下降，且至少需 3 倍 GPU 小时；零阶方法的收敛效率本质受维度 d 制约。
- **warmup 依赖**：MUZO-Adam 早期收敛慢，甚至在部分任务上落后 ZO-SGD，对学习率与训练步数较敏感。
- **全参场景显存仍偏高**：不结合 LoRA 时 MUZO-Adam 比 MeZO-SGD 多约 150% 显存；QAdam 虽降到 50% 以下，但最优方案仍依赖 LoRA，方法收益与 PEFT 强耦合。
- **QAdam 精度损失**：FP8 量化在 loss < 1e−5 时导致提前收敛，虽对多数任务影响小，但在需要精细收敛的场景可能受限。
- **超参搜索范围有限**：学习率、ϵ、q 的网格较小，未报告多次运行的方差/置信区间，“平均结果”的统计显著性未量化。
- **算力信息不完整**：未说明 GPU 数量与总训练时长，大模型实验的 GPU 小时未逐一披露，复现成本难以精确估计。
- **任务覆盖偏差**：生成类任务（SQuAD、DROP）上各 ZO 方法提升有限，结论主要在分类/多项选择任务上更显著；未涉及多语言、长文本、指令跟随等更复杂场景。
- **理论假设较强**：L-光滑、有界方差、Lipschitz 连续性等标准假设在 LLM 非凸训练中未必严格成立；收敛率仍含 d 与 d² 项，维度灾难未根本解决。

（完）
