---
title: Refining Adaptive Zeroth-Order Optimization at Ease
title_zh: 轻松改进自适应零阶优化
authors: "Yao Shu, Qixin Zhang, Kun He, Zhongxiang Dai"
date: 2025-05-01
pdf: "https://raw.githubusercontent.com/mlresearch/v267/main/assets/shu25b/shu25b.pdf"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 利用一阶矩方差缩减与二阶矩修正改进自适应零阶优化
tldr: 自适应零阶优化在梯度不可得或计算昂贵的场景中很重要，但现有方法如 ZO-AdaMM 对矩信息利用不足，导致收敛表现受限。本文提出 R-AdaZO，揭示一阶矩估计对零阶梯度估计的方差缩减作用，并据此改进二阶矩估计。理论分析表明该方法提升更新精度与稳定性，实验也显示其在多种零阶优化任务上取得更好收敛，为高维零阶优化提供了更有效的自适应机制。
source: ICML-2025-Accepted
selection_source: topic_research
id: openreview-icml-2025-npiibrg361
canonical_id: "work:6c94f5a47e2a97e16627cfe4"
publication_date: 2025-10-06
publication_date_precision: day
publication_date_source: "https://raw.githubusercontent.com/mlresearch/v267/gh-pages/_config.yml"
publication_date_kind: proceedings
official_pdf_url: "https://raw.githubusercontent.com/mlresearch/v267/main/assets/shu25b/shu25b.pdf"
official_link: "https://proceedings.mlr.press/v267/shu25b.html"
conference_acceptance_status: accepted
motivation: 现有自适应零阶方法对矩信息利用不足，导致收敛性能受限。
method: 提出 R-AdaZO，利用一阶矩的方差缩减效应并修正二阶矩估计。
result: 理论分析显示其提升零阶更新的精度与稳定性并改善收敛。
conclusion: 为高维零阶优化提供更有效的自适应矩估计方案并改善收敛表现。
---

## 摘要
近年来，零阶（ZO）优化在梯度信息不可获取或难以承受的场景中发挥着至关重要的作用，例如黑盒系统和资源受限环境。尽管 ZO-AdaMM 等现有自适应方法已展现出潜力，但它们从根本上受限于优化过程中对矩信息的利用不足，通常导致收敛性能不佳。为克服这些局限，本文提出了*改进的自适应零阶优化*（R-AdaZO）。具体而言，我们首先揭示了零阶梯度估计中一阶矩估计尚未被利用的方差缩减效应，该效应提升了零阶更新的准确性和稳定性。随后，我们基于这些方差缩减后的梯度估计来改进二阶矩估计，以更好地刻画优化景观的几何结构，从而实现更有效的零阶更新缩放。我们给出严格的理论分析，以表明：**_(a)_** *首次分析*零阶优化中一阶矩估计的方差缩减；**_(b)_** *改进的二阶矩估计*对其无方差理想情形具有更准确的近似；**_(c)_** *首个面向自适应零阶方法的方差感知收敛框架*，这可能具有独立价值；以及 **_(d)_** *R-AdaZO 相比 ZO-AdaMM 等现有基线具有更快的收敛速度*。我们的大量实验，包括合成问题、黑盒对抗攻击以及大语言模型（LLMs）的内存高效微调，进一步验证了 R-AdaZO 的优越收敛性，表明 R-AdaZO 为现实世界的零阶优化挑战提供了一种改进的解决方案。

## Abstract
Recently, zeroth-order (ZO) optimization plays an essential role in scenarios where gradient information is inaccessible or unaffordable, such as black-box systems and resource-constrained environments. While existing adaptive methods such as ZO-AdaMM have shown promise, they are fundamentally limited by their underutilization of moment information during optimization, usually resulting in underperforming convergence. To overcome these limitations, this paper introduces *Refined Adaptive Zeroth-Order Optimization* (R-AdaZO). Specifically, we first show the untapped variance reduction effect of first moment estimate on ZO gradient estimation, which improves the accuracy and stability of ZO updates. We then refine the second moment estimate based on these variance-reduced gradient estimates to better capture the geometry of the optimization landscape, enabling a more effective scaling of ZO updates. We present rigorous theoretical analysis to show **_(a)_** *the first analysis* to the variance reduction of first moment estimate in ZO optimization, **_(b)_** *the improved second moment estimates* with a more accurate approximation of its variance-free ideal, **_(c)_** *the first variance-aware convergence framework* for adaptive ZO methods, which may be of independent interest, and **_(d)_** *the faster convergence* of R-AdaZO than existing baselines like ZO-AdaMM. Our extensive experiments, including synthetic problems, black-box adversarial attack, and memory-efficient fine-tuning of large language models (LLMs), further verify the superior convergence of R-AdaZO, indicating that R-AdaZO offers an improved solution for real-world ZO optimization challenges.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：零阶（ZO）优化仅依赖函数值、不依赖显式梯度，适用于黑盒对抗攻击、资源受限环境下的大语言模型（LLM）微调等场景。
- **核心问题**：现有自适应 ZO 方法（如 ZO-AdaMM）虽引入 Adam 式一阶/二阶矩，但对矩信息利用不足：
  - 一阶矩仅被视为动量加速，未认识到其对高噪声 ZO 梯度估计的方差缩减作用；
  - 二阶矩直接用含噪梯度平方 \(g_t^2\) 更新，受 ZO 梯度高方差影响，难以准确刻画优化景观几何。
- **整体含义**：论文提出 **R-AdaZO（Refined Adaptive Zeroth-Order Optimization）**，通过“利用一阶矩的方差缩减效应，并用方差缩减后的梯度改进二阶矩”来提升自适应 ZO 优化的收敛速度与稳定性。论文发表于 ICML 2025。

## 2. 方法论

### 2.1 核心思想

- ZO 梯度估计通常为：
  \[
  \hat{\nabla}f(\theta,\xi)=\frac{d}{K}\sum_{k=1}^{K}\frac{f(\theta+\mu u_k;\xi)-f(\theta;\xi)}{\mu}u_k
  \]
  其方差通常很大，尤其当 \(K\ll d\)、平滑参数 \(\mu\) 较小时。
- R-AdaZO 的关键观察：
  - 一阶矩 \(m_t=\beta_1m_{t-1}+(1-\beta_1)g_t\) 对历史含噪梯度做指数平均，可显著降低 ZO 梯度估计方差；
  - 用方差缩减后的 \(m_t^2\) 替代原始 \(g_t^2\) 更新二阶矩，可得到更稳定的二阶矩估计，从而更准确反映损失曲面几何。

### 2.2 算法流程

R-AdaZO 每轮迭代执行：

1. 计算 ZO 梯度估计 \(g_t=\hat{\nabla}f(\theta_{t-1},\xi_t)\)；
2. 更新一阶矩：
   \[
   m_t=\beta_1m_{t-1}+(1-\beta_1)g_t
   \]
3. **精修二阶矩**：
   \[
   v_t=\beta_2v_{t-1}+(1-\beta_2)m_t^2
   \]
   注意这里是逐元素平方，形式上与 RMSProp 相似；
4. 参数更新：
   \[
   \theta_t=\theta_{t-1}-\eta\frac{m_t}{\sqrt{v_t}+\zeta}
   \]

与 ZO-AdaMM 的唯一核心差异是：**二阶矩由 \(g_t^2\) 改为 \(m_t^2\)**。因此实现上仅需一行改动，计算复杂度仍为每迭代 \(O(Kd)\)（不含函数评估），内存仍为 \(O(d)\)。

### 2.3 理论分析要点

- 使用随机平滑函数 \(F_\mu(\theta)=\mathbb{E}_{u\sim B^d}[F(\theta+\mu u)]\) 作为收敛分析对象。Lemma 5.1 表明 ZO 估计对 \(F_\mu\) 无偏，且 \(\|\nabla F-\nabla F_\mu\|\le \mu L\sqrt d\)。
- Lemma 5.2 给出 ZO 梯度方差上界，量级与 \(\frac{(\sigma^2+C^2)d}{K\mu^2}\) 相关，说明 ZO 场景下方差缩减至关重要。
- Theorem 5.3 首次给出 ZO 自适应优化中一阶矩的方差-偏差分解：方差项被缩小为原来的 \(\frac{1-\beta_1}{1+\beta_1}\Sigma^2\)，但 \(\beta_1\) 过大会引入偏差。
- Theorem 5.4 与 Corollary 5.5 比较精修二阶矩与常规二阶矩：R-AdaZO 的二阶矩上界中梯度估计方差 \(\Sigma^2\) 的影响被缩小 \(\frac{1-\beta_1}{1+\beta_1}\) 倍，更接近“无方差理想”二阶矩。
- 论文提出首个面向自适应 ZO 方法的**方差感知收敛框架**：利用 Hölder 不等式将平均梯度范数分解为与二阶矩相关的项 A 和归一化梯度项 B，分别界定后得到 R-AdaZO 与 ZO-AdaMM 的收敛界。
- 理论结论：当方差 \(\Sigma^2\) 主导时，R-AdaZO 相比 ZO-AdaMM 可获得约
  \[
  O\left(\sqrt[4]{\frac{1+\beta_1}{1-\beta_1}}\right)
  \]
  的收敛加速；较大 \(\beta_1\) 通常有利于 R-AdaZO。

## 3. 实验设计

- **合成函数实验**：
  - 场景：Quadratic、Cubic、Levy、Rosenbrock 四个合成非凸/经典优化函数，维度 \(d=10^4\)。
  - 对比方法：ZO-SGD、ZO-signSGD、ZO-RMSProp、ZO-AdaMM、R-AdaZO。
  - 评价指标：最优性差距 \(F(\theta)-\min_{\theta'}F(\theta')\) 随迭代次数变化。
  - 额外分析：固定不同 \(\beta_1\)，比较一阶矩与真实梯度的余弦相似度，以及精修二阶矩与基于真实梯度平方的二阶矩之间的相对误差。

- **黑盒对抗攻击**：
  - 场景：MNIST 图像黑盒对抗攻击，在 \(L_\infty\) 扰动约束 0.2 下寻找使模型误分类的扰动。
  - 对比方法：ZO-RMSProp、ZO-AdaMM、R-AdaZO。
  - 评价指标：成功攻击所需迭代次数及标准差。

- **内存高效 LLM 微调**：
  - 模型：OPT-1.3B、OPT-13B。
  - 数据集：SST-2、Copa。
  - 方法：LoRA 适配器下的零阶微调。
  - 对比方法：ZO-RMSProp、ZO-AdaMM、R-AdaZO。
  - 额外分析：不同 \(\beta_1\in\{0.3,0.6,0.9\}\) 对 R-AdaZO 收敛的影响。

- **Benchmark 与公平性设置**：
  - 合成实验统一初始化与超参数：\(\beta_1=0.9,\beta_2=0.99,K=10,\eta=0.001,\mu=0.005\)。
  - 对抗攻击统一：\(\beta_1=0.9,\beta_2=0.99,K=2,\eta=0.01,\mu=0.005\)。
  - LLM 微调统一：\(\beta_1=0.9,\beta_2=0.99,K=1,\eta=0.00005,\mu=0.001\)。
  - 每条曲线/结果通常为 3 次或 5 次独立运行的平均。

## 4. 资源与算力

- 论文正文与附录实验设置中**未明确报告**所使用的 GPU 型号、GPU 数量、训练总时长、能耗或具体算力预算。
- 实验涉及 OPT-1.3B 与 OPT-13B 的 LoRA 零阶微调，可推断需要一定规模 GPU 资源，但论文未给出可核验的硬件配置与运行时间。
- 因此，关于算力使用情况，本文信息不足，无法准确总结具体资源规模。

## 5. 实验数量与充分性

- **实验组别大致包括**：
  - 4 个合成函数上的 5 种方法收敛对比；
  - 一阶矩与二阶矩的机制分析，涉及多个 \(\beta_1\) 取值；
  - 1 组 MNIST 黑盒对抗攻击对比，3 种方法、5 次独立运行；
  - 3 组 LLM 微调设置：OPT-1.3B/SST-2、OPT-13B/SST-2、OPT-13B/Copa，3 种方法；
  - 1 组 LLM 微调中不同 \(\beta_1\) 的消融/敏感性分析。
- **充分性评价**：
  - 覆盖合成优化、安全攻击、LLM 微调三类代表性 ZO 场景，且配有理论分析，整体较充分；
  - 但对抗攻击仅使用 MNIST 上的单图像/有限设置，LLM 仅覆盖 OPT 系列与两个数据集，外部有效性仍有限；
  - 缺少更多 ZO 梯度估计器、更多自适应变体、更多模型规模与数据集的系统比较；
  - 未报告多次运行的统计显著性检验，主要给出均值与标准差/曲线。
- **公平性评价**：
  - 同一场景下各方法使用相同初始化与超参数，比较口径较一致；
  - 但固定超参数可能未对每个基线单独调优，存在基线未达最佳配置的风险；R-AdaZO 的 \(\beta_1\) 敏感性也提示超参数选择会影响结论。

## 6. 主要结论与发现

- R-AdaZO 在合成函数、黑盒对抗攻击和 LLM 微调中均比 ZO-AdaMM、ZO-RMSProp 等基线收敛更快。
- 黑盒对抗攻击中，R-AdaZO 平均约 2900 次迭代成功，而 ZO-RMSProp/ZO-AdaMM 约 15500–15600 次，报告约 **5.4× 加速**。
- LLM 微调中，达到相同训练损失时，R-AdaZO 在 OPT-1.3B/SST-2 上约 **4.29× 加速**，在 OPT-13B/SST-2 上约 **3.75× 加速**。
- ZO-AdaMM 与 ZO-RMSProp 的收敛曲线高度相似，说明仅引入一阶矩动量对自适应 ZO 的增益有限；**精修二阶矩是 R-AdaZO 性能提升的关键**。
- 实验支持理论洞察：较大 \(\beta_1\) 通常改善 R-AdaZO 收敛，但一阶矩分析也显示过大 \(\beta_1\) 会带来偏差权衡。
- 理论表明 R-AdaZO 通过降低二阶矩中梯度估计方差的影响，获得更准确的几何缩放，从而加速收敛。

## 7. 优点

- **方法极简、易部署**：只需将二阶矩更新从 \(g_t^2\) 改为 \(m_t^2\)，一行改动即可集成到现有自适应 ZO 优化器。
- **计算与内存开销低**：与 ZO-AdaMM 同阶，未引入额外显著成本。
- **理论贡献清晰**：
  - 首次分析 ZO 优化中一阶矩的方差缩减；
  - 给出精修二阶矩更接近无方差理想的界；
  - 提出首个方差感知的自适应 ZO 收敛框架，具有独立参考价值。
- **实验覆盖较多样**：从合成函数到黑盒攻击再到 LLM 微调，验证了方法的通用性。
- **机制分析较好**：通过余弦相似度和二阶矩相对误差实验，直接支撑“一阶矩降方差、二阶矩更准确”的设计动机。

## 8. 不足与局限

- **理论假设较强**：依赖有界函数值、坐标级 Lipschitz 光滑、有界方差等假设；实际深度模型是否满足仍需谨慎看待。
- **二阶矩理论界可能较松**：作者也指出精修二阶矩的界较松，导致 \(\beta_1\) 对二阶矩误差的实验趋势与理论不完全一致。
- **实验覆盖仍有限**：
  - 对抗攻击仅 MNIST 且实验规模较小；
  - LLM 仅 OPT-1.3B/13B 与 SST-2/Copa，未覆盖更多模型家族、任务与更大规模模型；
  - 未系统比较不同 ZO 梯度估计器（如坐标扰动、核方法估计等）下的普适性。
- **公平性风险**：各方法使用固定统一超参数，虽保证口径一致，但可能未对基线进行充分调参；缺少统计显著性检验。
- **资源信息缺失**：未报告 GPU 型号、数量与训练时长，复现成本和算力需求不透明。
- **应用限制**：方法仍是零阶优化，函数评估次数 \(K\) 与维度 \(d\) 带来的开销依然存在；在极高维、极低查询预算场景中的实际收益仍需进一步验证。

（完）
