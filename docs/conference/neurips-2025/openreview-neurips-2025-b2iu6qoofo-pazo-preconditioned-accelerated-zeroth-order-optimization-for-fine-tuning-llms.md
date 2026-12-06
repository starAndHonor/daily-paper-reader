---
title: "PaZO: Preconditioned Accelerated Zeroth-Order Optimization for Fine-Tuning LLMs"
title_zh: PaZO：用于大语言模型微调的预条件加速零阶优化
authors: "Hanzhen Zhao, Shihong Ding, Cong Fang, Zhouchen Lin"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/a14193e9d9fb0b03af0b717de1cac8ac-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 面向大模型微调的预条件加速零阶优化
tldr: 零阶随机梯度下降在微调大模型时收敛速度不理想。作者从理论上证明预条件的必要性，提出预条件同步扰动随机近似PSPSA及实用版PaZO，取预条件阶数为负二分之一以获得更优收敛率，并用对角Hessian估计与滑动平均稳定训练。该工作为高效零阶大模型微调提供了收敛性保障与实用算法。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-b2iu6qoofo
canonical_id: "work:ce42ee8f637e842d7a9ce27a"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/a14193e9d9fb0b03af0b717de1cac8ac-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/a14193e9d9fb0b03af0b717de1cac8ac-Abstract-Conference.html"
conference_acceptance_status: accepted
motivation: 零阶SGD单独难以达到理想收敛率，需引入预条件以加速大模型微调。
method: 提出预条件同步扰动随机近似PSPSA及实用版PaZO，用对角Hessian估计和滑动平均稳定训练。
result: 理论分析表明取负二分之一阶预条件可获更优收敛率，实用版提升了训练稳定性。
conclusion: 该工作为带收敛保证的高效零阶大模型微调提供了新算法。
---

## 摘要
本文提出了 PaZO，一种用于微调大语言模型（LLMs）的预条件加速零阶优化算法。首先，我们从理论上证明了零阶优化中预条件的必要性，证明仅使用零阶随机梯度下降（ZO-SGD）无法达到理想的收敛速率。在此基础上，我们提出了预条件同时扰动随机逼近（PSPSA）以及 PaZO 的理论版本，并证明在 PSPSA 中将预条件子的阶数设为 -1/2 可使 PaZO 获得改进的收敛速率。此外，我们设计了 PaZO 的实用版本，通过对角 Hessian 估计与移动平均技术稳定训练。在 RoBERTa-large 和 OPT 等模型上针对多样化下游任务开展的大量实验表明了 PaZO 的有效性。与其他零阶基线相比，PaZO 在多种模型和任务上取得了更好的性能。

## Abstract
This paper introduces PaZO, a preconditioned accelerated zeroth-order optimization algorithm for fine-tuning large language models (LLMs).      First, we theoretically demonstrate the necessity of preconditioning in zeroth-order optimization, proving that zeroth-order stochastic gradient descent (ZO-SGD) alone fails to achieve the ideal convergence rate.     Building on this, we propose a Preconditioned Simultaneous Perturbation Stochastic Approximation (PSPSA) and theoretical version of PaZO, and demonstrate that setting the order of preconditioner as $-1/2$ in PSPSA yields the improved convergence rate for PaZO.     Moreover, we design a practical version of PaZO that stabilizes training via diagonal Hessian estimate and moving average technique.  Extensive experiments on diverse downstream tasks with models like RoBERTa-large and OPT show PaZO’s effectiveness.  Compared to other zeroth-order baselines, PaZO achieves better performance across models and tasks.

---

## 论文详细总结（自动生成）

# PaZO 论文结构化总结

## 1. 核心问题与整体含义

- **背景**：微调大语言模型（LLM）是适配下游任务与对齐人类偏好的主流方法，但随着模型规模扩大，反向传播需缓存激活值与历史梯度，显存开销急剧上升。参数高效微调（PEFT）虽减少可训练参数，仍需缓存大量激活。零阶优化（ZO）仅通过前向传播估计梯度，使单张消费级 GPU 微调十亿级参数模型成为可能（如 MeZO），成为资源受限场景的关键方法。
- **核心问题**：一阶优化中 Adam/AdamW 等预条件方法已被证明可加速收敛，但在零阶优化中，能否/是否有必要引入预条件（Hessian 信息）尚缺乏系统讨论。作者将其拆解为三个递进问题：
  - **A. 零阶优化是否真的需要预条件？**
  - **B. 若需要，如何选择最优预条件阶数以获得最快收敛？**
  - **C. 实践中如何通过零阶扰动有效估计 Hessian 并提升下游性能？**
- **研究意义**：论文试图从理论层面厘清“预条件在零阶优化中是否有效”这一反直觉问题（一阶最小二乘中 SGD 已达信息论下界、预条件无增益），并给出可证明、可落地的算法，为高效 LLM 微调提供收敛性保障。

## 2. 方法论

### 2.1 核心思想

- 提出**预条件同步扰动随机近似（PSPSA）**：在 SPSA 的扰动方向中引入 Hessian 的负幂次 $H^{-\alpha}$，使零阶梯度估计等价于 $H^{-2\alpha}$ 预条件后的梯度；再配合理论形式 PaZO 的梯度下降更新，分析收敛率随 $\alpha$ 的变化，从而确定最优阶数。

### 2.2 关键技术细节

- **PSPSA 定义**（式 2）：
  $$\tilde{\nabla}F(\theta_t) = \frac{F(\theta_t + \mu H_t^{-\alpha}u) - F(\theta_t - \mu H_t^{-\alpha}u)}{2\mu}\cdot H_t^{-\alpha}u,\quad u\sim\mathcal{N}(0,I_d)$$
  其中 $\mu$ 为扰动尺度，$\alpha\in[-1/2,1/2]$ 为预条件阶数。忽略高阶项后期望为 $H_t^{-2\alpha}\nabla f(\theta_t)$，即等价于 $H^{-2\alpha}$ 预条件梯度；$\alpha=0$ 时退化为 SPSA/ZO-SGD。
- **理论形式 PaZO**（式 3）：$\theta_{t+1} = \theta_t - \eta\tilde{\nabla}F(\theta_t)$。
- **理论结论一（必要性，定理 3.5，最小二乘）**：收敛率主导项为 $D_\alpha/T$，其中 $D_\alpha = \mathrm{tr}(H^{2\alpha-1})\cdot\mathrm{tr}(H^{1-2\alpha})$。由 Cauchy–Schwarz 不等式 $D_\alpha \ge d^2$，等号当且仅当 $\alpha=1/2$。故仅 ZO-SGD（$\alpha=0$）无法达到理想速率 $\tilde{O}(d^2/T)$，**零阶优化确实需要预条件**。
- **理论结论二（最优阶数，定理 3.8，一般函数）**：一般光滑函数下主导项与定理 3.5 一致，**当且仅当 $\alpha=1/2$**（即使用 $H^{-1/2}$ 作为扰动预条件、$H^{-1}$ 作为梯度预条件）时达到最快收敛率 $\tilde{O}(d^2/T)$。
- **近似 Hessian 分析（附录 B，定理 B.2）**：当 Hessian 估计误差可控时，主导项为 $3d^2\sigma^2(\kappa(H^*))^{2-4\alpha}/T$，同样在 $\alpha=1/2$ 时最优，与精确 Hessian 结论一致。

### 2.3 实用版 PaZO（算法 1）流程

1. **Step 1 扰动参数**：用对角 Hessian 估计 $\Sigma_{t-1}^{-1/2}$ 作为预条件进行 PSPSA 扰动，两次前向得 $\ell_+,\ell_-$，另加一次无扰动前向得 $\ell$。
2. **Step 2 估计对角 Hessian**：
   - 由 $\tilde{g}=(\ell_+-\ell_-)\Sigma_t^{1/2}u/2\mu$ 得到无偏零阶梯度；
   - 构造含梯度信息的修正项 $\tilde{\Sigma}=((1-\beta_1)\Sigma_{t-1}^2+\beta_1\cdot\mathrm{diag}^2(\tilde{g}\circ\tilde{g}))^{1/2}$；
   - 利用 $\frac{\ell_++\ell_--2\ell}{\mu^2}=I+O(\mu)$ 与恒等式 (11)，得到无偏对角 Hessian 估计 $\hat{\Sigma}_t=\frac{1}{2\mu^2}(\ell_++\ell_--2\ell)(\tilde{\Sigma}(\mathrm{diag}(u\circ u)-I))$。
3. **Step 3 滑动平均与重置**：$\Sigma_t=(1-\beta_2)\Sigma_{t-1}+\beta_2|\hat{\Sigma}_t|$（取绝对值保证正定），每 $T_0$ 步重置 $\Sigma_t\leftarrow I$。
4. **Step 4 参数更新**：以 $\Sigma_t^{-1}$ 为预条件、复用同一随机种子 $s$ 采样 $u_i$，逐层更新 $\theta_i\leftarrow\theta_i-\eta_t\cdot\frac{\ell_+-\ell_-}{2\mu}\Sigma_t^{-1/2}u_i$。

### 2.4 与已有方法的关系

- **MeZO** 等价于 PSPSA 取 $\alpha=0$（预条件为 $I$）；
- **HiZOO** 等价于 PSPSA 取 $\alpha=1/2$，但 PaZO 在 Hessian 估计中额外引入当前零阶梯度信息与滑动平均/重置机制，提升了稳定性。

## 3. 实验设计

### 3.1 模型与数据集

- **RoBERTa-large（350M）**：6 个下游任务——情感分类 SST-2/SST-5，自然语言推理 SNLI/MNLI/RTE，主题分类 TREC；每类采样 $k=16$ 个样本，测试集限制 1000 例。
- **OPT-1.3B**：SuperGLUE 系列 9 个任务——SST-2、BoolQ、CB、ReCoRD、RTE、WiC、WSC、COPA、MultiRC；训练/验证/测试分别随机采样 1000/500/1000 例。
- **微调范式**：零样本、线性探测（LP）、上下文学习（ICL）、全参数微调（FT，Adam）、PEFT（LoRA、prefix-tuning）。

### 3.2 Benchmark 与对比方法

- 以各任务准确率为主要指标；对比 **MeZO**、**HiZOO** 两个代表性零阶优化器，以及 **FT（Adam）** 作为一阶性能上界、**零样本/LP/ICL** 作为无训练基线。
- 另做**显存峰值**（图 1、表 5）与**单步墙钟时间**（图 2）对比，并报告达到目标精度所需步数与总时间（表 6）。

### 3.3 实验配置

- RoBERTa-large：MeZO/PaZO 均 100K 步，batch size 64，学习率网格 $\{1e-7,1e-6,1e-5\}$（prefix 为 $\{1e-2,5e-3,1e-3\}$，LoRA 为 $\{1e-5,5e-5,1e-4\}$），$\mu=1e-3$（prefix 为 $1e-1$），LoRA 取 $r=8,\alpha=16$，prefix token 数 5。
- OPT-1.3B：所有零阶方法 20K 步，batch size 16，学习率网格类似（见表 4）。
- 每 1/10（RoBERTa）或 1/5（OPT）步评估验证集并保存最佳 checkpoint；RoBERTa 结果报告 5 次运行均值±标准差。

## 4. 资源与算力

- **GPU 型号**：显存测试使用 **NVIDIA A6000（48GB）**（表 5）；墙钟时间测试在 **24GB RTX 3090** 上进行（图 2 说明）。
- **显存开销**（MultiRC，平均 400 token/例）：
  - OPT-1.3B：MeZO/zero-shot 4GB，PaZO 9GB，ICL 6GB，FT 27GB，FT(prefix) 19GB；
  - OPT-13B：MeZO 26GB（1×A6000），PaZO 54GB（2×A6000），FT 316GB（8×A6000），FT(prefix) 158GB（4×A6000）。
  - 相比标准 FT 最高节省约 **6×** 显存，相比 FT(prefix) 节省约 **3×**。
- **训练时长**：仅表 6 给出 OPT-1.3B 在 RTE 上达到 60% 准确率的时间：MeZO 15000 步/3848s，HiZOO 10000 步/3785s，PaZO 9000 步/3453s（PaZO 总时间约少 10%）。
- **未明确说明**：论文未报告全部实验的累计 GPU 小时数、总训练能耗或集群规模；单步时间仅在小规模测量（100 步平均）。

## 5. 实验数量与充分性

### 5.1 实验规模

- **主实验 2 组**：表 1（RoBERTa-large，6 任务 × 5 种方法/范式，5 次运行）；表 2（OPT-1.3B，9 任务 × 3 种零阶方法 × 3 种微调范式）。
- **系统分析 3 组**：显存峰值随模型规模变化（1.3B/2.7B/6.7B/13B，图 1、表 5）；单步墙钟时间（6 种模型/范式组合，图 2）；达到目标精度的步数与总时间（表 6）。
- **消融实验 2 组**：$\beta_1,\beta_2$ 敏感性（表 7，各 6 个取值）；重置周期 $T_0\in\{64,128,256,512,\infty\}$（表 8）。
- **理论验证**：定理 3.5、3.8 及附录 B 近似 Hessian 分析，附录 A 给出完整证明。

### 5.2 充分性与公平性评价

- **充分性**：覆盖两类模型（掩码 LM 与生成式 LM）、多种微调范式（全参数/PEFT）、分类与多项选择任务，且有显存、时间、超参敏感性分析，整体较充分。
- **公平性**：MeZO/PaZO 使用相同学习率网格与步数，PaZO 与 HiZOO 超参设置一致；报告 5 次运行标准差；但**未报告统计显著性检验**，部分任务差距在标准差范围内（如 SST-2 上 PaZO 91.4 vs MeZO 90.5）。
- **局限**：任务均为分类/多项选择，未涉及生成式任务（如摘要、翻译）或指令微调场景；仅测试至 1.3B 模型（显存分析虽到 13B，但未报告 13B 的下游精度）。

## 6. 主要结论与发现

- **理论层面**：
  - 零阶优化中预条件是**必要**的：仅 ZO-SGD（$\alpha=0$）无法达到理想速率 $\tilde{O}(d^2/T)$，这与一阶最小二乘中 SGD 已最优的情形形成鲜明对比。
  - 最优预条件阶数为 **$\alpha=1/2$**，即扰动用 $H^{-1/2}$、梯度用 $H^{-1}$，此时达到最快收敛率；该结论在最小二乘（定理 3.5）、一般光滑函数（定理 3.8）及近似 Hessian（定理 B.2）下均成立。
- **实践层面**：
  - 实用版 PaZO 在 RoBERTa-large 上平均准确率 65.6%（全参数）/65.2%（PEFT），优于 MeZO 的 64.2%/64.3%，接近 FT 的 68.8%/67.2%；在 MNLI、TREC 上分别提升 9.3%、5.4%。
  - 在 OPT-1.3B 上平均 68.6%（全参数）/67.7%（LoRA）/66.6%（prefix），全面超过 MeZO（67.6%/65.7%/66.0%）与 HiZOO（67.9%/67.6%/66.4%）。
  - 显存相比一阶 FT 节省最高 6×，相比 FT(prefix) 节省 3×；单步时间约为 MeZO 的 1.5×，但因收敛更快，达到相同精度总时间反而少约 10%。
- **超参敏感性**：$\beta_1$ 需在约 $10^{-8}\sim10^{-10}$ 的极窄范围内，过大导致 NaN、过小无法稳定；$\beta_2$ 相对宽松但需与学习率同量级；$T_0$ 需在误差累积与估计精度间折中（最优约 256）。

## 7. 优点

- **理论贡献扎实**：首次系统回答“零阶优化是否需要预条件”及“最优阶数是多少”，给出必要性证明（$D_\alpha\ge d^2$ 的 Cauchy–Schwarz 下界）与最优性证明，并延伸到近似 Hessian 情形，逻辑闭环。
- **理论—算法一致性强**：实用算法严格采用理论最优的 $\alpha=1/2$，Hessian 估计公式 (11)(14) 有无偏性推导支撑，并非启发式设计。
- **工程细节考虑周到**：对角 Hessian 将显存从 $O(d^2)$ 降至 $O(d)$；引入梯度修正项缓解数值不稳定（避免 NaN）；滑动平均降低方差；周期性重置避免历史误差累积——消融实验逐一验证了这些设计的必要性。
- **实验覆盖较广**：两类模型、多种 PEFT、15 个下游任务、显存/时间/超参多维度分析，并开源代码。
- **定位清晰**：明确指出 PaZO 相对 MeZO 的额外开销（显存与单步时间）及其被收敛加速抵消，取舍透明。

## 8. 不足与局限

- **额外开销**：相比 MeZO 需多一次前向传播（单步约 1.5× 时间）并存储对角 Hessian（显存约为 MeZO 的 2 倍），在极低显存场景下优势被削弱。
- **超参敏感**：$\beta_1$ 有效区间极窄（$10^{-8}\sim10^{-10}$），$\beta_2$ 与 $T_0$ 也需调优，实际部署的鲁棒性与可迁移性存疑；论文未给出自适应选择策略。
- **理论假设较强**：定理 3.8 依赖 Hessian 可逆、Hessian 幂次 Lipschitz（Assumption 3.7）、梯度一致连续（3.6）、以及 $\mathbb{E}\|\theta_t-\theta^*\|^p\le\epsilon_0^p$ 的局部有界假设；实际 LLM 非凸且 Hessian 常奇异，理论保证与实际场景存在 gap。
- **实验覆盖有限**：任务集中于分类/多项选择，未验证生成式任务与指令微调；最大实测模型仅 1.3B，未报告 6.7B/13B 的下游精度；仅 5 次运行且无显著性检验，部分提升在误差范围内。
- **公平性细节**：PaZO 与 HiZOO 理论同为 $\alpha=1/2$，性能差异主要来自 Hessian 估计与稳定化技巧，但论文未完全消融“仅用 HiZOO 估计 + PaZO 稳定化”的组合，归因不够精细。
- **应用限制**：方法面向资源受限的微调场景，对需要高精度对齐或大规模分布式训练的场景，其相对一阶方法的性价比仍需进一步评估；代码在投稿时尚未完全公开（仅承诺整理后发布）。

（完）
