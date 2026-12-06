<div class="dpr-home-notice-card dpr-home-panel">
  <div class="dpr-home-notice-header dpr-home-panel-header">
    <h3 class="dpr-home-notice-title">公告与更新</h3>
    <a class="dpr-home-notice-tutorial" href="#/tutorial/README">使用教程 <span aria-hidden="true">›</span></a>
  </div>
  <div class="dpr-home-notice-entry">
    <time class="dpr-home-notice-date" datetime="2026-12-05">12.05</time>
    <div>
      <strong class="dpr-home-notice-entry-title">支持自定义起止日期检索</strong>
      <span class="dpr-home-notice-entry-summary">网页与 GitHub Actions 均可设置起止日期，保留最近 N 天入口。日期按 UTC 计算并包含起止当天，最多365天；超过30天沿用 arXiv 专题回溯。</span>
    </div>
  </div>
  <div class="dpr-home-notice-entry">
    <time class="dpr-home-notice-date" datetime="2026-07-19">07.19</time>
    <div>
      <strong class="dpr-home-notice-entry-title">首页新增社区统计</strong>
      <span class="dpr-home-notice-entry-summary">现在可以看到今天看论文的人数和项目加入人数。</span>
    </div>
  </div>
  <div class="dpr-home-site-stats" data-dpr-site-stats hidden aria-live="polite">
    <span>今天有 <strong class="dpr-home-site-stat-value" data-dpr-daily-readers>--</strong> 人在看论文</span>
    <span class="dpr-home-site-stat-separator" aria-hidden="true">·</span>
    <span>已有 <strong class="dpr-home-site-stat-value" data-dpr-fork-count>--</strong> 人加入 Daily Paper Reader</span>
  </div>
</div>

## 每次日报
- 最新运行日期：2026-11-06 ~ 2026-12-05
- 运行时间：2026-12-05 19:01:52 UTC
- 运行状态：成功
- 本次总论文数：8
- 精读区：6
- 速读区：2

### 今日简报（AI）
本期日报精读6篇、速读2篇，共筛出8篇聚焦零阶优化与大模型微调的前沿工作；其中《Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization》以满分10.0领跑，《Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning》以9.0分紧随其后。最值得关注的方向是稀疏扰动与固定秩流形上的零阶优化，即用更少计算量换取高效微调。普通读者可先读这两篇精读论文，再速览8.0分的AutoClip-DPZO，了解隐私裁剪的实用选择。
- 详情：[/20261106-20261205/README](/20261106-20261205/README)

### 精读区论文标签
1. [Wanda-Guided Sparse Perturbations for Efficient Zeroth-Order Optimization](/20261106-20261205/2611.16317v1-wanda-guided-sparse-perturbations-for-efficient-zeroth-order-optimization)  
   标签：评分：10.0/10、query:zeroth-order
   evidence：基于 MeZO 构造任务相关稀疏扰动掩码的零阶大模型微调
2. [Zeroth-Order Riemannian Optimization on Fixed-Rank Manifolds for LLM Fine-Tuning](/20261106-20261205/2611.10792v1-zeroth-order-riemannian-optimization-on-fixed-rank-manifolds-for-llm-fine-tuning)  
   标签：评分：9.0/10、query:zeroth-order
   evidence：面向大语言模型微调的固定秩流形零阶优化，使用低秩约束的梯度估计
3. [Contrastive Activation-Guided Zeroth-Order Preference Optimisation for Memory-Efficient LLM Alignment](/20261106-20261205/2611.20635v1-contrastive-activation-guided-zeroth-order-preference-optimisation-for-memory-efficient-llm-alignment)  
   标签：评分：9.0/10、query:zeroth-order
   evidence：无需反向传播的零阶偏好优化，采用低秩激活引导子空间扰动
4. [PAMS: Preconditioned Activation-Metric Subspace for Zeroth-Order LLM Fine-tuning](/20261106-20261205/2611.28476v1-pams-preconditioned-activation-metric-subspace-for-zeroth-order-llm-fine-tuning)  
   标签：评分：9.0/10、query:zeroth-order
   evidence：零阶大模型微调，基于低秩激活子空间扰动，无需梯度
5. [Understanding Clipping In Zeroth-Order Optimization](/20261106-20261205/2611.33062v1-understanding-clipping-in-zeroth-order-optimization)  
   标签：评分：9.0/10、query:zeroth-order
   evidence：面向大语言模型微调的零阶两点梯度估计，无需反向传播，并系统研究逐样本裁剪
6. [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](/20261106-20261205/2612.03361v1-stabilizing-zeroth-order-fine-tuning-of-mixture-of-experts-via-one-sided-estimation-and-expert-replay)  
   标签：评分：9.0/10、query:zeroth-order
   evidence：面向MoE的零阶微调，仅用前向损失查询、单侧估计与专家重放

### 速读区论文标签
1. [AutoClip-DPZO: Practical Private Clipping Selection for Differentially Private Zeroth-Order LLM Fine-Tuning](/20261106-20261205/2611.30352v1-autoclip-dpzo-practical-private-clipping-selection-for-differentially-private-zeroth-order-llm-fine-tuning)  
   标签：评分：8.0/10、query:zeroth-order
   evidence：差分隐私零阶大模型微调及裁剪阈值自动选择
2. [Efficient LLM Adaptation with Forward-Only Passes](/20261106-20261205/2611.10610v1-efficient-llm-adaptation-with-forward-only-passes)  
   标签：评分：6.0/10、query:zeroth-order
   evidence：仅前向传播的LLM适配


<div class="dpr-home-promo-card dpr-home-panel">
  <div class="dpr-home-panel-header">
    <h3 class="dpr-home-promo-title">社区与支持</h3>
  </div>
  <p class="dpr-home-promo-copy">欢迎通过 Star、Fork、Issue 或 PR 一起完善 Daily Paper Reader。</p>
  <div class="dpr-home-promo-meta">
    <span>QQ群 <strong>583867967</strong></span>
    <span class="dpr-home-promo-separator" aria-hidden="true">·</span>
    <span>已有 <strong>1,491</strong> 人参与交流</span>
  </div>
</div>
