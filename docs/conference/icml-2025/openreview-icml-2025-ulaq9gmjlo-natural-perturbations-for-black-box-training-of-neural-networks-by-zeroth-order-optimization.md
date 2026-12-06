---
title: Natural Perturbations for Black-box Training of Neural Networks by Zeroth-Order Optimization
title_zh: 基于零阶优化的神经网络黑箱训练中的自然扰动
authors: "Hiroshi Sawada, Kazuo Aoyama, Yuya Hikima"
date: 2025-05-01
pdf: "https://raw.githubusercontent.com/mlresearch/v267/main/assets/sawada25a/sawada25a.pdf"
tags: ["query:zeroth-order"]
score: 8.0
evidence: 零阶黑盒训练与熵最大化自然扰动采样
tldr: 硬件直接实现的神经网络缺乏内部信息，反向传播训练结果不准确，因此需要零阶优化，而其中参数扰动的采样策略至关重要。作者提出自然扰动概念，借鉴自然梯度思想，在最大化扰动熵的同时约束网络条件分布不发生剧烈变化。在多个任务上的实验显示该采样策略优于已有方法。该工作为零阶黑盒训练的扰动设计提供了兼顾探索性与稳定性的新思路。
source: ICML-2025-Accepted
selection_source: topic_research
id: openreview-icml-2025-ulaq9gmjlo
canonical_id: "work:6460016bb6620f59b3b3f8d3"
publication_date: 2025-10-06
publication_date_precision: day
publication_date_source: "https://raw.githubusercontent.com/mlresearch/v267/gh-pages/_config.yml"
publication_date_kind: proceedings
official_pdf_url: "https://raw.githubusercontent.com/mlresearch/v267/main/assets/sawada25a/sawada25a.pdf"
official_link: "https://proceedings.mlr.press/v267/sawada25a.html"
conference_acceptance_status: accepted
motivation: 硬件实现的网络缺乏内部信息，反向传播训练不准确，需零阶优化。
method: 提出自然扰动采样，最大化扰动熵并约束网络条件分布不剧变。
result: 在多项黑盒训练任务上优于已有的扰动采样方法。
conclusion: 为零阶黑盒训练的扰动设计提供兼顾探索与稳定的思路。
---

## 摘要
本文提出了一种新颖的概念——自然扰动，用于通过零阶优化对神经网络进行黑箱训练。当神经网络直接以硬件实现时，由于缺乏详细的内部信息，利用反向传播训练其参数会得到不准确的结果。我们转而采用零阶优化，其中参数扰动的采样至关重要。我们提出的采样策略最大化扰动的熵，并引入一个正则化项，使得以神经网络为条件的概率分布不会发生剧烈变化，这继承了自然梯度的概念。实验结果表明，我们的方法在不同数据集、任务和架构上具有优越性。

## Abstract
This paper proposes a novel concept of natural perturbations for black-box training of neural networks by zeroth-order optimization. When a neural network is implemented directly in hardware, training its parameters by backpropagation ends up with an inaccurate result due to the lack of detailed internal information. We instead employ zeroth-order optimization, where the sampling of parameter perturbations is of great importance. The sampling strategy we propose maximizes the entropy of perturbations with a regularization that the probability distribution conditioned by the neural network does not change drastically, by inheriting the concept of natural gradient. Experimental results show the superiority of our proposal on diverse datasets, tasks, and architectures.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义（研究动机与背景）

- **背景**：当神经网络直接以硬件形式实现（如光学神经网络、模拟存内计算）时，反向传播需要精确的内部信息（激活函数导数、层间输入等），但硬件制造变异、仿真误差等使这些信息难以准确获得，导致反向传播训练结果不准确。
- **问题**：此类场景只能进行黑箱优化，即只能查询损失函数值而无法获得精确梯度。零阶（ZO）优化因基于近似梯度、类似反向传播的局部搜索，被认为可扩展到中等规模参数网络，但其核心是参数扰动采样。
- **现有采样策略的不足**：
  - 从 \(N(0,I)\) 采样忽略了深层网络中参数之间的相关性；
  - 坐标式 one-hot 扰动虽可缓解相关性，但每次只能改变一个参数，查询成本随参数数 \(N\) 线性增长；
  - 已有 ZO 自然梯度方法只修改梯度向量，未给出合适的扰动采样分布。
- **整体含义**：论文提出“自然扰动”概念，将自然梯度中利用 Fisher 信息矩阵（FIM）正则化函数空间变化的思路，迁移到 ZO 优化的扰动分布设计中，在“广泛探索”和“训练稳定”之间取得平衡。

## 2. 方法论：核心思想、关键技术细节与算法流程

- **核心思想**：将扰动分布限制为多元高斯 \(u\sim N(0,\Sigma)\)，通过最大化熵并正则化参数空间差异（PSD）和函数空间差异（FSD）来设计协方差 \(\Sigma\)。
- **自然扰动的准则**：
  - 熵：\(h(\Sigma)=\frac12[N\ln(2\pi)+\ln\det\Sigma+N]\)；
  - 期望 PSD：\(\frac12 E_u[\|u\|_2^2]=\frac12\mathrm{tr}(\Sigma)\)；
  - 期望 FSD：\(E_u[\xi_D(u)]\approx\frac12\mathrm{tr}(F_\theta\Sigma)\)，其中 \(F_\theta\) 为 Fisher 信息矩阵；
  - 最小化 \(C(\Sigma)=-h(\Sigma)+\frac{\lambda_P}{2}E_u[\|u\|_2^2]+\lambda_F E_u[\xi_D(u)]\)。
- **闭式解**：
  \[
  \Sigma=(\lambda_P I+\lambda_F F_\theta)^{-1}.
  \]
  - 当 \(\lambda_P=1,\lambda_F=0\) 时退化为 \(N(0,I)\) 采样；
  - \(\lambda_F>0\) 时引入 FIM，使扰动在参数相关方向上受到约束，避免条件分布剧烈变化。
- **与自然梯度的关系**：自然梯度更新为
  \[
  \delta\theta=-\eta(\lambda_P I+\lambda_F F_\theta)^{-1}\nabla_\theta\ell_D(\theta),
  \]
  自然扰动采样协方差采用同一形式，因此 ZO 近似梯度可视为对自然梯度的黑箱近似。
- **理论性质**：在损失函数 \(L\)-光滑假设下，自然扰动 ZO 梯度近似与自然梯度之间的误差有上界，形如
  \[
  \left\|\hat\nabla^{(NP)}_\theta\ell_D(\theta)-\nabla^{(NG)}_\theta\ell_D(\theta)\right\|_2
  \le \frac{\mu L}{2}\left(\frac{3+N}{\lambda_P}\right)^{3/2}.
  \]
  即平滑参数 \(\mu\) 足够小、\(\lambda_P\) 不太小时，近似自然梯度较好。
- **黑箱 FIM 计算**：
  - 利用
    \[
    F_\theta=E_x[J_{y\theta}^T F_y J_{y\theta}],
    \]
    其中 \(F_y\) 为输出分布的白箱 FIM（分类任务用 softmax 计算，回归任务可取 \(I\)）；
  - Jacobian \(J_{y\theta}\) 通过逐参数差分
    \[
    \delta y_n=\frac{f(x,\theta+\mu e_n)-f(x,\theta)}{\mu}
    \]
    以黑箱方式计算，查询成本为 \(N\)。
- **块坐标近似**：
  - 将参数分成 \(B\) 个小块，每块参数数不超过 \(N_{\max}\)；
  - 每次扰动只允许一个块非零，协方差矩阵块对角化：
    \[
    \Sigma_b=(\lambda_P I+\lambda_F F_{\theta^{(b)}})^{-1};
    \]
  - 只需计算和求逆小块 FIM，使 CNN、RNN、MZI 光学网络等结构可处理；
  - 为降低 Jacobian 计算带来的额外查询开销，引入超参数 \(T_{ud}\)，每隔 \(T_{ud}\) 步才更新一个块的 \(\Sigma_b\)。
- **算法流程（Algorithm 2 概要）**：
  1. 初始化参数 \(\theta\)，分块，初始化各块 \(\Sigma_b=I\)；
  2. 每个迭代采样 mini-batch，计算损失；
  3. 每隔 \(T_{ud}\) 步采样一个块 \(b\)，黑箱计算 \(J_{y\theta^{(b)}}\) 和 \(F_y\)，得到 \(F_{\theta^{(b)}}\)，更新 \(\Sigma_b\)；
  4. 采样 \(Q\) 个块坐标自然扰动，构造完整扰动向量；
  5. 用 ZO 差分公式估计梯度并更新参数。

## 3. 实验设计：数据集/场景、Benchmark 与对比方法

- **数据集/任务与架构**：
  - **MNIST**：CNN（矩阵参数化），\(N=2586\)；
  - **FashionMNIST**：CNN（矩阵参数化），\(N=2586\)；
  - **Equalization**：基于 Mach-Zehnder 干涉仪（MZI）的光学神经网络前馈结构，\(N=560\)，回归任务，评价指标为测试 \(R^2\)；
  - **Copying memory**：基于 MZI 的 RNN，\(N=3168\)，测试长时记忆能力；
  - **CIFAR10**：MLP-Mixer，\(N=33642\)。
- **对比方法**：
  - **ZO-I**：从 \(N(0,I)\) 采样的标准零阶优化；
  - **ZO-co**：坐标式 one-hot 扰动；
  - **ZO-NP**：论文提出的自然扰动方法；
  - 附录中额外与 **CMA-ES** 对比（限于小规模网络，\(N=816\) 或 \(560\)）。
- **实验设置**：
  - 使用 PyTorch，Adam 优化器，mini-batch 大小为 100；
  - \(\mu=0.001\)，\(\lambda_P=1\)，\(T_{ud}=100\)；
  - \(Q\) 多数任务为 20，CIFAR10 为 200；
  - \(\lambda_F\) 按任务设置（10 或 100）；
  - 每个结果报告 5 次运行的均值±标准差，主表用单侧 Mann-Whitney U 检验，显著性水平 \(p=0.008\)。
- **Benchmark 性质**：主实验以测试准确率（Equalization 为测试 \(R^2\)）为指标，在相同查询预算下比较；ZO-NP 因需额外查询计算 Jacobian，允许的 epoch 数少于基线。

## 4. 资源与算力

- 文中明确提到使用 **NVIDIA RTX A6000（48 GB）** 运行实验，使用 PyTorch。
- 未明确说明 GPU 数量、总训练时长或总 GPU 小时数；从表述看应为单卡环境，但论文未显式给出“单卡”字样。
- 文中给出了部分耗时信息：
  - 表 2 报告每 epoch 平均耗时：MNIST 上 ZO-NP 约 5.04 秒，FashionMNIST 约 5.04 秒，Equalization 约 3.36 秒，Copying memory 约 90.89 秒，CIFAR10 约 45.79 秒；
  - 附录 D.4 对 \(N=1,706,762\) 的扩大 MLP-Mixer，ZO-NP 约 650.79 秒/epoch，内存约 31.10 GB。
- 因此，算力信息部分可总结为：**使用单台配备 RTX A6000 48GB 的机器，未报告总训练时长/GPU 小时，仅报告了每 epoch 时间和内存占用**。

## 5. 实验数量与充分性

- **主实验**：5 个数据集/任务 × 3 种 ZO 方法，每组 5 次运行，覆盖 CNN、MLP-Mixer、MZI 前馈网络、MZI RNN 等多种架构。
- **消融与补充实验**：
  - 块大小 \(N_{\max}\) 的影响（图 7、表 3）；
  - 扰动数量 \(Q\) 的影响（表 4，\(Q=1,2,5,10,20,50,100\)）；
  - FSD 权重 \(\lambda_F\) 和更新频率 \(T_{ud}\) 的敏感性（图 8）；
  - 不同学习率的影响（附录 D.1，5 个学习率）；
  - 与 CMA-ES 的对比（附录 D.2）；
  - 收敛行为与耗时分析（附录 D.3、表 2）；
  - 百万参数规模的计算开销与 FIM 更新覆盖分析（附录 D.4、表 6、表 7）。
- **充分性评价**：
  - 实验覆盖面较广，包含分类、回归、记忆任务和多种网络参数化方式；
  - 有统计检验、多次重复、超参数敏感性和计算开销分析，整体较充分；
  - 但真实硬件实验缺失，主要在软件模拟环境验证；
  - CMA-ES 对比仅限小规模网络，未与遗传算法、细菌觅食等其他黑箱方法系统比较；
  - \(\lambda_F\) 按任务定制，可能引入调参优势；基线方法虽做了学习率扫描，但整体公平性仍需谨慎看待；
  - 百万参数实验主要报告计算成本，未展示完整训练后的精度，且大量块的 FIM 未得到更新，扩展性结论有限。

## 6. 主要结论与发现

- ZO-NP 在全部 5 个主实验任务上均统计显著优于 ZO-I 和 ZO-co：
  - MNIST：0.978 vs 0.961/0.966；
  - FashionMNIST：0.858 vs 0.796/0.814；
  - Equalization：\(R^2=0.993\) vs 0.944/0.944；
  - Copying memory：0.993 vs 0.965/0.985；
  - CIFAR10：0.625 vs 0.595/0.601。
- 在小规模网络上，ZO-NP 也优于 CMA-ES。
- 自然扰动在相同熵下可降低期望 FSD，从而避免条件分布剧烈变化，提高训练稳定性。
- 块坐标设计使方法可处理 CNN、RNN 和 MZI 光学网络；增大块大小 \(N_{\max}\) 可提升性能，但增加内存开销。
- 计算开销方面，ZO-NP 相对基线的每 epoch 时间开销最高约 10%，但内存开销较明显，可通过减小 \(N_{\max}\) 降低。
- 百万参数规模下方法“有一定扩展性，但约百万参数可能是实际限制”；块数过多会导致 FIM 更新覆盖不足，许多块仍保持初始化单位矩阵。

## 7. 优点

- **概念清晰**：将自然梯度思想创造性地迁移到 ZO 扰动采样，提出“自然扰动”并给出与现有方法的统一关系。
- **闭式协方差解**：通过熵最大化加 PSD/FSD 正则，得到 \(\Sigma=(\lambda_P I+\lambda_F F_\theta)^{-1}\)，理论形式简洁。
- **黑箱 FIM 计算**：提出不依赖内部信息的 FIM 估计方式，适配硬件黑箱训练场景。
- **块坐标实用化**：通过参数分块和块对角 FIM，使方法可应用于 CNN、RNN 和光学网络等结构。
- **理论支撑**：给出 ZO 近似梯度与自然梯度之间的误差上界。
- **实验较全面**：多数据集、多任务、多架构，包含统计检验、消融、学习率扫描、CMA-ES 对比和计算开销分析。
- **报告透明**：对时间/内存开销和百万参数限制进行了诚实讨论。

## 8. 不足与局限

- **块对角近似忽略跨块参数相关性**：虽然降低计算复杂度，但可能损失部分自然梯度信息；未来需更强的 FIM 近似。
- **查询与内存成本**：黑箱 Jacobian 计算每块需 \(N_b\) 次查询，块多时 FIM 更新缓慢；内存开销在较大网络下显著。
- **规模限制**：百万参数网络已出现明显限制，距离 LLM 微调等大规模应用仍有距离。
- **真实硬件验证不足**：实验主要在软件模拟的 MZI/光学网络和普通网络上进行，未在真实光学或模拟硬件上验证。
- **超参数依赖**：\(\lambda_F\) 需按任务定制，\(N_{\max}\)、\(T_{ud}\)、\(Q\) 也存在权衡；实际部署需调参。
- **对比范围有限**：主要对比 ZO-I、ZO-co 和 CMA-ES，未系统比较遗传算法、细菌觅食、其他进化策略或更多 ZO 变体。
- **公平性风险**：ZO-NP 的 \(\lambda_F\) 按任务调优，基线虽做了学习率扫描，但整体调参预算是否完全对等未充分说明；CMA-ES 仅小规模对比。
- **理论界较保守**：误差界依赖 \(L\)-光滑假设，且随 \(N/\lambda_P\) 增长，实际紧致性有限。
- **采样分布限制为高斯**：未探索其他分布形式；自然扰动与 NES 的区别虽在附录说明，但未进行实验比较。

（完）
