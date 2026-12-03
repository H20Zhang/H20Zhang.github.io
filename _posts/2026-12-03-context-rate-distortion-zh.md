---
layout: single
title: "Context 是一个率失真问题：为智能构造侧信息"
seo_title: "Context 的率失真视角 | Hao Zhang"
date: 2026-12-03 17:01:00 +0800
permalink: /blog/2026/context-rate-distortion-zh/
categories:
  - Agent
  - AI
  - Data Systems
lang: zh
translation_url: /blog/2026/context-rate-distortion/
translation_lang: en
translation_label: English
description: "从率失真视角统一理解索引、检索、压缩与隔离，以及有限智能如何低成本地感知外部世界。"
tags:
  - Context Infrastructure
  - Information Theory
  - Agent Memory
  - Retrieval
  - Data Systems
key_points:
  - Context 是外部状态面向任务的表示，而不是世界的缩小版。
  - 索引、检索、压缩与隔离分别解决侧信息路径上的不同成本问题。
  - 信息价值取决于任务、解码器以及获取和使用信息的代价。
  - 系统需要学习 Context 构造策略，同时保留可靠的物理机制和权威状态。
---

在[上一篇文章](/blog/2026/cumulative-intelligence-codec-zh/)中，我把 AI 系统理解成一个持续演化的 Codec：人提供对任务的简短描述，Model、Skill、Tool 与外部信息共同将它展开为现实产物。

这篇文章，我想把这个 Codec 的一个局部放大：外部世界与模型之间的边界。

外部世界可以非常大，模型却只有有限的 Context Window、有限的计算预算，以及并不完美的信息利用能力。什么信息应该通过这条边界？

我越来越觉得，与其只把它理解成 Retrieval，不如把它理解为一个**任务条件下的率失真问题（Task-conditioned Rate-Distortion Problem）**。

## 1. Context 是世界面向任务的一种表示

设 $S_t$ 为当前可访问的外部状态，$Z$ 为任务描述，$M$ 为系统已有的解码能力（Model、Skill 和 Tool），$X$ 为期望产物。Context 系统构造表示 $c$：

$$
c=Q(Z,S_t,M),\qquad \hat X=D_M(Z,c).
$$

Context 系统不需要还原整个外部世界，只需要保留解码器得到可接受产物所需的信息。即使访问同一个数据库，对 Query Optimizer Debug 有价值的表示，也可能完全不适合财务报表核对任务。

这与 [Information Bottleneck](https://arxiv.org/abs/physics/0004057) 的思想相关：在表示的紧凑程度和它保留的目标相关信息之间进行权衡。在一个给定解码器身份 $M$ 的理想化设定中，可以写出条件化的目标：

$$
\min_Q\ I(S_t;c\mid Z,M)-\beta I(X;c\mid Z,M).
$$

第一项描述表示保留了多少外部状态的信息，第二项描述它保留了多少期望产物相关的信息。这需要定义任务、状态与产物的联合分布，而且 Context 只能从可访问的观测产生，不能直接使用未知答案。

这个问题与[率失真理论](https://doi.org/10.1109/TIT.1976.1055508)有关，但现实中的 Context Pipeline 并不是严格的 Wyner–Ziv Codec。Token 不等于 Shannon Bit，模型不是最优解码器，任务损失也不一定是重构损失。

对于实际 Agent，我更愿意优化下面这样的目标：

$$
\begin{aligned}
\min_{Q,D_M}\quad &\mathbb E[d(X,\hat X)]\\
&+\lambda\mathbb E[\ell(c)]\\
&+\mu\mathbb E[C_{\mathrm{access}}+C_{\mathrm{compute}}]\\
\text{s.t.}\quad &\ell(c)\le B.
\end{aligned}
$$

其中 $\ell(c)$ 是表示占用的 Token 数，$B$ 是为其他输入和输出预留空间后的 Context Budget，$d$ 是任务损失。获取与计算成本还包括工具调用、Subagent 和后续推理。索引构建与维护需要在整个 workload 上额外摊销。对于多步 Agent，每个活跃 Context 都受到窗口约束，而成本则沿整个轨迹累积。

权限校验、精确的财务不变量等要求，应当作为硬约束，而不是为了节省 Token 就可以牺牲的目标。

## 2. 侧信息路径上的四种操作

<div role="img" aria-label="外部状态通过索引、检索、表示构造进入有限模型上下文。隔离的 Subagent 可以探索更多信息并返回简洁、有来源的证据。任务反馈持续改善访问结构与策略。" style="border:1px solid var(--global-divider-color, #888);border-radius:8px;padding:1rem;margin:1.5rem 0;text-align:center;">
  <div><strong>外部状态 Sₜ</strong><br><small>文档 · 数据库 · 代码 · Memory</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>1 · 索引与组织</strong><br><small>物理访问路径与派生结构</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>2 · 检索与选择</strong><br><small>任务条件下的证据获取</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>3 · 压缩与冲突消解</strong><br><small>保留证据、约束与不确定性</small></div>
  <div>↓</div>
  <div style="border:1px dashed var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>4 · 隔离与委托</strong><br><small>分离工作 Context，返回结果及证据</small></div>
  <div>↓</div>
  <div><strong>有限 Context c → Decoder M → 产物 X̂</strong></div>
  <div style="border-top:1px solid var(--global-divider-color, #888);margin-top:.8rem;padding-top:.7rem;"><small>任务 Z 影响每种操作 · 验证与轨迹反馈改善未来的系统</small></div>
</div>

四种操作不一定线性执行，可以交错、重复或跳过。隔离尤其是一种贯穿整个系统的机制，而不一定是最后一步。

| 操作 | 系统角色 | 主要价值 |
|---|---|---|
| 索引与组织 | 预计算的访问路径与表示结构 | 降低定位证据的成本 |
| 检索与重排 | 任务条件下的信息选择 | 在预算内获取有价值的证据 |
| 压缩与冲突消解 | 任务相关的表示构造 | 保留关键语义与状态约束 |
| 隔离与委托 | 分区计算与通信 | 控制干扰和工作集大小 |

### 索引：提前完成未来任务不应该重复做的工作

倒排索引、向量索引、Schema Graph 和实体时间图，改变的是信息被访问的方式。在量化等特定场景中，索引可以使用 Codebook，但普通索引首先是一种访问结构，而不是压缩码。它甚至可能增加存储量。

B-tree 在一定假设下支持对数级查找，倒排索引的代价取决于 Posting List 和查询结构，ANN 则存在与 workload 相关的 Recall 与代价权衡。不存在所有索引都能将线性扫描变成对数查询的结论。

真正重要的是摊销：提前支付一次信息组织的成本，让未来的 Agent 不必反复扫描、推断 Schema 关系或重新发现实体别名。这是数据库系统能够直接贡献给智能累积的地方。

### 检索：选择能够改变任务结果的证据

理想化的互信息 $I(X;c\mid Z,M)$ 衡量 Context 消除了多少期望产物的不确定性。但对于一个能力有限的模型，最大化这个量并不等价于最大化任务效用。

信息的价值在于它能否改变决策、支持验证或者使行动成为可能。一个失败的测试可能比一百份语义相似的文档更重要。两条证据单独看都没有价值，放在一起却可能决定结论。所以检索不仅要考虑单条结果的相关性，还要考虑在已经获取的证据之上的边际价值，以及不同证据之间的互补性。

### 压缩：去掉冗余，而不破坏未来的选择

Compaction、摘要与裁剪能够减小工作 Context。但它们需要保留任务相关的约束、例外、provenance 和尚未解决的冲突。

“上周喜欢吃辣”和“昨天开始忌口”可能在不同的适用范围内都是真的。系统应当区分已经失效的事实与暂时性的例外，而不是简单地让更新的文本覆盖旧文本。

更可靠的架构是保留权威记录，再构造可重建、可展开的任务相关视图。摘要不应该静默升级为新的事实源。这正是[第二篇文章](/blog/2026/shared-information-world-ai-agents-zh/)讨论的 Shared Information State 问题。

### 隔离：让系统进行更多计算，而不污染主 Context

一个 Subagent 可以检查五十个文件，然后返回简短的诊断结论。主 Agent 不需要它每一次失败的查询或中间假设，而是需要结论、证据位置、不确定性以及影响决策的例外。

这更接近工作集分区和计算之间的通信接口，而不是物理信道的去噪。隔离可以降低主 Context 的成本，也可能增加总计算量，并在子任务返回时造成信息损失。因此，系统需要在必要时能够访问底层执行轨迹。

## 3. 信息的价值取决于任务，也取决于解码器

假设一个 Agent 在修改数据库 Join 算子。ANN 检索返回了相似算子的描述，Schema 或 Dependency Graph 找出了精确的调用位置，但此时最有价值的下一次观测，可能是一个能够揭示 NULL Key 语义的测试。

单纯的相关性指标无法完整描述这件事。设 $L_M(c)$ 是有限能力的解码器在 Context $c$ 下的期望任务损失。获取额外观测 $e$ 的价值可以定义为：

$$
V(e\mid c,Z,M)
=L_M(c)-\mathbb E_e[L_M(c\oplus e)].
$$

期望针对某个候选获取动作可能产生的观测，任务与已有证据固定；公式中省略了动作本身及其成本。当预期收益超过信息获取、Context 占用与后续计算的代价时，Agent 才值得执行该动作，同时还必须满足必要的验证要求。对于具有互补性的证据，需要联合考虑一组或一串获取动作。

这里有一个重要区别：在理想的贝叶斯决策中，免费信息不会让结果变差，因为决策者可以选择忽略它。但现实模型不一定能够忽略无关信息。额外文档可能引入干扰、冲突和误导性的捷径。因此，更多信息即使增加了可用信息量，也可能让实际任务损失变大。

Context 系统应该优化的是**实际解码器能够利用的信息价值**，而不是脱离解码器定义某种信噪比。

## 4. 学习使用策略，保留可靠机制

这个视角也提供了另一种划分 Model 和 Tool 边界的方法。

外部状态访问、索引、版本管理、权限控制、Context 隔离、Token 预算和确定性校验等物理机制，应当可靠且可独立验证。它们承载了未来任务不需要反复发现的知识。

但是，面对一个任务，究竟使用哪种索引、执行什么查询、如何组合信息源、什么时候压缩、什么时候委托 Subagent、什么时候停止，这些都是 Context 构造策略。它们可以由 Agent 自主探索、沉淀成 Skill、编译成稳定的 Workflow，也可以进一步训练进 Model 权重。策略中可以有确定性的部分，物理机制中也可以有学习型组件，这不是永久固定的边界。

这和数据库中的 Query Optimization 很像：物理算子实现机制，优化器选择执行计划。Agent 的 Context 系统面对的是更广义的优化问题，因为需要什么信息、接下来需要进行什么计算，往往在任务开始时都还不知道。

我认为高价值的研究方向是闭合这个循环：**让任务反馈同时改进信息访问结构和使用这些结构的策略。** 重复的检索失败可能暴露缺失的索引或 Schema 关系，而不是 Planner 太弱。重复的成功可能揭示值得物化的证据组合。通过经过验证的 Context 构造轨迹训练 Model，则可能让模型学会直接使用这些结构，而不需要每次进行昂贵探索。

## 5. 如何评估一个 Context 系统？

最自然的实验是在固定 workload 和 Decoder 的前提下，测量质量与总成本的 Pareto Frontier，再在不同能力的 Decoder 上重复实验。

对比 Full Context 或 Scan-based 方法、传统 Top-k Retrieval、Agentic Search、任务相关的压缩以及上下文隔离，并加入它们的自适应组合。同时区分冷启动代价与系统积累经验之后的摊销代价。

主指标应当是固定总预算下的端到端任务成功率，或者固定质量目标下的总成本。辅助指标包括证据充分性、Context 长度、搜索和推理 Token、Tool Call、延迟、索引构建与更新代价，以及人类纠偏。需要在 held-out 任务和变化的 State 上进行评估，尤其是关键证据稀有、分散或者彼此冲突的场景。

检索指标的改善，最终要落实到任务结果或成本的改善。更多的 Context，只有在 Decoder 能够有效利用它时才有意义。

这将第一篇文章中的模型可感知世界，与第三篇文章中的持续演化 Codec 连接起来。Context 系统不只是一条向智能输送知识的信道。它主动决定什么知识，以什么表示、什么成本，被哪一个解码器使用。

**目标不是让模型装下更多的世界，而是让相关的世界更容易被感知，从而让对世界的推理更便宜。**
