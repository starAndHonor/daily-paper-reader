---
title: "MobiZO: Enabling Efficient LLM Fine-Tuning at the Edge via Inference Engines"
title_zh: MobiZO：通过推理引擎实现边缘端高效 LLM 微调
authors: "Lei Gao, Amir Ziashahabi, Yue Niu, Salman Avestimehr, Murali Annavaram"
date: 2025-11-01
pdf: "https://aclanthology.org/2025.emnlp-main.1022.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 零阶LLM微调，用多次前向传播近似梯度
tldr: 在资源受限的边缘设备上对LLM进行个性化微调面临显存与算力瓶颈。本文观察到推理引擎可被改造用于微调，利用零阶优化通过多次前向传播近似梯度从而避免反向传播。针对直接套用的问题，MobiZO设计了适配推理引擎的高效零阶微调方案，使边缘端LLM个性化微调在显存受限下成为可能。
source: EMNLP-2025-Main
selection_source: topic_research
id: anthology-2025.emnlp-main.1022
canonical_id: "work:9c39b16c2346add2f10a15c9"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/emnlp-2025-main/anthology-2025emnlp-main1022/fig-001.webp\", \"caption\": \"\", \"page\": 5, \"index\": 1, \"width\": 512, \"height\": 512}]"
motivation: 边缘设备显存与算力受限，难以对LLM进行个性化微调。
method: 改造推理引擎，用零阶优化以多次前向传播近似梯度完成微调。
result: 在受限显存下实现边缘端LLM零阶微调，避免反向传播开销。
conclusion: 使资源受限设备上的LLM个性化微调成为可能。
---

## 摘要
大型语言模型（LLM）目前在大型云服务器上进行预训练和微调。下一个前沿是 LLM 个性化，即可以使用用户/任务特定数据对基础模型进行微调。鉴于此类私有数据的敏感性，理想情况下应在边缘设备上微调这些模型，以提升用户信任。然而，由于显著的内存和计算需求以及有限的基础设施支持，在资源受限的边缘设备上进行微调面临重大挑战。我们观察到，推理引擎（例如 ExecuTorch）可以通过利用零阶（ZO）优化来重新用于微调，该优化使用多次前向传播来近似梯度。尽管具有前景，但由于准确梯度估计所需的多次前向传播计算成本高昂，直接将 ZO 方法应用于边缘设备效率低下，且其在实际部署中很大程度上尚未被探索。我们提出 MobiZO，一个专为边缘设备设计的资源高效的 LLM 微调框架。MobiZO 结合了三项关键创新：（1）一种并行化随机梯度估计器，采用外循环和内循环并行性来消除顺序前向传播；（2）一个专门的多扰动 LoRA（MP-LoRA）模块，能够高效实现内循环和外循环并行性；（3）与 ExecuTorch 无缝集成以进行端侧训练，无需修改运行时。实验表明，MobiZO 在提高微调准确率的同时，实现了显著的运行时加速和内存节省，为 LLM 在实时端侧应用中的实际部署铺平了道路。代码见：https://github.com/leigao97/MobiZO 。

## Abstract
Large Language Models (LLMs) are currently pre-trained and fine-tuned on large cloud servers. The next frontier is LLM personalization, where a foundation model can be fine-tuned with user/task-specific data. Given the sensitive nature of such private data, it is desirable to fine-tune these models on edge devices to improve user trust. However, fine-tuning on resource-constrained edge devices presents significant challenges due to substantial memory and computational demands, as well as limited infrastructure support. We observe that inference engines (e.g., ExecuTorch) can be repurposed for fine-tuning by leveraging zeroth-order (ZO) optimization, which uses multiple forward passes to approximate gradients. While promising, direct application of ZO methods on edge devices is inefficient due to the high computational cost of multiple forward passes required for accurate gradient estimation, and their deployment has been largely unexplored in practice. We introduce MobiZO, a resource-efficient fine-tuning framework for LLMs specifically designed for edge devices. MobiZO combines three key innovations: (1) a parallelized randomized gradient estimator that employs both outer-loop and inner-loop parallelism to eliminate sequential forward passes, (2) a specialized Multi-Perturbed LoRA (MP-LoRA) module that enables efficient realization of both inner and outer loop parallelism, and (3) a seamless integration with ExecuTorch for on-device training, requiring no modifications to the runtime. Experiments demonstrate that MobiZO achieves substantial runtime speedups and memory savings while improving fine-tuning accuracy, paving the way for practical deployment of LLMs in real-time, on-device applications. Code available at: https://github.com/leigao97/MobiZO .

---

## 论文详细总结（自动生成）

# MobiZO 论文结构化总结

## 1. 核心问题与整体含义

- **研究动机**：LLM 个性化（用用户/任务私有数据微调基础模型）是下一个前沿，但私有数据敏感，理想情况应在边缘设备本地微调以提升用户信任。
- **现实瓶颈**：
  - 边缘设备（手机、嵌入式平台）内存与算力严重受限，微调需存储参数、梯度、激活和优化器状态。
  - 即使使用 PEFT 与内存高效微调，反向传播仍需保存中间激活（如 Llama 7B 需高达 45.6 GB 激活内存），远超边缘设备容量。
  - 现有端侧框架（ExecuTorch、TensorFlow Lite）主要面向推理，几乎不支持自动微分与反向传播。
- **潜在出路**：零阶（ZO）优化仅用前向传播估计梯度，可避免激活存储和反向传播支持，从而复用现有推理引擎。
- **直接套用的困难**：经典随机梯度估计器（RGE）需 2q 次前向传播，计算成本随 query 数线性增长，顺序执行在端侧极低效；且 ZO 在真实端侧部署几乎未被实践探索。
- **整体含义**：论文提出 MobiZO，一个面向边缘设备的资源高效 LLM 微调框架，目标是在不修改推理引擎运行时的前提下，把 ZO 微调真正落地到手机/边缘 GPU/NPU 上。

## 2. 方法论

### 核心思想
- 用 **多扰动 LoRA（MP-LoRA）** 将 RGE 所需的多次独立前向传播合并为一次批量前向，从而在保持多 query 精度收益的同时，消除顺序执行瓶颈。
- 同时利用 **外循环并行**（跨 query）与 **内循环并行**（正/负扰动），并通过 PEFT 大幅减少可训练参数，规避 MeZO 随机种子技巧带来的 O(d) 顺序参数操作。

### 关键技术细节

- **MP-LoRA 模块**
  - 基于 LoRA-FA（冻结 LoRA 的 A 矩阵，只训练 B 矩阵），预实验表明其优于 LoRA、DoRA、VeRA。
  - 输入批次复制 n 份，每份绑定一条扰动路径；共享冻结权重 W 与 A，仅对 B 做 n 份复制与扰动。
  - 层输出形式：`Y(n) = X(n)W + (X(n)A) ⊙ B(n)`，其中 ⊙ 表示每条路径与其对应扰动 B 的批量矩阵乘。
  - 由于 B 远小于 W，复制带来的内存开销可忽略；同时共享 W/A 提升权重数据局部性，摊薄外部内存访问成本。

- **外循环并行化**
  - 一次 MP-LoRA 调用使用 n = q 个独立扰动（或随机种子），并行执行 q 个 query。
  - 为保持每步计算量与 q=1 基线相当，按比例缩小每条路径的有效批大小 `E = B/q`，保持 `qE = B`。
  - 附带收益：更小的 E 减少 padding token，降低无效计算。

- **内循环并行化**
  - 每个 query 的 RGE 需要 +εz 与 −εz 两次前向；MobiZO 用一次 MP-LoRA 调用（n = 2q）同时处理正负扰动。
  - 梯度估计变为一次前向内完成：`g_i = (ℓ(+1) − ℓ(−1)) / (2ε)`。
  - 激活内存虽翻倍，但 ZO 不需跨层累积激活，整体仍可控；LoRA-B 可保留主副本、前向时动态实例化扰动副本。

- **算法流程（Algorithm 1 概要）**
  1. 采样 batch B；
  2. 对 i=1..q 并行：采样种子 s_i，生成 z_i ~ N(0, I)；
  3. 对 k∈{+1,−1} 并行：θ_l^(k) = θ_l + kεz_i，计算损失 ℓ^(k)；
  4. 计算 g_i = (ℓ^(+1) − ℓ^(−1)) / (2ε)，存种子与 g_i；
  5. 更新 θ_l ← θ_l − η · (1/q) Σ g_i z_i。

- **端侧适配（Mobile MP-LoRA）**
  - 将全部 MobiZO 逻辑封装进模块的 `forward` 函数，从而可被标准 ExecuTorch 导出与执行，无需修改运行时。
  - 因 ExecuTorch 不支持前向间重置随机种子，改为在内存中保存 B 的两个扰动版本，前向中计算差分、恢复无扰动权重并做投影梯度更新。
  - 通过 ExecuTorch 扩展 API 注册轻量噪声生成算子。

## 3. 实验设计

- **模型**：主实验 TinyLlama-1.1B、Llama2-7B；附录扩展 OPT-1.3B、Llama3.2-1B、Qwen3-0.6B、SmolLM-340M。
- **数据集/场景**：
  - GLUE：SST-2、RTE、MRPC、QQP、QNLI、WNLI；
  - SuperGLUE：BoolQ、WSC、WiC、MultiRC、COPA；
  - WinoGrande、ARC-Easy、ARC-Challenge。
  - 采用 next-word prediction + prompt 模板；小样本设定（训练 1000 / 验证 500 / 测试 1000）。
- **Benchmark 与对比方法**：
  - 一阶 FO-SGD（全参数 / LoRA-FA）；
  - 零阶 ZO-SGD 的 MeZO（q=1, B=16；全参数 / LoRA-FA）；
  - 零样本基线；
  - MobiZO（q=4, E=4；q=16, E=1），保持 qE=16 与 MeZO 相同计算预算、相同 20,000 步。
  - 附录还对比 FO-Adam、不同 PEFT、不同量化（FP16/INT8/NF4）、不同 q 值。
- **系统评测**：
  - 服务器端：单 NVIDIA A100 GPU，测量峰值内存与端到端 wall-clock 时间；
  - 端侧：NVIDIA Jetson Orin Nano（8GB，PyTorch 后端）与 OnePlus 12（12GB，Hexagon NPU + ExecuTorch v0.6.0）。
- **评价指标**：分类/多项选择用准确率，QA 类用 F1；系统指标为 sec/step、min/task、GB 峰值内存、加速比。

## 4. 资源与算力

- **服务器端**：系统性能测量主要在 **单张 NVIDIA A100 GPU** 上完成；附录表 4 中 FO-SGD 全参数实验因显存不足使用了 **2 张 A100 (40GB)** 分布式运行。
- **端侧设备**：
  - NVIDIA Jetson Orin Nano（8GB LPDDR5，1024 核 Ampere GPU，625MHz）；
  - OnePlus 12（12GB LPDDR5，Hexagon NPU，Qualcomm AI Engine Direct SDK v2.28.0）。
- **训练时长**：ZO 实验统一 20,000 步，FO 实验 1,000 步；论文报告了每任务运行时间（如 TinyLlama 约 24–62 分钟/任务，Llama2-7B 约 37–526 分钟/任务），但**未明确给出总 GPU 小时数或总能耗**。
- **精度设置**：ZO 使用 FP16 前向；FO 使用混合精度；端侧还测试 NF4/INT8 权重量化。

## 5. 实验数量与充分性

- **实验规模**：
  - 主表覆盖 2 个模型 × 6/10 个任务；
  - 内存效率表覆盖 3 种序列长度 × 3 种批大小 × 2 个模型；
  - 端到端时间图覆盖 2 个模型 × 多任务 × 4 种配置；
  - 端侧实验覆盖 Jetson（含 NF4 量化）与 Android NPU；
  - 附录包含：FO-Adam 对比、OPT-1.3B、Llama3.2-1B、Qwen3-0.6B、SmolLM-340M、8-bit/4-bit 量化、q∈{1,2,4,8,16} 扫描、外循环/内循环单独消融、per-task 运行时与内存明细。
- **充分性评价**：
  - 覆盖模型家族较广（LLaMA、OPT、Qwen、SmolLM），任务类型多样（分类、推理、多项选择），并做了 3 个随机种子平均，整体较为充分。
  - 消融实验清晰分离了外循环与内循环的贡献（表 17、18）。
  - **公平性**：MobiZO 与 MeZO 保持相同计算预算（qE=16、相同步数），对比公平；但 MeZO 在 Android 端因不兼容被省略，端侧对比不完全对等。
  - **局限**：Android NPU 仅测了 TinyLlama-1.1B；Llama2-7B 未在手机端验证；FO 训练在端侧因 OOM 完全缺席。

## 6. 主要结论与发现

- **精度**：在相同计算预算下，MobiZO 在多数任务上优于 MeZO；Llama2-7B 上 WiC 任务相比全参数 FO 基线最高提升 **8.1%**，TinyLlama 上最高提升 **7.5%**；增大 q、减小 E 普遍优于 q=1。
- **速度**：端到端训练相比 MeZO（Full）最高 **4.3×** 加速，相比 MeZO（LoRA-FA）最高 **1.9×**；内循环并行在 Jetson + NF4 上最高 **1.83×**。
- **内存**：MobiZO 内存略高于 MeZO（如 Llama2-7B、seq=256、bs=16 时 13.55→14.53 GB），但远低于 FO（>40 GB），使端侧微调可行。
- **端侧可行性**：在 Jetson 与 OnePlus 12 NPU 上成功完成微调且数值与服务器一致；Android NPU 在小 batch 下效率与 Jetson CUDA 相当（seq=128、有效 batch=16 时 5.76s vs 2.00s）。
- **兼容性**：与 Q-LoRA/权重量化兼容，8-bit/4-bit 量化下精度下降不显著；可无缝集成 ExecuTorch 且无需修改运行时。

## 7. 优点

- **问题切入点新颖**：将“推理引擎”重新定位为“微调引擎”，利用 ZO 无需反向传播的特性，绕开端侧缺乏自动微分支持的痛点。
- **MP-LoRA 设计巧妙**：借助 PEFT 把可训练参数压缩到 B 矩阵，使多扰动复制内存开销可忽略，同时规避 MeZO 种子技巧的 O(d) 顺序操作。
- **双重并行化系统性强**：外循环消除跨 query 顺序性，内循环消除正负扰动顺序性，并通过共享 W/A 提升数据局部性、摊薄权重加载成本。
- **工程落地扎实**：不修改 ExecuTorch 运行时、仅服务端改动即可部署；在真实手机 NPU 上验证，而非仅模拟环境。
- **实验公平性较好**：严格控制计算预算（qE 固定、步数一致）、多随机种子、多模型多任务、消融清晰。
- **开源代码**，可复现性较好。

## 8. 不足与局限

- **方法适用范围窄**：仅针对 RGE，未扩展到方差缩减型 ZO、自适应 query 选择等其他 ZO 方法。
- **超参数 q 仍需调**：虽推荐 q=4/16，但 q 增大到一定程度收益饱和甚至波动，缺乏自适应机制。
- **热约束未解决**：论文自述边缘设备长时间微调会因发热降频，未实现热感知调度。
- **静态资源假设**：假设计算/内存设置固定，未适配端侧动态资源波动。
- **端侧覆盖不均**：Android NPU 仅验证 TinyLlama-1.1B；7B 模型未在手机端测试；MeZO 基线在 Android 因不兼容缺席，端侧对比不完整。
- **内存开销仍存在**：内循环并行使激活翻倍，Llama2-7B 某些长序列任务内存增加可达 33%；相比 MeZO 仍有小幅内存上升。
- **精度仍落后于 FO**：多数任务上 MobiZO 仍不及 FO-SGD/FO-Adam，ZO 与一阶方法存在本质差距。
- **算力报告不完整**：未给出总 GPU 小时、能耗等可持续性指标；FO 实验需双卡 A100 40GB，复现门槛不低。

（完）
