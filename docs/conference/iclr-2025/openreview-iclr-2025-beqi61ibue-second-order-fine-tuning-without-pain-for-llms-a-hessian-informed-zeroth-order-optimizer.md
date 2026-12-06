---
title: "Second-Order Fine-Tuning without Pain for LLMs: A Hessian Informed Zeroth-Order Optimizer"
title_zh: 大语言模型的无痛二阶微调：一种Hessian信息引导的零阶优化器
authors: "Yanjun Zhao, Sizhe Dang, Haishan Ye, Guang Dai, Yi Qian, Ivor Tsang"
date: 2025-01-22
pdf: "https://proceedings.iclr.cc/paper_files/paper/2025/file/6bf82cc56a5fa0287c438baa8be65a70-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: Hessian引导零阶优化器扩展MeZO用于大模型微调
tldr: 一阶优化微调大模型因反向传播显存开销巨大，MeZO等零阶方法虽仅需两次前向即可省显存，但不同参数维度的曲率异质常导致收敛不稳甚至失败。论文提出HiZOO，首次利用对角Hessian信息增强零阶优化器，并给出理论证明与优化轨迹可视化。实验验证了其收敛稳定性与微调效果的改善。该工作表明引入二阶曲率信息是提升零阶微调稳定性的有效扩展方向。
source: ICLR-2025-Accepted
selection_source: topic_research
id: openreview-iclr-2025-beqi61ibue
canonical_id: "work:6630fa665edd39ff687b27ea"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://proceedings.iclr.cc/paper_files/paper/2025/file/6bf82cc56a5fa0287c438baa8be65a70-Paper-Conference.pdf"
official_link: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/6bf82cc56a5fa0287c438baa8be65a70-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-001.webp\", \"caption\": \"\", \"page\": 1, \"index\": 1, \"width\": 1018, \"height\": 1450}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-002.webp\", \"caption\": \"\", \"page\": 1, \"index\": 2, \"width\": 3004, \"height\": 2270}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-003.webp\", \"caption\": \"\", \"page\": 1, \"index\": 3, \"width\": 2864, \"height\": 2259}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-004.webp\", \"caption\": \"\", \"page\": 1, \"index\": 4, \"width\": 2818, \"height\": 1819}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-005.webp\", \"caption\": \"\", \"page\": 1, \"index\": 5, \"width\": 1953, \"height\": 2259}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-006.webp\", \"caption\": \"\", \"page\": 2, \"index\": 6, \"width\": 1300, \"height\": 1042}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-007.webp\", \"caption\": \"\", \"page\": 2, \"index\": 7, \"width\": 1300, \"height\": 1043}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-008.webp\", \"caption\": \"\", \"page\": 2, \"index\": 8, \"width\": 1300, \"height\": 1043}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-009.webp\", \"caption\": \"\", \"page\": 7, \"index\": 9, \"width\": 4380, \"height\": 1142}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-010.webp\", \"caption\": \"\", \"page\": 7, \"index\": 10, \"width\": 2835, \"height\": 2126}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-011.webp\", \"caption\": \"\", \"page\": 7, \"index\": 11, \"width\": 2535, \"height\": 2082}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-012.webp\", \"caption\": \"\", \"page\": 7, \"index\": 12, \"width\": 2583, \"height\": 2082}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-013.webp\", \"caption\": \"\", \"page\": 9, \"index\": 13, \"width\": 9600, \"height\": 7200}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-014.webp\", \"caption\": \"\", \"page\": 9, \"index\": 14, \"width\": 2898, \"height\": 2330}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-015.webp\", \"caption\": \"\", \"page\": 9, \"index\": 15, \"width\": 1716, \"height\": 858}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-016.webp\", \"caption\": \"\", \"page\": 9, \"index\": 16, \"width\": 1716, \"height\": 858}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-017.webp\", \"caption\": \"\", \"page\": 18, \"index\": 17, \"width\": 4018, \"height\": 2026}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-018.webp\", \"caption\": \"\", \"page\": 20, \"index\": 18, \"width\": 4000, \"height\": 1063}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-019.webp\", \"caption\": \"\", \"page\": 21, \"index\": 19, \"width\": 3591, \"height\": 896}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-020.webp\", \"caption\": \"\", \"page\": 22, \"index\": 20, \"width\": 886, \"height\": 665}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-021.webp\", \"caption\": \"\", \"page\": 22, \"index\": 21, \"width\": 886, \"height\": 665}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-022.webp\", \"caption\": \"\", \"page\": 22, \"index\": 22, \"width\": 886, \"height\": 665}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-023.webp\", \"caption\": \"\", \"page\": 23, \"index\": 23, \"width\": 3644, \"height\": 957}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-024.webp\", \"caption\": \"\", \"page\": 23, \"index\": 24, \"width\": 3415, \"height\": 898}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-025.webp\", \"caption\": \"\", \"page\": 23, \"index\": 25, \"width\": 3474, \"height\": 911}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-026.webp\", \"caption\": \"\", \"page\": 24, \"index\": 26, \"width\": 5280, \"height\": 2138}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-027.webp\", \"caption\": \"\", \"page\": 24, \"index\": 27, \"width\": 1732, \"height\": 1332}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-028.webp\", \"caption\": \"\", \"page\": 24, \"index\": 28, \"width\": 1726, \"height\": 1329}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-029.webp\", \"caption\": \"\", \"page\": 24, \"index\": 29, \"width\": 2194, \"height\": 1689}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-030.webp\", \"caption\": \"\", \"page\": 25, \"index\": 30, \"width\": 1720, \"height\": 1327}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-031.webp\", \"caption\": \"\", \"page\": 25, \"index\": 31, \"width\": 1720, \"height\": 1329}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-beqi61ibue/fig-032.webp\", \"caption\": \"\", \"page\": 25, \"index\": 32, \"width\": 1728, \"height\": 1323}]"
motivation: 一阶优化反向传播显存开销大，MeZO等零阶方法虽省显存，但参数维度曲率异质导致收敛不稳。
method: 提出HiZOO，首次利用对角Hessian信息增强零阶优化器，并给出理论证明与轨迹可视化。
result: 在测试函数与LLM微调上验证了收敛稳定性与优化轨迹的改善。
conclusion: 表明引入二阶曲率信息可显著提升零阶微调的稳定性与收敛表现。
---

## 摘要
微调大语言模型（LLMs）对于特定下游任务必不可少，但经典一阶优化器由于反向传播而需要难以承受的GPU内存。近期如MeZO等工作转向零阶优化器进行微调，通过两次前向传播大幅降低内存。然而，LLMs中不同参数维度上的异质曲率常导致模型收敛不稳定甚至失败。本工作提出HiZOO，一种对角Hessian信息引导的零阶优化器，这是首个利用对角Hessian增强ZOO以微调LLMs的工作。我们为HiZOO提供理论证明，并在测试函数上可视化优化轨迹，以说明其如何在处理异质曲率时改善收敛。在多种模型（RoBERTa、OPT、Phi-2和LLama3，参数量350M∼66B）上的大量实验表明，HiZOO显著减少训练步数并提升模型精度，同时保持ZOO的内存优势。例如，在SST2任务上，HiZOO在不同模型上相较MeZO实现8倍加速和更高精度。我们还提出HiZOO-L，将Hessian内存开销降至MeZO的10%，同时保持几乎相同的性能。与ZO-Adam相比，HiZOO-L仅使用50%的GPU内存就实现了4.3%的提升。代码见 https://anonymous.4open.science/r/HiZOO-27F8。

## Abstract
Fine-tuning large language models (LLMs) is necessary for specific downstream tasks, but classic first-order optimizer entails prohibitive GPU memory because of the back propagation. Recent works such as MeZO have turned to zeroth-order optimizers for fine-tuning, which reduce substantial memory by using two forward passes. However, heterogeneous curvatures across different parameter dimensions in LLMs often cause model convergence instability or even failure. In this work, we propose HiZOO, a diagonal Hessian informed Zeroth-Order Optimizer , which is the first work to leverage the diagonal Hessian to enhance ZOO for fine-tuning LLMs. We provide theoretical proof for HiZOO and visualize the optimization trajectories on test functions to illustrate how it improves convergence in handling heterogeneous curvatures. Extensive experiments on various models (RoBERTa, OPT, Phi-2 and LLama3, with 350M$\sim$66B parameters) indicate that HiZOO significantly reduces training steps and enhances model accuracy, while keeping the memory advantage of ZOO. For example, on SST2 task HiZOO achieves $8\times$ speedup and better accuracy over MeZO across different models. We also propose HiZOO-L, which reduces the Hessian memory cost to 10\% of the MeZO, while maintaining almost same performance. Compared with ZO-Adam, HiZOO-L achieves a 4.3\% improvement, just using 50\% of the GPU memory. Code is available at https://anonymous.4open.science/r/HiZOO-27F8.

---

## 论文详细总结（自动生成）

# 论文总结：HiZOO——Hessian 信息引导的零阶优化器

## 1. 核心问题与整体含义

- **研究背景**：微调大语言模型（LLM）是适配下游任务的关键步骤，但经典自适应一阶优化器（如 Adam/AdamW）依赖反向传播，GPU 显存开销随参数量急剧增长，成为大模型全参数微调的主要瓶颈。
- **已有方案**：MeZO 等零阶（ZOO）优化器仅用两次前向传播即可估计梯度，大幅降低显存，使消费级硬件微调 LLM 成为可能。
- **核心问题**：LLM 不同参数维度上存在**异质曲率（heterogeneous curvature）**，即二阶导数差异显著。MeZO 等纯一阶/零阶方法无法感知这种曲率差异，容易朝鞍点方向收敛，导致收敛缓慢、不稳定甚至失败。
- **整体含义**：论文提出 **HiZOO**，首次在零阶优化框架中引入**对角 Hessian** 作为预条件子，以极小的额外开销（每步多一次前向传播）换取曲率感知能力，从而加速并稳定 LLM 微调；同时提出低秩版本 **HiZOO-L** 进一步压缩 Hessian 存储开销。

## 2. 方法论

### 2.1 核心思想
- 用零阶方式（仅前向传播）估计**对角 Hessian**，并将其作为预条件矩阵 \(\Sigma_t\)，对梯度方向进行缩放：曲率大的维度更新步长小，曲率小的维度更新步长大，从而缓解异质曲率带来的收敛问题。
- 相比 MeZO 每步 2 次前向，HiZOO 每步需 **3 次前向**（中心点、正向扰动、负向扰动），无反向传播。

### 2.2 关键技术细节
- **梯度估计（SPSA 的预条件推广）**：给定对角 Hessian 近似 \(\Sigma_t\)，构造下降方向
  \[
  g_\mu(\theta_t)=\sum_{i=1}^{n}\frac{L(\theta_t+\mu\Sigma_t^{1/2}u_i)-L(\theta_t-\mu\Sigma_t^{1/2}u_i)}{2\mu n}\Sigma_t^{1/2}u_i
  \]
  并更新 \(\theta_{t+1}=\theta_t-\eta_t g_\mu(\theta_t)\)。
- **对角 Hessian 估计**：基于 MiNES 引理，利用三点差分
  \[
  \Delta L=L(\theta+\mu\Sigma^{1/2}u)+L(\theta-\mu\Sigma^{1/2}u)-2L(\theta)
  \]
  构造无偏估计
  \[
  \Sigma'_t=\frac{1}{2n}\sum_{i=1}^{n}\frac{\Delta L}{\mu^2}\left(\Sigma_t^{-1/2}u_iu_i^\top\Sigma_t^{-1/2}-\Sigma_t^{-1}\right)
  \]
  仅取对角并加绝对值，以 **EMA** 去噪更新：
  \[
  \Sigma_t^{-1}=(1-\alpha_t)\Sigma_{t-1}^{-1}+\alpha_t\,|\mathrm{diag}(\Sigma'_t)|
  \]
  存储开销为 \(O(d)\) 而非 \(O(d^2)\)。
- **HiZOO-L（低秩版本）**：借鉴 Adafactor，将 \(\hat\Sigma^{-1}\in\mathbb{R}^{p\times q}\) 分解为行向量 \(R\in\mathbb{R}^{p\times k}\) 与列向量 \(C\in\mathbb{R}^{k\times q}\)（\(k=1\)），按行/列分别做 EMA 更新，将 Hessian 相关内存进一步压缩至 MeZO 的约 10%。
- **算法流程（Algorithm 1）**：每步依次执行——采样 batch 与随机种子 → 计算中心损失 \(\ell\) → 正向扰动求 \(\ell_+\) → 负向扰动求 \(\ell_-\) → 重置参数 → 更新对角 Hessian → 计算投影梯度 → 用同一种子重采样 \(u_i\) 并逐参数更新。

### 2.3 理论分析
- 给出非凸优化假设（L-光滑、梯度有界方差、\(\Sigma_t\) 对角元有界）下的收敛性定理：适当选取步长后，HiZOO 可收敛至平稳点，收敛率为 \(O(1/\sqrt{T})\)，与经典零阶方法（Ghadimi & Lan, 2013）匹配。
- 在 3 个异质曲率测试函数上可视化优化轨迹，直观说明 HiZOO 能沿曲率大的方向优先更新，收敛快于 MeZO，甚至少于 Adam 所需步数。

## 3. 实验设计

### 3.1 模型与数据集
- **模型**：RoBERTa-large（350M）、Phi-2（2.7B）、Llama3（8B）、OPT 系列（1.3B / 13B / 30B / 66B）。
- **任务与数据集**：
  - 情感分类：SST-2、SST-5
  - 自然语言推理：SNLI、MNLI、RTE、CB
  - 主题分类：TREC
  - 其他分类/多选：WSC、WIC、COPA、MultiRC
  - 生成任务：SQuAD（F1 目标）
- **微调范式**：全参数微调（FT）、LoRA、Prefix-tuning。

### 3.2 Benchmark 与对比方法
- **Baseline**：Zero-shot、ICL、LP（线性探测）、FT（Adam）、PEFT（LoRA/Prefix）、MeZO、MeZO（PEFT）。
- **零阶变体对比**：ZO-SGD、ZO-SGD-MMT、ZO-SGD-Cons、ZO-SGD-Sign、ZO-Adam。
- **评价指标**：准确率（分类）、F1（非可微目标）、训练损失曲线、收敛所需步数、GPU 显存、每步墙钟时间。

## 4. 资源与算力

- 论文在附录 G 中报告了墙钟时间测量，使用 **NVIDIA A100（80GB）** GPU；附录 F 的显存测试也基于 A100（从 1×A100 到 16×A100 不等，随模型规模变化）。
- 明确说明：因 A100 之间**缺少 NV-Link 连接**，墙钟时间对比仅选取可在单卡 A100 上全参数微调的模型（RoBERTa-large、Phi-2、Llama3-8B、OPT-13B）。
- **未明确说明**：总 GPU 数量、总训练时长、总 GPU-hour 消耗等整体算力预算。文中仅给出单步时间（如 RoBERTa-large 上 MeZO 0.209s/step vs HiZOO 0.302s/step）与各模型显存占用表，未汇总总计算成本。

## 5. 实验数量与充分性

- **实验规模**：
  - 表 1：RoBERTa-large 在 6 个数据集、k=16 设置下对比 FT/PEFT/MeZO/HiZOO（含 5 次运行均值与标准差）。
  - 表 7：RoBERTa-large、k=512 的完整结果（含 LoRA/Prefix 多种组合）。
  - 表 2：Phi-2、Llama3、OPT-13B 在 7 个数据集上的对比。
  - 表 3/9：OPT-30B、OPT-66B 的大模型扩展实验。
  - 表 4：非可微目标（F1）实验（RoBERTa-large 与 OPT-13B）。
  - 表 5：与 6 种 ZO 变体的横向对比（含显存/时间倍数）。
  - 消融实验：EMA 平滑系数 \(\alpha_t\) 网格搜索（图 6/15）、每步估计次数 \(n\) 的影响（图 7/16）、省略 \([-\Sigma^{-1}]\) 项的影响（图 17）。
  - 测试函数轨迹可视化（3 个函数，图 3/8）。
- **充分性评价**：覆盖模型规模跨度大（350M–66B）、任务类型多样（分类/多选/生成）、微调范式全面（FT/LoRA/Prefix），并报告了 5 次运行的均值与标准差，整体较为充分。
- **客观性与公平性**：对比方法在同一实验设置下复现（MeZO 结果部分为复现），超参数网格在附录中给出；但部分 baseline（如 MeZO 在 k=512 下的结果）标注为“复现”，复现质量与原始报告可能存在差异；HiZOO 与 MeZO 的步数预算（100K/20K steps）不完全统一，可能影响公平性解读。

## 6. 主要结论与发现

- **收敛加速**：HiZOO 在 SST-2 上实现约 **8× 加速**，在 MNLI 上约 **4× 加速**，且精度优于 MeZO；RoBERTa-large 上平均绝对精度提升约 **3.5%**，SNLI/MNLI 上提升超过 6%。
- **大模型可扩展性**：在 OPT-66B 上，HiZOO（Prefix）相比 MeZO（Prefix）平均提升 **2.7%**，最高单项提升 **5.1%**。
- **内存效率**：HiZOO-L 仅比 MeZO 多 **<10%** 显存，性能几乎与 HiZOO 持平；相比 ZO-Adam，HiZOO-L 用 **50%** 的 GPU 内存实现 **4.3%** 的绝对提升。
- **非可微目标**：以 F1 为优化目标时，HiZOO 平均比 MeZO 高 **6.54%** 绝对值，说明零阶框架可直接优化不可微指标。
- **时间效率**：HiZOO 每步耗时约为 MeZO 的 **1.4–1.5×**（多一次前向），但因总步数大幅减少，整体墙钟时间仍显著更优。
- **理论保证**：证明了 HiZOO 在非凸设置下收敛至平稳点，收敛率与经典零阶方法一致。

## 7. 优点

- **首创性**：首次将**对角 Hessian** 引入零阶优化器用于 LLM 微调，思路清晰且与 MeZO 兼容性强（仅多一次前向）。
- **理论+实证结合**：既有非凸收敛性证明，又通过测试函数轨迹可视化直观解释“为何有效”，说服力较强。
- **内存设计巧妙**：对角 Hessian 将存储从 \(O(d^2)\) 降至 \(O(d)\)，HiZOO-L 进一步降至低秩 \(O(p+q)\)，在显存与性能间取得良好平衡。
- **实验覆盖广**：模型规模 350M–66B、任务类型多样、微调范式全面，且报告了多次运行的均值与标准差。
- **实用性强**：支持非可微目标优化（F1），对实际 NLP 评测指标优化有直接价值；代码开源。
- **工程细节完整**：附录给出超参数网格、显存明细、墙钟时间、消融实验，可复现性较好。

## 8. 不足与局限

- **额外前向开销**：每步需 3 次前向（MeZO 为 2 次），单步时间增加约 40–50%；在步数减少不够显著的任务上，总时间优势可能被抵消。
- **Hessian 估计噪声**：对角 Hessian 估计依赖随机扰动与有限差分，方差较大，需依赖 EMA 与超参数 \(\alpha_t\) 调节；\(\alpha_t\) 过大会导致梯度爆炸或训练失败（文中已指出）。
- **HiZOO-L 的精度损失**：低秩近似在部分任务（如 Llama3 的 WIC、OPT-13B 的 CB）上略低于 HiZOO，虽差距小但并非完全无损。
- **算力报告不完整**：未汇总总 GPU-hour 或总训练时长，难以评估整体计算成本；墙钟时间对比受限于单卡 A100 与无 NV-Link，未覆盖多卡分布式场景。
- **实验公平性细节**：部分 baseline 为复现结果，HiZOO 与 MeZO 的步数预算不完全一致；k=16 与 k=512 的设置下结论强度不同，需注意区分。
- **应用限制**：对角 Hessian 仅捕获各维度独立曲率，忽略参数间相关性；对高度耦合的损失 landscape 可能收益有限。方法仍属零阶范畴，理论上受维度灾难影响（虽在 LLM 上通过预条件缓解）。
- **与二阶方法对比缺失**：未与 Sophia、AdaHessian 等需要反向传播的二阶/准二阶方法在同等显存预算下直接对比，削弱了“二阶信息优势”的说服力。

（完）
