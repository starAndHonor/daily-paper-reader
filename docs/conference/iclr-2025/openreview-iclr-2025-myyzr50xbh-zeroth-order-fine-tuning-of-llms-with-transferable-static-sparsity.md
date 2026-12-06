---
title: Zeroth-Order Fine-Tuning of LLMs with Transferable Static Sparsity
title_zh: 基于可迁移静态稀疏性的大语言模型零阶微调
authors: "Wentao Guo, Jikai Long, Yimeng Zeng, Zirui Liu, Xinyu Yang, Yide Ran, Jacob R. Gardner, Osbert Bastani, Christopher De Sa, Xiaodong Yu, Beidi Chen, Zhaozhuo Xu"
date: 2025-01-22
pdf: "https://proceedings.iclr.cc/paper_files/paper/2025/file/266983d0949aed78a16fa4782237dea7-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 10.0
evidence: 仅前向零阶微调，结合静态稀疏与量化降低显存
tldr: "零阶优化仅用前向传播即可微调大模型，但在手机、笔记本等显存受限设备上难以应用，因为这些场景常涉及权重量化，而零阶需要全精度扰动与更新。作者提出将静态稀疏零阶微调与量化结合，从预训练中迁移约0.1%的敏感参数作为固定稀疏子集进行微调，其余参数保持量化以降低显存。该流程使零阶微调能够在受限设备上高效运行。其贡献在于把稀疏选择与量化结合，拓展了零阶微调的落地场景。"
source: ICLR-2025-Accepted
selection_source: topic_research
id: openreview-iclr-2025-myyzr50xbh
canonical_id: "work:dae4ec3569a6433179858cef"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://proceedings.iclr.cc/paper_files/paper/2025/file/266983d0949aed78a16fa4782237dea7-Paper-Conference.pdf"
official_link: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/266983d0949aed78a16fa4782237dea7-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-001.webp\", \"caption\": \"\", \"page\": 7, \"index\": 1, \"width\": 512, \"height\": 512}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-002.webp\", \"caption\": \"\", \"page\": 7, \"index\": 2, \"width\": 512, \"height\": 512}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-003.webp\", \"caption\": \"\", \"page\": 7, \"index\": 3, \"width\": 512, \"height\": 512}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-004.webp\", \"caption\": \"\", \"page\": 7, \"index\": 4, \"width\": 447, \"height\": 512}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-005.webp\", \"caption\": \"\", \"page\": 7, \"index\": 5, \"width\": 1606, \"height\": 2048}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-006.webp\", \"caption\": \"\", \"page\": 31, \"index\": 6, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-007.webp\", \"caption\": \"\", \"page\": 31, \"index\": 7, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-008.webp\", \"caption\": \"\", \"page\": 31, \"index\": 8, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-009.webp\", \"caption\": \"\", \"page\": 31, \"index\": 9, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-010.webp\", \"caption\": \"\", \"page\": 31, \"index\": 10, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-011.webp\", \"caption\": \"\", \"page\": 31, \"index\": 11, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-012.webp\", \"caption\": \"\", \"page\": 31, \"index\": 12, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-013.webp\", \"caption\": \"\", \"page\": 31, \"index\": 13, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-014.webp\", \"caption\": \"\", \"page\": 31, \"index\": 14, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-015.webp\", \"caption\": \"\", \"page\": 31, \"index\": 15, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-016.webp\", \"caption\": \"\", \"page\": 31, \"index\": 16, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-017.webp\", \"caption\": \"\", \"page\": 31, \"index\": 17, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-018.webp\", \"caption\": \"\", \"page\": 31, \"index\": 18, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-019.webp\", \"caption\": \"\", \"page\": 31, \"index\": 19, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-020.webp\", \"caption\": \"\", \"page\": 31, \"index\": 20, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-021.webp\", \"caption\": \"\", \"page\": 31, \"index\": 21, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-022.webp\", \"caption\": \"\", \"page\": 31, \"index\": 22, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-023.webp\", \"caption\": \"\", \"page\": 31, \"index\": 23, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-024.webp\", \"caption\": \"\", \"page\": 31, \"index\": 24, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-025.webp\", \"caption\": \"\", \"page\": 31, \"index\": 25, \"width\": 2000, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-026.webp\", \"caption\": \"\", \"page\": 31, \"index\": 26, \"width\": 1861, \"height\": 940}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-027.webp\", \"caption\": \"\", \"page\": 32, \"index\": 27, \"width\": 1039, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-028.webp\", \"caption\": \"\", \"page\": 32, \"index\": 28, \"width\": 1039, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-029.webp\", \"caption\": \"\", \"page\": 32, \"index\": 29, \"width\": 956, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-030.webp\", \"caption\": \"\", \"page\": 32, \"index\": 30, \"width\": 1039, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-031.webp\", \"caption\": \"\", \"page\": 32, \"index\": 31, \"width\": 1039, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-032.webp\", \"caption\": \"\", \"page\": 32, \"index\": 32, \"width\": 956, \"height\": 809}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-033.webp\", \"caption\": \"\", \"page\": 32, \"index\": 33, \"width\": 1042, \"height\": 902}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-034.webp\", \"caption\": \"\", \"page\": 32, \"index\": 34, \"width\": 1042, \"height\": 902}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-myyzr50xbh/fig-035.webp\", \"caption\": \"\", \"page\": 32, \"index\": 35, \"width\": 958, \"height\": 902}]"
motivation: 零阶微调需全精度扰动，难以在涉及量化且显存受限的设备上部署。
method: "迁移预训练中约0.1%的敏感参数作为静态稀疏子集做零阶微调，其余参数量化以省显存。"
result: 在显著降低显存需求的同时实现了有效的零阶大模型微调。
conclusion: 稀疏选择与量化结合使零阶微调可用于移动端等资源受限场景。
---

## 摘要
零阶优化（ZO）是一种仅需前向传播即可微调大语言模型的内存高效策略。然而，在手机和笔记本电脑等内存受限场景中应用ZO微调仍具挑战性，因为这些场景通常涉及权重量化，而ZO需要全精度扰动和更新。在本研究中，我们通过将静态稀疏ZO微调与量化相结合来解决这一限制。我们的方法将预训练中一小部分（0.1%）的“敏感”参数以静态方式迁移到下游任务，并将微调集中于这组稀疏参数。其余未调优参数被量化，从而降低内存需求。我们提出的工作流程可在内存小于8GB的GPU设备上对Llama2-7B模型进行高效的ZO微调，同时优于全模型ZO微调性能和上下文学习。

## Abstract
Zeroth-order optimization (ZO) is a memory-efficient strategy for fine-tuning Large Language Models using only forward passes. However, applying ZO fine-tuning in memory-constrained settings such as mobile phones and laptops remains challenging since these settings often involve weight quantization, while ZO requires full-precision perturbation and update. In this study, we address this limitation by combining static sparse ZO fine-tuning with quantization. Our approach transfers a small, static subset (0.1%) of "sensitive" parameters from pre-training to downstream tasks, focusing fine-tuning on this sparse set of parameters. The remaining untuned parameters are quantized, reducing memory demands. Our proposed workflow enables efficient ZO fine-tuning of an Llama2-7B model on a GPU device with less than 8GB of memory while outperforming full model ZO fine-tuning performance and in-context learning.

---

## 论文详细总结（自动生成）

### 论文信息
- 题目：Zeroth-Order Fine-Tuning of LLMs with Transferable Static Sparsity
- 会议：ICLR 2025
- 方法名：SensZOQ（Sensitive ZO optimization + Quantization）

### 1. 核心问题与整体含义
- **研究动机**：零阶优化（ZO）只需前向传播即可微调大语言模型，无需反向传播、梯度缓存和激活缓存，因而在显存受限场景中很有吸引力。
- **关键矛盾**：ZO 需要对参数做全精度随机扰动和更新，而手机、笔记本、边缘设备等内存受限场景通常依赖权重量化；量化与全精度 ZO 扰动/更新不兼容。
- **已有稀疏 ZO 的不足**：动态稀疏 ZO 虽可减少每步扰动参数，但通常仍需保留稠密权重，且与量化结合会引入频繁量化/反量化；动态稀疏模式每步确定和应用的系统开销也较高，墙钟时间收益有限。
- **论文核心问题**：能否设计一种**极端静态稀疏**的 ZO 微调方法，使其易于与量化结合，并进一步降低 ZO 微调的内存需求？
- **整体含义**：论文提出将预训练阶段获得的、可迁移到下游任务的约 **0.1% 敏感参数**作为固定稀疏子集进行 ZO 微调，其余参数保持量化，从而支持在 **8GB 以下 GPU 显存**中微调 Llama2-7B，并面向端侧个性化场景。

### 2. 方法论
- **核心思想**：只对一小部分“敏感参数”做 ZO 扰动和更新，其余参数冻结并量化；敏感参数掩码在微调前确定，且可从预训练数据（如 C4）的梯度中提取并迁移到多个下游任务。
- **敏感参数定义**：给定参数 \(w\)、损失 \(f\) 和稀疏度 \(k\)，敏感掩码 \(m_k\) 是使 \(\|m\odot \nabla f(w)\|_2^2\) 最大的 top-\(k\) 坐标掩码，即选择坐标梯度平方/经验 Fisher 对角线最大的参数。
- **ZO 更新**：采用 SPSA 估计器，用 \(f(w+\epsilon z)-f(w-\epsilon z)\) 的损失差构造随机方向梯度估计；敏感稀疏 ZO-SGD 将扰动限制为 \(z\odot m_k\)，只更新敏感坐标。
- **静态稀疏实现**：将权重分解为 \(w_{\text{sparse}}=w\odot m_k\) 与 \(w_{\text{dense}}=w\odot(1-m_k)\)；微调时固定 \(w_{\text{dense}}\)，仅优化 \(w_{\text{sparse}}\)。这样可将 \(w_{\text{sparse}}\) 保持 FP16，将 \(w_{\text{dense}}\) 量化为 4-bit。
- **SensZOQ 工作流**：云端用预训练数据梯度提取敏感稀疏掩码；分解权重；量化稠密部分；将 FP16 稀疏参数与量化稠密参数下发到个人设备；设备端仅对稀疏参数做 ZO 微调；用户数据不必上传云端，具有隐私友好性。
- **理论解释**：
  - 从 SPSA 视角，敏感掩码最大化给定稀疏率下的损失差值幅度，有利于 ZO 探测下降方向。
  - 从 Fisher/Hessian 视角，敏感参数覆盖较大的 Hessian 对角线分量。
  - 定理 1 给出非凸收敛率：在敏感参数稀疏假设下，收敛项与 \(k/c\) 相关，优于全参数 ZO 的 \(d/T\) 形式；在 P.L. 条件下给出线性收敛形式。
- **工程实现**：论文讨论稀疏线性层的前向实现：大批量 ZO 训练时可将稀疏权重与稠密权重相加后做稠密矩阵乘；小批量自回归生成时使用稀疏加矩阵乘；与均匀整数量化结合时可使用缩放整数矩阵乘，避免频繁反量化。

### 3. 实验设计
- **模型**：主实验使用 Llama2-7B、Mistral-7B、OPT-6.7B；附录扩展到 Llama2-13B、OPT-13B。
- **主要 benchmark**：
  - SuperGLUE/分类与推理任务：SST-2、RTE、CB、BoolQ、WSC、WiC、COPA、WinoGrande。
  - 额外困难任务：8 个常识推理任务（Arc-E、Arc-C、HellaSwag、OBQA、PIQA、SIQA、BoolQ、WinoGrande）、数学题 AQuA、MMLU。
- **对比方法**：
  - SensZOQ：4-bit 量化稠密权重 + 0.1% C4 梯度敏感参数 ZO 微调。
  - 同量化底座上的 LoRA。
  - ZO Full FT（FP16 全参数 ZO 微调）。
  - Zero-shot、ICL。
  - FO-SGD/FO-Adam Full FT 作为参考，不参与排名。
- **稀疏掩码对比**：C4 梯度敏感掩码、任务梯度静态/动态敏感掩码、随机静态/动态子集、最大权重幅值、最小权重幅值、GraSP 等。
- **消融与分析**：
  - 不同稀疏率（约 \(10^{-5}\) 到 \(10^0\)）下的性能曲线。
  - 不同预训练数据源：C4、OpenWebMath、ArXiv、Wiki103。
  - 量化消融：OPT-13B 上移除 4-bit 量化后性能基本不变。
  - 梯度稀疏性、C4 与下游任务 top 梯度条目重叠率、跨模型/任务迁移性分析。
- **评估协议**：ZO 实验通常训练 20,000 步，batch size 多为 16（Mistral-7B MMLU 为 8）；每个设置重复 3 次随机试验，报告均值与标准差；部分表格仅报告均值。

### 4. 资源与算力
- 论文提到使用 Argonne Leadership Computing Facility 资源，并致谢 Amazon、Intel、Li Auto、Moffet AI 等支持。
- 具体硬件在附录中出现：Figure 15 的时间基准使用 **1 张 NVIDIA RTX A6000 + Intel Xeon Gold 6342 CPU**，以及 **NVIDIA A100-SXM4 40GB + AMD EPYC 7543P 32-Core CPU**；使用 PyTorch、HuggingFace Transformers、CUDA 12.2、Flash Attention 2。
- 训练设置：ZO 实验通常 20,000 步；小模型 FO-Adam 对比实验为 1,000 步、batch size 8。
- **未明确说明**：论文没有报告总 GPU 数量、总 GPU 小时、能耗、端侧设备实测功耗/延迟；因此无法从文中准确核算总计算成本。

### 5. 实验数量与充分性
- **实验规模较大**：覆盖 5 个 7B/13B 级模型、十余个下游任务、多种 ZO/FO/PEFT/ICL 基线，以及稀疏率、数据源、掩码类型、量化等消融。
- **重复性**：多数主表报告 3 次随机试验的均值与标准差，增强了结果可信度。
- **公平性设计**：
  - SensZOQ 与 LoRA 均在同一 4-bit 量化底座上比较，较能体现“同内存预算”下的方法差异。
  - ZO Full FT 使用 FP16，作为性能参照；FO 方法明确仅作参考、不参与排名。
  - 稀疏掩码对比中包含随机、权重幅值、GraSP 等强基线。
- **仍有限制**：
  - 任务以分类、多选和短答案 benchmark 为主，生成式开放任务覆盖不足。
  - 未系统比较多种量化算法，主要使用 SqueezeLLM 4-bit。
  - 未在真实手机/边缘设备上测量端到端延迟、能耗和用户体验。
  - 部分超参数按方法分别搜索，虽然合理，但不同基线的调参预算是否完全一致需要更细致说明。
  - 理论假设较强，实验上对假设的验证主要是梯度稀疏性和重叠率分析。

### 6. 主要结论与发现
- **极端静态稀疏有效**：仅优化约 0.1% 的敏感参数即可在多个任务上保持甚至超过 ZO Full FT 和 ICL 的平均性能。
- **稀疏模式可迁移**：由 C4 预训练数据梯度得到的静态敏感掩码可迁移到多个下游任务；其与任务梯度的重叠显著高于权重幅值等启发式基线。
- **内存收益显著**：SensZOQ 可在 **8GB 以下 CUDA 显存**中完成 Llama2-7B 的 ZO 微调，无需 CPU offloading，满足多种边缘/移动设备的内存约束。
- **性能表现**：在 Llama2-7B、Mistral-7B、OPT-6.7B 的 8 任务平均上，SensZOQ 优于 ZO Full FT、ICL 和同量化底座 LoRA；13B 模型上同样保持优势。
- **困难任务表现混合**：在常识推理和数学任务上总体有竞争力，但在 MMLU 上 SensZOQ 可能不如 ZO Full FT；论文认为这与 C4 与教育领域的数据分布不匹配有关，换用 OpenWebMath 可缩小差距。
- **静态稀疏曲线较平坦**：敏感参数从 10% 降到 0.1% 时性能损失较小，而随机或权重幅值掩码在极端稀疏下明显退化。

### 7. 优点
- **方法简洁且系统友好**：静态稀疏掩码一次确定，避免动态稀疏每步选掩码和频繁量化/反量化的开销，易与 4-bit 量化结合。
- **隐私与端侧友好**：用户数据留在设备端，仅需云端提供预训练梯度导出的稀疏掩码和量化模型，适合个性化微调场景。
- **理论与实证结合**：从 SPSA、Fisher/Hessian 角度解释敏感参数，并给出收敛率分析。
- **实验覆盖较广**：多模型、多任务、多稀疏掩码、多数据源和量化消融，且与同量化 LoRA 对比，结论较有说服力。
- **工程实现讨论细致**：给出稀疏线性层在训练/推理、均匀/非均匀量化下的多种前向实现建议。
- **开源实现**：提供代码链接，利于复现和后续研究。

### 8. 不足与局限
- **敏感掩码依赖预训练数据分布**：C4 是通用选择，但对 MMLU 等专家领域任务不如领域相关数据；若下游领域与预训练数据差异大，0.1% 静态稀疏可能不足。
- **任务覆盖偏分类/多选**：缺少长文本生成、对话、代码、工具调用等开放生成任务的系统评估。
- **端侧验证不足**：论文主要报告 CUDA 显存 profiling，未在真实手机/笔记本上测量延迟、能耗、热约束和端到端体验。
- **量化评估有限**：主要使用 SqueezeLLM 4-bit，未充分比较 GPTQ、AWQ、uniform/non-uniform 量化等对 ZO 稀疏微调的影响。
- **理论假设较强**：如经验 Fisher 近似 Fisher/Hessian、敏感参数满足 \(c\gg k/d\) 的稀疏覆盖假设；实际任务中的偏离程度未完全量化。
- **复杂任务仍有差距**：MMLU 上不如 ZO Full FT，数学任务提升有限，说明极端稀疏对知识密集型任务可能受限。
- **计算成本报告不完整**：未给出总 GPU 小时、能耗、端侧内存之外的系统指标；难以全面评估实际部署成本。
- **公平性细节可加强**：不同方法的学习率搜索空间和调参预算虽大体合理，但完全等预算比较仍需更明确说明。

（完）
