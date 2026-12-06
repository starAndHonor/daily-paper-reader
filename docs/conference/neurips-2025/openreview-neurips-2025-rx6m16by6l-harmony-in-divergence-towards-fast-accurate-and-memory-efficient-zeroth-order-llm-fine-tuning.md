---
title: "Harmony in Divergence: Towards Fast, Accurate, and Memory-efficient Zeroth-order LLM Fine-tuning"
title_zh: 分歧中的和谐：迈向快速、准确且内存高效的零阶 LLM 微调
authors: "Qitao Tan, Jun Liu, Zheng Zhan, Caiwen Ding, Yanzhi Wang, Xiaolong Ma, Jaewoo Lee, Jin Lu, Geng Yuan"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/ffd4f5a2ea6b93e9bf5af9264d568cf2-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 9.0
evidence: 仅前向零阶大模型微调，避免反向传播以节省显存
tldr: 标准一阶微调显存开销大，而零阶优化虽仅需前向传播却收敛慢、精度低。作者通过逐层散度分析揭示一阶与零阶更新的不同模式，并提出方法使零阶训练逼近一阶学习能力。实验表明该方法在保持显存高效的同时显著提升收敛速度与准确率，为资源受限场景下的LLM微调提供实用方案。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-rx6m16by6l
canonical_id: "work:e7d0084ce03ecfa9d41d2803"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/ffd4f5a2ea6b93e9bf5af9264d568cf2-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/ffd4f5a2ea6b93e9bf5af9264d568cf2-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-001.webp\", \"caption\": \"\", \"page\": 6, \"index\": 1, \"width\": 4170, \"height\": 1262}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-002.webp\", \"caption\": \"\", \"page\": 8, \"index\": 2, \"width\": 1664, \"height\": 698}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-003.webp\", \"caption\": \"\", \"page\": 17, \"index\": 3, \"width\": 1140, \"height\": 530}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-004.webp\", \"caption\": \"\", \"page\": 18, \"index\": 4, \"width\": 640, \"height\": 480}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-005.webp\", \"caption\": \"\", \"page\": 18, \"index\": 5, \"width\": 640, \"height\": 480}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-006.webp\", \"caption\": \"\", \"page\": 18, \"index\": 6, \"width\": 640, \"height\": 480}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-007.webp\", \"caption\": \"\", \"page\": 18, \"index\": 7, \"width\": 640, \"height\": 480}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-008.webp\", \"caption\": \"\", \"page\": 18, \"index\": 8, \"width\": 640, \"height\": 480}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rx6m16by6l/fig-009.webp\", \"caption\": \"\", \"page\": 18, \"index\": 9, \"width\": 640, \"height\": 480}]"
motivation: 一阶微调显存需求高，零阶优化虽省显存但收敛慢且精度明显落后。
method: 提出逐层散度分析刻画一阶与零阶更新差异，并据此设计逼近一阶学习能力的零阶微调方法。
result: 实验显示方法在保持显存高效的同时缩小了零阶与一阶在收敛速度和准确率上的差距。
conclusion: 该工作为资源受限下的高效零阶大模型微调提供了兼顾速度与精度的方案。
---

## 摘要
大语言模型（LLM）在各类任务中表现优异，但标准的一阶（FO）微调需要消耗大量内存，显著限制了其在实际场景中的部署。近来，零阶（ZO）优化作为一种颇具前景的内存高效训练范式脱颖而出，它避免反向传递，仅依赖前向传递进行梯度估计，因而对资源受限场景具有吸引力。然而，ZO 方法在收敛速度和精度上均远远落后于 FO 方法。为弥合这一差距，我们提出了一种新颖的逐层分歧分析，揭示了 FO 与 ZO 优化各自不同的更新模式。基于这些发现，为逼近 FO 方法的学习能力，我们提出了分歧驱动的零阶（DiZO）优化。DiZO 通过将投影引入 ZO 更新来实现分歧驱动的逐层自适应，生成不同幅度的更新，并精确匹配各层各自的优化需求。我们的结果表明，DiZO 在不牺牲吞吐量的情况下显著减少了收敛所需迭代次数，在多种数据集上将训练 GPU 时长最多减少 48%。此外，在下游任务上微调 RoBERTa-large、OPT 系列和 Llama 系列时，DiZO 始终优于代表性的 ZO 基线，某些情况下甚至超过内存密集型 FO 微调。我们的代码已发布于 https://github.com/Skilteee/DiZO。

## Abstract
Large language models (LLMs) excel across various tasks, but standard first-order (FO) fine-tuning demands considerable memory, significantly limiting real-world deployment. Recently, zeroth-order (ZO) optimization stood out as a promising memory-efficient training paradigm, avoiding backward passes and relying solely on forward passes for gradient estimation, making it attractive for resource-constrained scenarios. However, ZO method lags far behind FO method in both convergence speed and accuracy. To bridge the gap, we introduce a novel layer-wise divergence analysis that uncovers the distinct update pattern of FO and ZO optimization. Aiming to resemble the learning capacity of FO method from the findings, we propose \textbf{Di}vergence-driven \textbf{Z}eroth-\textbf{O}rder (\textbf{DiZO}) optimization. DiZO conducts divergence-driven layer adaptation by incorporating projections to ZO updates, generating diverse-magnitude updates precisely scaled to layer-wise individual optimization needs. Our results demonstrate that DiZO significantly reduces the needed iterations for convergence without sacrificing throughput, cutting training GPU hours by up to 48\% on various datasets. Moreover, DiZO consistently outperforms the representative ZO baselines in fine-tuning RoBERTa-large, OPT-series, and Llama-series on downstream tasks and, in some cases, even surpasses memory-intensive FO fine-tuning. Our code is released at \url{https://github.com/Skilteee/DiZO}.

---

## 论文详细总结（自动生成）

本文为 NeurIPS 2025 论文《Harmony in Divergence: Towards Fast, Accurate, and Memory-efficient Zeroth-order LLM Fine-tuning》的结构化中文总结。

### 1. 核心问题与整体含义
- **研究动机**：LLM 标准一阶（FO）微调依赖反向传播，需存储激活、梯度和优化器状态，显存开销大，限制资源受限场景部署。
- **零阶（ZO）优化的价值与瓶颈**：ZO 仅用前向传播和有限差分估计梯度，可大幅省显存；但相比 FO，收敛慢、精度低。论文表 1 显示，ZO 虽省内存，但训练 GPU 时长可达 FO 的数倍，精度也落后。
- **核心问题**：ZO 为何落后？能否在保持无反向传播、低显存和高吞吐的同时，逼近 FO 的学习能力？
- **整体含义**：论文通过逐层“分歧”分析发现，FO 能产生**逐层不同幅度**的更新，而 ZO 倾向于**均匀幅度**更新。基于此提出 DiZO，用锚点约束下的可学习投影为 ZO 引入逐层自适应更新，目标是在内存高效前提下提升收敛速度和精度。

### 2. 方法论
- **核心思想**：以预训练模型参数 \(\theta_0\) 为锚点，对 ZO 更新后的每层参数进行投影，学习每层相对锚点的目标距离，使不同层获得不同幅度的更新，模拟 FO 的逐层差异化学习。
- **逐层分歧分析**：用 \(\|\Delta\theta_t^{(\ell)}\|=\|\theta_t^{(\ell)}-\theta_0^{(\ell)}\|_2\) 衡量第 \(\ell\) 层相对预训练初始化的距离。观察发现：FO 快速形成多样化层间距离并逐渐收敛；ZO 以均匀幅度随机搜索，需数千步才形成类似分歧，且距离线性增长、缺乏约束。
- **DiZO 算法流程**：
  - 先执行标准 ZO-SGD：用随机扰动 \(u\sim N(0,I)\) 做两次前向，估计 \(\hat{\nabla}L=\frac{1}{q}\sum_i \frac{L(\theta+\epsilon u_i)-L(\theta-\epsilon u_i)}{2\epsilon}u_i\)，并更新 \(\theta_t=\theta_{t-1}-\eta\hat{\nabla}L\)。
  - 每隔 \(\kappa\) 步进行投影学习：冻结模型权重，用同一 mini-batch 优化投影向量 \(\gamma_t=\{\gamma_t^{(\ell)}\}\)，目标为 \(\min_{\gamma_t} L(\theta_0+\gamma_t\frac{\Delta\theta_t}{\|\Delta\theta_t\|};B_t)\)。
  - 投影应用：\(\theta_t^{(\ell)}=\theta_0^{(\ell)}+\gamma_t^{(\ell)}\frac{\Delta\theta_t^{(\ell)}}{\|\Delta\theta_t^{(\ell)}\|}\)。当 \(\gamma_t>\|\Delta\theta_t\|\) 时放大距离，反之缩小。
  - 投影本身也用 ZO 更新，避免反向传播；并引入两个稳定策略：
    - **重初始化**：每次优化投影前将 \(\gamma_{t,0}\) 重置为 \(\|\Delta\theta_t\|\)，使初始投影幅度为 1；不更新投影时退化为标准 ZO。
    - **投影裁剪**：将投影幅度 \(\gamma_t/\|\Delta\theta_t\|\) 限制在 \([1-\tau,1+\tau]\)，防止过大或过小投影破坏训练。
- **实现取舍**：只对注意力模块的 Query 和 Value 层做投影，而非所有层；约需存储预训练模型中 16.7% 的参数，兼顾效果与额外内存。
- **收敛分析**：在平滑性和每层参数被约束在锚点附近球内的假设下，步长 \(\eta=c/\sqrt{T}\) 时，\(\min_{0\le t<T}E\|\nabla L(\theta_t)\|^2=O(\sqrt{D}/\sqrt{T})\)，其中 \(D=\max_\ell d^{(\ell)}\)，优于标准 ZO-SGD 中依赖全维度 \(d\) 的界。

### 3. 实验设计
- **模型**：RoBERTa-large；OPT-2.7B、OPT-6.7B、OPT-13B；Llama2-7B、Llama3-3B、Llama3-8B，参数规模约 355M–13B。
- **数据集/场景**：
  - RoBERTa-large：SST-2、SST-5、SNLI、MNLI、RTE、TREC，采用 \(k=16\) 和 \(k=512\) 的 few-shot/many-shot 设置。
  - OPT/Llama：SuperGLUE 及问答任务，包括 SST-2、RTE、CB、BoolQ、WSC、WIC、MultiRC、SQuAD、DROP；通常 1000 训练、500 验证、1000 测试样本。
  - 更挑战 benchmark：MMLU 和 MT-Bench，基于 Alpaca GPT-4 数据微调 Llama2-7B/Llama3-8B。
- **对比方法**：MeZO、HiZOO、MeZO LoRA、HiZOO LoRA；FO 全参数微调 FT、LoRA；零样本；Sparse MeZO；替代方案 Adam、Armijo 回溯线搜索；以及量化锚点版本。
- **评测**：分类准确率、生成任务指标、GPU 小时、吞吐、峰值/平均显存、训练迭代数；结果多为三次试验平均并报告标准差。

### 4. 资源与算力
- 论文明确使用 **NVIDIA A100 和 A6000 GPU** 进行实验。
- 未明确说明 GPU 数量、总卡时或每类实验的绝对训练时长；主要以相对 MeZO 的 GPU hours 百分比和吞吐/迭代数报告效率。
- 表中给出部分相对开销，例如 OPT-2.7B 在 RTE 上 DiZO 峰值显存 9.5 GB、吞吐 1.54 it/s、GPU hours 为 MeZO 的 62.3%；但整体总算力规模未披露。

### 5. 实验数量与充分性
- **实验规模较大**：覆盖 RoBERTa-large 6 个数据集、OPT 三个规模、Llama 多个版本、9 个 SuperGLUE/QA 任务、MMLU/MT-Bench；包含全参数与 LoRA 设置、内存/速度分析。
- **消融较全面**：投影层选择、重初始化与裁剪、锚点选择（0、\(\theta_{t-1}\)、预训练模型）、超参敏感性、锚点 8-bit/4-bit 量化、与 Adam/线搜索对比、与 Sparse MeZO 对比。
- **充分性**：整体较充分，能支撑“DiZO 提升 ZO 收敛与精度且保持内存高效”的主结论；但部分结论依赖单一模型/数据集的内存速度测试，最大模型到 13B，尚未验证更大模型、多模态或预训练场景。
- **客观与公平性**：作者强调同机同设置比较，报告三次试验标准差，并同时比较 ZO、FO、PEFT 与替代策略，公平性较好；但 DiZO 的超参按任务调节，部分基线组合未全部覆盖，且 Llama 上 ZO LoRA 普遍失败的现象未被充分解释，可能影响跨架构结论的稳健性。

### 6. 主要结论与发现
- FO 与 ZO 的关键差异在于**逐层更新幅度是否多样化**；ZO 的均匀幅度更新是其收敛慢和精度低的重要原因。
- DiZO 通过锚点投影为 ZO 引入逐层自适应幅度，显著加快收敛：多种数据集上减少 50% 以上迭代，GPU 小时最多降低 48%。
- DiZO 在 RoBERTa-large、OPT 系列和 Llama 系列上总体优于 MeZO/HiZOO，部分任务甚至超过 FO 全参数微调；与 LoRA 兼容并带来额外收益。
- 内存上接近 MeZO，远低于 FO；吞吐优于 HiZOO，避免 Hessian 估计带来的减速。
- 理论给出 \(O(\sqrt{D}/\sqrt{T})\) 的非凸收敛界，说明层约束可降低有效维度。
- 投影层选 Query/Value、重初始化和裁剪对稳定性至关重要；预训练模型作为锚点明显优于 0 或上一轮参数。

### 7. 优点
- **洞察清晰**：逐层 L2 距离分析直观揭示 FO/ZO 更新模式差异，为方法设计提供可解释动机。
- **方法轻量且模块化**：投影仅作用于 Q/V 层、间歇更新，保持无反向传播和较高吞吐；可无缝结合 LoRA。
- **实验覆盖较广**：多模型、多任务、多基线、多消融，并比较 Adam、线搜索、Sparse MeZO 等替代方案。
- **理论与工程结合**：提供收敛分析、稳定性讨论、PyTorch 风格实现和开源代码，复现性较好。
- **实用性强**：显存和 GPU 时长收益明确，适合资源受限微调场景。

### 8. 不足与局限
- **理论不完备**：为何以预训练模型为锚点、为何选择 Q/V 层，主要靠经验观察，缺乏形式化解释；收敛分析依赖平滑性和层参数球约束等假设。
- **额外内存开销**：需保存锚点模型的部分参数，约 16.7%；虽可用量化缓解，但仍非零成本。
- **超参敏感**：投影更新周期、裁剪范围、平滑标量需按任务调整；简单任务适合更激进投影，困难任务需更保守。
- **跨架构异常**：Llama 上 ZO LoRA 表现普遍较差，作者仅猜测与 GQA 有关，未解决。
- **实验覆盖限制**：最大模型 13B，未验证更大规模、长上下文、多模态或视觉模型；MMLU 上提升较小，部分任务仍落后 FO。
- **算力报告不完整**：未给出 GPU 数量、总训练时长和总能耗，绝对可复现成本不清晰。
- **公平性风险**：DiZO 超参经过任务级选择，部分基线未覆盖所有组合；虽同机比较且多次试验，但统计显著性和跨任务泛化仍需更多独立验证。

（完）
