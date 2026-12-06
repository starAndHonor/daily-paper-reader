---
title: "Revisiting Zeroth-Order Optimization:  Minimum-Variance Two-Point Estimators and  Directionally Aligned Perturbations"
title_zh: 重新审视零阶优化：最小方差两点估计器与方向对齐扰动
authors: "Shaocong Ma, Heng Huang"
date: 2025-01-22
pdf: "https://proceedings.iclr.cc/paper_files/paper/2025/file/2345275663a15ee92a06bc957be54a2c-Paper-Conference.pdf"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 推导最小方差两点零阶估计器，并提出方向对齐的扰动分布
tldr: 两点零阶梯度估计器的方差取决于扰动分布，但既有方法多固定扰动长度而忽视方向信息。作者将扰动分布选择建模为受约束的泛函优化问题，推导出使渐近方差最小的分布，发现最优扰动应与真实梯度方向对齐而非保持定长。理论与实验分析验证了方向对齐扰动的优势，为高维零阶优化的方差缩减提供了新原则。
source: ICLR-2025-Accepted
selection_source: topic_research
id: openreview-iclr-2025-ywfosit9ik
canonical_id: "work:2d6f089812c35e7a68ca0163"
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
official_pdf_url: "https://proceedings.iclr.cc/paper_files/paper/2025/file/2345275663a15ee92a06bc957be54a2c-Paper-Conference.pdf"
official_link: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/2345275663a15ee92a06bc957be54a2c-Abstract-Conference.html"
conference_acceptance_status: accepted
figures_json: "[{\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-001.webp\", \"caption\": \"\", \"page\": 7, \"index\": 1, \"width\": 2937, \"height\": 2929}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-002.webp\", \"caption\": \"\", \"page\": 7, \"index\": 2, \"width\": 6000, \"height\": 3000}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-003.webp\", \"caption\": \"\", \"page\": 8, \"index\": 3, \"width\": 4471, \"height\": 1770}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-004.webp\", \"caption\": \"\", \"page\": 9, \"index\": 4, \"width\": 2537, \"height\": 2536}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-005.webp\", \"caption\": \"\", \"page\": 9, \"index\": 5, \"width\": 2537, \"height\": 2536}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-006.webp\", \"caption\": \"\", \"page\": 10, \"index\": 6, \"width\": 2540, \"height\": 2540}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-007.webp\", \"caption\": \"\", \"page\": 25, \"index\": 7, \"width\": 2540, \"height\": 2540}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-008.webp\", \"caption\": \"\", \"page\": 25, \"index\": 8, \"width\": 2536, \"height\": 2544}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-009.webp\", \"caption\": \"\", \"page\": 26, \"index\": 9, \"width\": 1478, \"height\": 1240}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-010.webp\", \"caption\": \"\", \"page\": 26, \"index\": 10, \"width\": 3408, \"height\": 2509}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-011.webp\", \"caption\": \"\", \"page\": 26, \"index\": 11, \"width\": 2138, \"height\": 1135}, {\"url\": \"assets/figures/openreview/openreview-iclr-2025-ywfosit9ik/fig-012.webp\", \"caption\": \"\", \"page\": 27, \"index\": 12, \"width\": 4720, \"height\": 1515}]"
motivation: 现有零阶方法多采用定长扰动，忽视了扰动方向对估计方差的影响。
method: 把扰动分布选择形式化为受约束的泛函优化，求解使渐近方差最小的分布。
result: 分析表明最优扰动可与真实梯度方向对齐，并在理论与实验中降低方差。
conclusion: 方向对齐扰动为高维零阶梯度估计的方差缩减提供了新的设计准则。
---

## 摘要
在本文中，我们研究两点零阶梯度估计器，并识别当扰动步长趋于零时，使该估计器渐近方差最小的随机扰动分布。我们将其表述为扰动分布空间上的约束泛函优化问题。我们的发现表明，这种理想扰动可以沿真实梯度方向对齐，而不是保持固定长度。尽管现有研究主要关注固定长度扰动，但方向对齐的潜在优势一直被忽视。为填补这一空白，我们深入探讨方向对齐扰动（DAP）方案的理论与经验性质，该方案在关键方向上自适应地提供更高精度。此外，我们为使用 δ-无偏随机扰动的随机梯度下降提供了收敛性分析，将现有复杂度界扩展到更广泛的扰动范围。通过在合成问题和实际任务上的经验评估，我们证明 DAP 在特定条件下优于传统方法。

## Abstract
In this paper, we explore the two-point zeroth-order gradient estimator and identify the distribution of random perturbations that minimizes the estimator's asymptotic variance as the perturbation stepsize tends to zero. We formulate it as a constrained functional optimization problem over the space of perturbation distributions. Our findings reveal that such desired perturbations can align directionally with the true gradient, instead of maintaining a fixed length. While existing research has largely focused on fixed-length perturbations, the potential advantages of directional alignment have been overlooked. To address this gap, we delve into the theoretical and empirical properties of the directionally aligned perturbation (DAP) scheme, which adaptively offers higher accuracy along critical directions. Additionally, we provide a convergence analysis for stochastic gradient descent using $\delta$-unbiased random perturbations, extending existing complexity bounds to a wider range of perturbations. Through empirical evaluations on both synthetic problems and practical tasks, we demonstrate that DAPs outperform traditional methods under specific conditions.

---

## 论文详细总结（自动生成）

# 论文深度总结：重新审视零阶优化——最小方差两点估计器与方向对齐扰动

---

## 1. 核心问题与整体含义（研究动机与背景）

**背景**：零阶优化（Zeroth-Order Optimization, ZOO）仅依赖函数值查询即可优化目标函数，在梯度不可用或计算代价过高的场景中具有重要价值，包括黑盒对抗攻击、物理信息神经网络、大语言模型（LLM）内存高效微调以及强化学习等。

**核心工具**：ZOO 中最常用的梯度近似方式是**两点梯度估计器**：

$$\hat{\nabla}f(x;\xi,v) := \frac{1}{\mu}\big[f(x+\mu v;\xi)-f(x;\xi)\big]v$$

其中 $\mu$ 为扰动步长，$v$ 为随机扰动向量。

**核心问题**：
- **Q1**：如何确定使两点估计器渐近方差（$\mu \to 0$）最小的随机扰动分布类？现有文献通常只分析高斯分布、均匀球面分布等特定扰动，缺乏统一的理论框架来解释“为何这些扰动是方差最优的”。
- **Q2**：能否利用理论洞察设计出优于现有方法的扰动方案？

**整体意义**：论文将扰动分布的选择建模为受约束的泛函优化问题，揭示了**方向对齐扰动（DAP）** 这一被长期忽视的最优扰动类别，并将零阶 SGD 的复杂度界推广到更广泛的 $\delta$-无偏扰动族。

---

## 2. 方法论

### 2.1 核心思想：约束泛函优化框架

论文将扰动分布的选择形式化为如下优化问题：

$$\min_{\mathcal{V}} \; \mathbb{E}_{v\sim\mathcal{V}}\; a^\top (vv^\top)^2 a \quad \text{s.t.} \quad \mathbb{E}_{v\sim\mathcal{V}}[vv^\top] = \delta I_d$$

其中 $a := \nabla f(x)$，$\delta > 0$ 为缩放常数。约束条件即 **$\delta$-无偏性假设**（Assumption 2.1），保证当 $\mu \to 0$ 时估计器方向与真实梯度一致。

### 2.2 关键技术细节：Theorem 2.2（最小方差条件）

通过 Cauchy-Schwarz 不等式构造 $f = (v^\top a)v - \delta a$ 与 $g = (\|v\|^2 - \delta d)a$，证明：

$$d\delta^2\|a\|^2 \le \mathbb{E}_{v\sim\mathcal{V}}\; a^\top(vv^\top)^2 a \le \delta^2 d\|a\|^2 + \frac{\|a\|^2}{2}\rho_\mathcal{V} + \frac{\|a\|^2}{2}\sqrt{\rho_\mathcal{V}^2 + 4\delta^2(d-1)\rho_\mathcal{V}}$$

其中 $\rho_\mathcal{V} := \mathbb{E}\|v\|^4 - \delta^2 d^2$。等号成立当且仅当以下**两个充分条件之一**满足：

- **(a) 固定长度扰动**：$\|v\|^2 = d\delta$ 几乎必然成立。涵盖均匀球面分布、Rademacher 分布、随机坐标扰动等。
- **(b) 方向对齐扰动（DAP）**：$(a^\top v)^2 = \delta\|a\|^2$ 几乎必然成立。即扰动分布在超平面 $a^\top v = \pm\sqrt{\delta}\|a\|$ 上。

**重要推论**：高斯扰动 $v \sim \mathcal{N}(0, I_d)$ 的四阶矩为 $d^2 + 2d > d^2$，**并非最小方差扰动**，尽管其在文献中被广泛使用。

### 2.3 算法流程

**Algorithm 1（从超平面采样 DAP）**：
1. 生成随机向量 $v_{\text{ini}}$ 满足 $\mathbb{E}[v_{\text{ini}}v_{\text{ini}}^\top] = \delta I_d$；
2. 生成独立 Rademacher 随机变量 $\xi \in \{-1,+1\}$；
3. 将 $v_{\text{ini}}$ 投影到随机平面 $\mathcal{P}_\xi = \{v : a^\top v = \xi\sqrt{\delta}\|a\|\}$ 上，输出 $v := \text{Proj}_{\mathcal{P}_\xi}(v_{\text{ini}})$。

Proposition 4.1 证明该采样满足：(a) $(v^\top a)^2 = \delta\|a\|^2$；(b) $\mathbb{E}[vv^\top] = \delta I_d$。

**Algorithm 2（DAP 的实用梯度估计器）**：
1. 用 $b/2$ 个均匀扰动得到梯度估计 $\hat{\nabla}f(x)$；
2. 以 $\hat{\nabla}f(x)$ 为输入，通过 Algorithm 1 生成 $b/2$ 个 DAP；
3. 用这些 DAP 得到另一个估计 $\tilde{\nabla}f(x)$；
4. 输出 $\frac{1}{2}[\hat{\nabla}f(x) + \tilde{\nabla}f(x)]$。

### 2.4 收敛性分析（Theorem 3.1 & Corollary 3.2）

在 $L$-光滑与强凸假设下，对使用 $\delta$-无偏扰动的 SGD 给出非凸与强凸两种收敛界：

- **非凸**：$\min_{1\le t\le T}\mathbb{E}\|\nabla f(x_t)\|^2 \le \frac{f(x_1)-f^*}{\delta\eta T} + \frac{2\eta}{\delta}\big[LB^2(1+\beta_\mathcal{V}) + \mu^2\alpha_\mathcal{V}\big]$
- **强凸**：$\mathbb{E}f(x_T)-f^* \le (1-\frac{c}{2}\delta\eta)^{T-1}(f(x_1)-f^*) + \frac{2}{c\delta}\eta[LB^2(1+\beta_\mathcal{V})+\mu^2\alpha_\mathcal{V}]$

其中 $\rho_\mathcal{V} = \mathbb{E}\|v\|^4 - \delta^2 d^2$，$\alpha_\mathcal{V} = L^3\mathbb{E}\|v\|^4$，$\beta_\mathcal{V} = 2\delta^2 d + \rho_\mathcal{V} + 1 - 2\delta$。

**Corollary 3.2**：当 $\mathcal{V}$ 达到最小方差时，取 $\delta=1$，$\eta=\Theta(\epsilon/d)$，$\mu=O(\epsilon/d)$，非凸情形需 $T \le O(d/\epsilon^2)$ 次迭代，强凸情形需 $T \le O(d/\epsilon)$ 次迭代，达到已知最优维度依赖。

---

## 3. 实验设计

### 3.1 合成优化问题

- **目标函数**：
  - 二次函数 $f_{\text{Quad}}(x) = x^\top A x$，$A$ 的元素独立采样自 $U[0,1]$，人为将 $x$ 的一半元素置零以制造梯度稀疏性；
  - 乘积函数 $f_{\text{Prod}}(x) = \prod_{i=1}^d x_i$，将第一个元素置零，制造极端稀疏情形（仅一个非零梯度分量）。
- **设置**：维度 $d=16$，扰动步长 $\mu=10^{-4}$。
- **评价指标**：$\tau$-MSE（仅计算梯度幅值超过阈值 $\tau=10^{-4}$ 的有效方向上的误差）。
- **对比方法**：
  - DAP（使用精确梯度，Exact Gradient）
  - DAP（使用经验估计梯度，Empirical Gradient，即 Algorithm 2）
  - 均匀球面扰动（Uniform Perturbation）
  - 高斯扰动（Gaussian Perturbation）

### 3.2 语言模型微调

- **模型与数据**：OPT-1.3b 在 SST-2 情感分类数据集上进行零阶微调。
- **超参数**：学习率 $\eta=10^{-4}$，扰动步长 $\mu=10^{-5}$，零阶估计批大小 $b=2$，SGD 更新批大小 16。
- **对比方法**：高斯平滑、均匀平滑、DAP；附录中额外对比 Rademacher 扰动与随机坐标扰动。

### 3.3 附加实验（附录 E.2）

- **网格优化问题**：二维泊松方程 $\Delta\phi = f$ 的粗网格（$10\times10$）优化，目标是最小化粗网格数值解与细网格（$20\times20$）解之间的 $L_\infty$ 距离。批大小 $b=512$，$\mu=10^{-5}$，$\eta=0.1$。

---

## 4. 资源与算力

论文在附录 D 中明确说明：

- **硬件环境**：RHEL8 集群，配备**双 AMD EPYC 9124 处理器**与**8 块 NVIDIA RTX 6000 Ada Generation GPU**。
- **软件环境**：Python 3.10.10。
- **训练时长**：**未明确报告**各实验的具体 GPU 小时数或训练时长。

---

## 5. 实验数量与充分性

### 实验规模
- **合成实验**：2 个目标函数 × 4 种方法 × 多组批大小扫描（Figure 3）。
- **LLM 微调**：1 个模型（OPT-1.3b）× 1 个数据集（SST-2）× 最多 5 种扰动方法（主文 3 种 + 附录 2 种）。
- **网格优化**：1 个 PDE 场景 × 3 种方法（均匀、高斯、DAP）。
- **可视化分析**：Figure 1–2 展示 DAP 的各向异性性质；Figure 8 展示估计梯度空间分布。

### 充分性与公平性评估
- **优点**：合成实验明确构造了梯度稀疏场景，直接验证 DAP 在“有效维度”上的优势；LLM 微调保持超参数一致以确保公平对比；附录补充了 Rademacher 与随机坐标扰动，扩大了基线覆盖。
- **不足**：
  - 实验覆盖范围较窄：仅一个 LLM（OPT-1.3b）和一个下游任务（SST-2），未涉及更大模型或多任务；
  - 合成实验维度固定为 $d=16$，未系统扫描高维（如 $d=100$、$d=1000$）情形；
  - 缺少与更多先进零阶优化方法（如 ZO-SVRG、LOZO 等）的端到端对比；
  - DAP 的批大小敏感性分析仅在合成实验中给出，LLM 实验固定 $b=2$，未做批大小消融。

---

## 6. 主要结论与发现

1. **最小方差扰动的完整刻画**：两点估计器渐近方差最小的充分条件有两类——(a) 固定长度扰动 $\|v\|^2 = d\delta$；(b) 方向对齐扰动 $(a^\top v)^2 = \delta\|a\|^2$。后者在文献中几乎未被探索。
2. **高斯扰动非最优**：高斯分布的四阶矩 $d^2+2d$ 严格大于最小值 $d^2$，因此不属于最小方差扰动类。
3. **DAP 的各向异性优势**：DAP 在梯度幅值大的方向上自适应地降低估计方差，在梯度稀疏或各维度量级差异大的场景中尤为有效（Figure 2 直观展示）。
4. **收敛性推广**：将零阶 SGD 的最优复杂度 $O(d/\epsilon^2)$（非凸）与 $O(d/\epsilon)$（强凸）从特定扰动推广到所有满足最小方差条件的 $\delta$-无偏扰动族，涵盖均匀平滑、Rademacher、坐标下降、随机子空间、正交扰动以及 DAP。
5. **实证有效性**：在梯度稀疏的合成问题上，DAP 的 $\tau$-MSE 显著低于均匀与高斯扰动；在 OPT-1.3b/SST-2 微调中，DAP 以 $b=2$ 的小批大小即取得更快的收敛与更高的最终精度；在网格优化中 DAP 同样优于基线。

---

## 7. 优点

- **理论贡献扎实**：首次将扰动分布选择形式化为约束泛函优化问题，给出最小方差的充分条件，统一解释了固定长度扰动族的有效性，并发现被忽视的 DAP 类。
- **分析工具新颖**：Theorem 2.2 的证明通过构造 Cauchy-Schwarz 不等式中的 $f$、$g$ 向量，并精细分析等号条件，数学上简洁而深刻。
- **收敛分析覆盖面广**：Theorem 3.1 不依赖特定分布密度形式，仅依赖四阶矩有限性，将复杂度界扩展到一般 $\delta$-无偏扰动。
- **算法可落地**：Algorithm 1 给出可证明满足 DAP 性质的采样策略，Algorithm 2 通过“先估计、再对齐”的两阶段设计解决了真实梯度未知的实际困难。
- **实验针对性强**：合成实验刻意构造梯度稀疏场景，精准验证 DAP 在“有效维度”上的理论优势；LLM 微调实验贴合当前 ZOO 的核心应用场景。

---

## 8. 不足与局限

- **内存开销**：DAP 的投影步骤需要存储完整梯度估计（维度 $d$），在超大模型场景下相比均匀/高斯扰动引入额外内存负担（论文 Limitations 中自述）。
- **稠密梯度场景可能失效**：当梯度稠密且各维度量级相近时，梯度估计误差可能抵消方向对齐带来的收益，DAP 未必优于固定长度扰动。
- **最小方差条件仅为充分条件**：论文明确指出条件 (a)(b) 并非必要条件（如 DAP 与均匀扰动的混合分布也可达到最小方差），充分必要条件仍是开放问题。
- **实验覆盖有限**：仅测试一个 LLM（OPT-1.3b）与一个分类任务（SST-2），未验证更大模型（如 LLaMA 系列）或生成任务；合成实验维度固定 $d=16$，缺乏高维可扩展性验证。
- **基线对比不够全面**：未与 ZO-SVRG、ZO-SPIDER、LOZO 等方差缩减型零阶方法对比；LLM 实验批大小固定为 2，未分析批大小对 DAP 收益的影响。
- **采样策略的近似性**：Algorithm 2 使用估计梯度替代真实梯度进行投影，理论保证仅对精确梯度成立，实际性能受估计质量影响，论文未给出该近似误差的理论刻画。
- **算力报告不完整**：未说明各实验的具体训练时长与 GPU 占用，复现成本难以评估。

---

（完）
