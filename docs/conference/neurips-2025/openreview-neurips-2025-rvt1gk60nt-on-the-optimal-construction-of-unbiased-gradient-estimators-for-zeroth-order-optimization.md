---
title: On the Optimal Construction of Unbiased Gradient Estimators for Zeroth-Order Optimization
title_zh: 关于零阶优化中无偏梯度估计器的最优构造
authors: "Shaocong Ma, Heng Huang"
date: 2025-09-18
pdf: "https://papers.neurips.cc/paper_files/paper/2025/file/7f7eade8b69c853e3137cab80df3ccf6-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 构造无偏零阶梯度估计器并优化方差与扰动尺度
tldr: 针对零阶优化中梯度估计通常存在偏差、且需扰动步长趋于零才能消除的问题，本文提出仅依赖函数采样的无偏梯度估计器族。方法将方向导数重写为裂项级数并设计采样分布，同时推导最优缩放分布与扰动步长。理论分析表明该估计器在保持较小方差的同时消除偏差，为高维零阶优化和后续微调应用提供了更可靠的梯度估计基础。
source: NeurIPS-2025-Accepted
selection_source: topic_research
id: openreview-neurips-2025-rvt1gk60nt
canonical_id: "work:343f8ebc7d8d20f517e23e17"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://papers.neurips.cc/paper_files/paper/2025/file/7f7eade8b69c853e3137cab80df3ccf6-Paper-Conference.pdf"
official_link: "https://papers.neurips.cc/paper_files/paper/2025/hash/7f7eade8b69c853e3137cab80df3ccf6-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-neurips-2025-rvt1gk60nt/fig-001.webp\", \"caption\": \"\", \"page\": 9, \"index\": 1, \"width\": 5894, \"height\": 2337}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rvt1gk60nt/fig-002.webp\", \"caption\": \"\", \"page\": 9, \"index\": 2, \"width\": 3505, \"height\": 1732}, {\"url\": \"assets/figures/openreview/openreview-neurips-2025-rvt1gk60nt/fig-003.webp\", \"caption\": \"\", \"page\": 10, \"index\": 3, \"width\": 3505, \"height\": 1732}]"
motivation: 现有零阶梯度估计多存在偏差，除非扰动步长趋于零，限制优化可靠性。
method: 将方向导数展开为裂项级数并设计采样分布，构造仅依赖函数评估的无偏估计器。
result: 推导最优缩放分布与扰动步长，证明估计器可消偏并保持有利方差。
conclusion: 为高维零阶优化提供更可靠的无偏梯度估计理论工具，并支撑后续微调场景。
---

## 摘要
零阶优化（ZOO）是在梯度不可用或计算代价高昂时进行随机优化的一个重要框架。现有 ZOO 方法的一个潜在局限是，除非扰动步长趋于零，大多数梯度估计器都固有偏差。本文通过提出仅基于函数评估的一类新型*无偏*梯度估计器，克服了这种有偏性问题。通过将方向导数重新表述为叠缩级数并从精心设计的分布中采样，我们构造了在消除偏差的同时保持良好方差的估计器。我们分析了它们的理论性质，推导了四种具体构造的最优缩放分布与扰动步长，并证明了使用所提估计器的 SGD 在光滑非凸目标上达到最优复杂度。在合成任务和语言模型微调上的实验证实，与标准方法相比，我们的方法具有更优的精度和收敛性。

## Abstract
Zeroth-order optimization (ZOO) is an important framework for stochastic optimization when gradients are unavailable or expensive to compute. A potential limitation of existing ZOO methods is the bias inherent in most gradient estimators unless the perturbation stepsize vanishes. In this paper, we overcome this biasedness issue by proposing a novel family of *unbiased* gradient estimators based solely on function evaluations. By reformulating directional derivatives as a telescoping series and sampling from carefully designed distributions, we construct estimators that eliminate bias while maintaining favorable variance. We analyze their theoretical properties, derive optimal scaling distributions and perturbation stepsizes of four specific constructions, and prove that SGD using the proposed estimators achieves optimal complexity for smooth non-convex objectives. Experiments on synthetic tasks and language model fine-tuning confirm the superior accuracy and convergence of our approach compared to standard methods.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：零阶优化（ZOO）只依赖函数值评估，适用于梯度不可得、计算代价高或内存受限的场景，如黑盒对抗攻击、强化学习、PDE 求解和大型语言模型微调。
- **核心问题**：现有零阶梯度估计器（单点、两点、多点）通常存在固有偏差；除非扰动步长 \(\mu\to0\)，估计期望不等于真实梯度。论文提出 Q1：**能否仅用函数评估构造无偏零阶梯度估计器？**
- **整体含义**：作者给出肯定回答，提出一类基于“方向导数裂项级数”的无偏估计器族，并进一步研究方差、最优采样分布与扰动步长。其意义在于：在不增加偏差的前提下保持与经典两点估计器同阶的方差，并使 SGD 达到光滑非凸零阶优化的最优复杂度。

## 2. 方法论

- **核心思想**：将方向导数
  \[
  \nabla_v f(x)=\lim_{\mu\to0}\frac{f(x+\mu v)-f(x)}{\mu}
  \]
  沿一列递减扰动步长 \(\{\mu_n\}\) 展开为裂项级数，再把该级数解释为对随机指标 \(n\sim\{p_n\}\) 的期望，从而构造无偏估计器。
- **无偏性条件**：
  - 需保证裂项级数绝对收敛。作者给出充分条件：\(f\) 二阶连续可微、梯度 \(L\)-Lipschitz，且 \(\sum_n \mu_n<\infty\)。
  - 若方向 \(v\) 满足 \(\mathbb E[vv^\top]=I\)，则 \(P(n,v)v\) 是 \(\nabla f(x)\) 的无偏估计。
- **估计器族 \(P\)**：对采样到的 \(n,v\)，构造随机变量 \(P(n,v)\)，使其条件期望等于裂项级数中对应项，从而消除偏差。
- **四种具体构造**：
  - **P4 估计器**：使用 4 次函数评估，是 Chen [2020] 四点估计器的推广；方差最低。
  - **P3 估计器**：通过均匀选择变量随机选择一条路径，平均约 3 次函数评估，保持无偏且方差略高于 P4。
  - **P2 估计器**：通过三选一指示变量进一步减少评估次数。
  - **P1 估计器**：仅用 1 次函数评估即可无偏，作者称这回答了“最少需要多少次函数评估”的理论问题；但其方差可能无限。
- **方差分析**：
  - 在 Hessian 正定且 \(f(x)\neq0\) 等条件下，P1 估计器方差可能为 \(+\infty\)。
  - 对 P2/P3/P4 给出有限方差上界，核心量包括
    \[
    \varrho=\sum_n\frac{(\mu_{n+1}-\mu_n)^2}{p_n},\quad
    \varphi=\sum_n\frac{\mu_n^2}{p_n}.
    \]
  - 在最优设置下，P2/P3/P4 的方差可达到
    \[
    O\!\left(d\|\nabla f(x)\|^2+d^3\mu^2\right),
    \]
    与经典两点估计器同阶，但偏差为零。
- **最优分布与步长**：
  - 最小化 \(\varrho\) 的下界为 \(\mu_1^2\)，等号条件为
    \[
    p_n=\frac{\mu_n-\mu_{n+1}}{\mu_1}.
    \]
  - 最小化 \(\varphi\) 的等号条件为
    \[
    p_n=\frac{\mu_n}{\sum_j\mu_j}.
    \]
  - 实现上可反向操作：给定任意易采样 PMF \(\{p_n\}\)，令
    \[
    \mu_n=\mu_1\Pr(N\ge n),
    \]
    从而构造对应的扰动步长序列。
  - 给出两个实例：**几何分布**对应几何衰减步长；**Zipf 分布**对应递推/闭式步长。P3/P4 的方差界对分布参数较不敏感，作者称其具有“参数无关”优势。
- **收敛性**：将 P2/P3/P4 作为无偏随机梯度代入 SGD，在光滑非凸设定下得到
  \[
  \min_{0\le t<T}\mathbb E\|\nabla f(x_t)\|^2
  \lesssim O(d^3\mu^2\eta+d\eta+1/(\eta T)),
  \]
  选择 \(\eta=\Theta(1/\sqrt{dT})\)、\(\mu=O(1/d)\)，可达到 \(T=\Theta(d/\epsilon^4)\) 的最优零阶复杂度，与已知下界匹配。

## 3. 实验设计

- **合成任务**：
  - 目标函数：二次损失 \(f_{\text{reg}}\)（线性回归）和逻辑损失 \(f_{\text{cls}}\)（二分类）。
  - 维度：\(d=16,64,256,1024,4096\)。
  - 评价指标：梯度估计的均方误差 MSE。
  - 对比方法：Zipf’s P3 估计器、高斯扰动的单侧两点估计器、均匀扰动的单侧两点估计器、均匀扰动的中心化两点估计器；为公平比较，两点估计器的 batch size 被调整到与 P3 相同的 3 次函数评估。
- **语言模型微调**：
  - 模型：OPT-1.3B；数据集：SST-2 情感分类。
  - 优化框架：SGD，学习率 \(10^{-4}\)，扰动步长 \(\mu=10^{-3}\)（来自 MeZO 表格，未额外调参）。
  - 对比估计器：单侧两点、双侧两点、Zipf’s P3、Geometric P3、Zipf’s P4、Geometric P4；表 1 中给出 batch size 与函数调用次数，并调整两点估计器 batch 以对齐 4 次函数评估。
  - 额外比较：与 batch size \(b=1\) 的经典两点估计器直接比较，并加入一阶 Adam/SGD 作为参照。
- **Benchmark 性质**：合成实验以真实梯度为基准计算 MSE；LLM 实验以训练损失收敛和最终精度为主要观察指标，属于实际下游任务验证。

## 4. 资源与算力

- 文中明确说明语言模型实验使用集群：**RHEL 8、双 AMD EPYC 7763 处理器、512 GB 内存、7 张 NVIDIA RTX 5000 GPU**；并建议复现时使用至少 24 GB 显存的 CUDA GPU。
- 合成实验称无需特定硬件，Python 3.10.10 即可，提供 Jupyter notebook。
- **未明确报告**：具体训练时长、总 GPU 小时、各实验的能耗或总算力开销。

## 5. 实验数量与充分性

- **实验规模**：
  - 合成实验覆盖 2 个损失函数 × 5 个维度 × 4 类估计器，每组 100 次独立试验，并给出箱线图。
  - LLM 实验覆盖 OPT-1.3B 在 SST-2 上的微调，包含多类零阶估计器比较，以及 \(b=1\) 两点估计器和一阶方法的附加比较。
- **充分性评价**：
  - 理论部分较充分：无偏性、绝对收敛条件、P1 无限方差、P2–P4 方差界、最优分布/步长、SGD 复杂度均有定理或推论支撑。
  - 实证覆盖仍有限：LLM 仅一个模型、一个数据集，未系统覆盖更多模型规模、任务类型或非光滑目标。
  - 缺少系统性消融：如 Zipf 参数 \(s\)、几何参数 \(c\)、截断阈值、\(\mu_1\) 敏感性、不同 batch size 的完整扫描。
- **公平性**：
  - 优点：合成和 LLM 实验均注意对齐函数评估次数，避免“更多查询换更好结果”的明显不公平。
  - 局限：LLM 超参直接取自 MeZO 未调参；未报告多次运行的均值/方差或显著性检验；baseline 范围相对有限。

## 6. 主要结论与发现

- **无偏性可实现**：仅用函数评估即可构造无偏零阶梯度估计器；P4 是已有四点估计器的推广，P1 理论上仅需 1 次函数评估。
- **P1 不实用**：尽管无偏，P1 在 Hessian 正定且 \(f(x)\neq0\) 等条件下方差可能无限，不适合 SGD。
- **P2–P4 可兼顾无偏与低方差**：在合适步长和采样分布下，其方差与经典两点估计器同阶，但无额外偏差。
- **最优采样分布存在闭式/递推构造**：几何分布和 Zipf 分布均可达到最优 \(\varrho=\mu_1^2\)；P3/P4 对分布参数较不敏感。
- **收敛复杂度最优**：SGD 配合 P2–P4 达到 \(T=\Theta(d/\epsilon^4)\) 的零阶复杂度，与光滑非凸零阶优化的下界匹配。
- **实验验证**：合成任务中 Zipf’s P3 的 MSE 通常低于两点估计器；LLM 微调中无偏估计器在相同函数评估数下收敛更快、最终精度更高。

## 7. 优点

- **理论贡献清晰**：将“无偏零阶估计”从特例提升为统一估计器族，并补充了此前较少讨论的绝对收敛条件。
- **构造灵活**：P1–P4 在函数评估次数、方差和实现复杂度之间提供可调权衡；P3/P4 具有实际可用性。
- **最优性分析完整**：不仅给出估计器，还推导最优采样分布与扰动步长，并证明 SGD 达到最优复杂度。
- **实验对齐较公平**：合成和 LLM 实验均控制函数评估预算，避免简单增加查询次数带来的不公平优势。
- **实际场景相关**：在 OPT-1.3B + SST-2 上验证，贴合零阶优化用于 LLM 内存高效微调的热点应用。
- **实现建议具体**：给出几何分布、Zipf 分布的闭式/递推步长，便于落地。

## 8. 不足与局限

- **无限序列需截断**：理论依赖无限扰动步长序列，实际实现必须截断；作者也承认截断可能重新引入偏差或影响方差控制。
- **维度依赖明显**：方差界含 \(d^3\mu^2\)，方向导数类方法对维度 \(d\) 的依赖难以完全避免；高维下常数和计算成本仍可能较大。
- **无噪声函数评估假设**：理论主要针对精确函数值；在噪声评估下，小 \(\mu\) 会放大噪声，文中也提到某些有偏估计器在噪声设定下可做到 \(d^2\mu^2\) 级方差，本文的 \(d^3\mu^2\) 可能不占优。
- **P1 不可用**：虽然理论上仅需 1 次评估，但方差可能无限，实际价值主要是理论边界。
- **P2 需要额外调参**：P2 的最优性依赖 \(\varrho\) 和 \(\varphi\) 的控制，不如 P3/P4 “参数无关”方便。
- **实验覆盖有限**：LLM 仅 OPT-1.3B + SST-2，未覆盖多数据集、多模型、非光滑目标、强噪声评估或内存/运行时对比；缺少系统性消融和多次运行统计。
- **算力报告不完整**：给出了硬件配置，但未报告训练时长、总 GPU 小时和能耗，复现成本难以精确评估。
- **应用限制**：更适合黑盒或内存极端受限场景；与 Forward AD 相比仍有额外方差，二者应视为互补而非完全替代。

（完）
