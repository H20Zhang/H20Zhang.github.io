---
layout: single
title: "让智能可以累积：将 AI 系统理解为一个持续演化的 Codec"
seo_title: "让智能可以累积：持续演化的 AI Codec | Hao Zhang"
date: 2026-12-03 16:55:00 +0800
permalink: /blog/2026/cumulative-intelligence-codec-zh/
categories:
  - Agent
  - AI
  - Data Systems
lang: zh
translation_url: /blog/2026/cumulative-intelligence-codec/
translation_lang: en
translation_label: English
description: "从编解码与压缩的视角，理解 Model、Skill、Tool 和 Context 如何将过去的智能活动转化为未来可复用的能力。"
tags:
  - AI Agents
  - Context Infrastructure
  - Agent Learning
  - Memory
  - Information Theory
key_points:
  - 简短的需求之所以有效，是因为大量知识已经由人与系统共享。
  - Model、Skill 和 Tool 是可复用经验的不同表示，外部 State 则承担不同职责。
  - 智能的累积不是存储更多经验，而是让经过验证的经验降低未来任务的成本。
  - 经验应该沉淀在哪里，是一个依赖 workload 的系统优化问题。
---

在第一篇文章 [《Context Management 的下一代：维护模型可感知的世界》](/blog/2026/next-gen-agent-zh/) 里，我讨论了如何让模型正确地感知世界。第二篇 [《当智能变得充裕：如何组织人类与 AI Agent 共享的信息世界》](/blog/2026/shared-information-world-ai-agents-zh/) 则将问题扩展到了多个智能体共同读写的世界。

现在我想进一步问：**当智能已经在这个世界里做成了一件事，下一次类似的任务，有多少工作还需要重新做一遍？**

假设一个 Agent 第一次给数据库实现一个新算子。它阅读代码、理解系统约定、探索实现方案、修复 corner case，并验证最终结果。一个月后，另一个 Agent 收到类似任务。理想情况下，它不应该再次发现那些已经被发现的知识。

这就是我理解的 Making Intelligence Cumulative。最近我发现，可以从编解码和压缩的视角来理解这个问题。

## 1. Prompt 是一个短描述，而不是完整的需求规格

“实现一个 Join 算子”只有几个字，却可能对应数千行代码。中间缺少的信息不是凭空产生的。大量信息已经存在于模型、代码库、工具以及人和系统共享的约定之中。

设 $Z$ 为人的需求，$S_t$ 为时刻 $t$ 的外部状态，$M$ 为系统已经积累的可复用能力。Context 构造机制 $Q$ 从状态中获取相关信息：

$$
c = Q(Z,S_t,M), \qquad \hat X = D_M(Z,c).
$$

$D_M$ 表示整个执行过程，包括模型推理和工具调用，而不仅仅是 next-token prediction。在交互式任务中，Context 会在执行过程中不断更新。$X$ 表示期望的结果，$\hat X$ 是实际结果。

这里的类比是 conditional decoding：如果解码器已经拥有相关知识，一个很短的描述就能够指定一个复杂的产物。信息论中的 [带解码端侧信息的信源编码](https://doi.org/10.1109/TIT.1976.1055508) 讨论了相关的通信问题。但普通 Prompt 不是熵编码，人类的意图也未必完整，甚至可能在交互过程中才逐渐形成。一个任务通常存在多个可接受结果，而不是唯一的原始消息。

所以真正的目标不是对某段隐藏的字符串做无损解码，而是**以尽量少的额外人类输入和计算，得到满足需求的产物。**

## 2. 一个持续演化的 Codec 由什么组成？

| 工程组件 | 在 Codec 视角中的角色 | 承载的内容 |
|---|---|---|
| Prompt | 任务描述 $Z$ | 新的意图与约束 |
| 外部世界 / Database | 状态 $S_t$ | 实时事实、私有数据、权威记录 |
| Context / Memory Retrieval | 侧信息获取机制 $Q$ | 在预算下选择任务相关的证据 |
| Model 权重 | 参数化解码能力 | 泛化、隐性规律与判断 |
| Skill | 解释执行的解码器扩展 | 显式流程、约定与启发式 |
| Harness / Tool | 可执行的解码器扩展 | 编排、算法、执行与校验 |
| 推理与探索 | 解码计算 | 规划、计算、试验 |
| Verifier / 人类反馈 | 结果评估 | 失败与成功的证据 |

这些不是互斥的软件组件。Harness 可以同时实现 Context 构造或 Verifier；Tool 可以观测或改变外部状态；Memory 既可以存事实，也可以存成功轨迹和过程性经验。这里区分的是信息的角色。

其中最重要的边界是：**知道怎么做一件事，与知道现在世界是什么样，是两个不同的问题。** 模型可以学会如何计算账户余额，但不能仅靠通用规律推断某个账户此刻的任意余额。这样的信息必须以权威状态为依据。它可以无损压缩，也可以在任务允许时使用近似表示，但不能用一个看起来合理的猜测代替。

## 3. Model、Skill、Tool：三种经验的沉淀方式

假设 Agent 已经探索出了正确实现新算子的方法。

它可以把接口、代码约定和常见错误写成 Skill，快速修改和回滚；可以实现一个代码生成工具或编译器 Pass，把稳定的变换直接变成可执行程序；也可以收集大量经过验证的任务来训练模型，让模型把其中的设计规律泛化到未见过的算子。

它们都是经验的载体，但成本结构不同。

| 表示形式 | 适合的经验 | 主要代价 |
|---|---|---|
| Model | 跨场景复用、隐性规律与自适应判断 | 训练成本、能力干扰、难以审查 |
| Skill | 显式、变化较快、局部适用的流程 | 运行时选择与解释成本 |
| Tool / Harness | 稳定、可形式化的操作与约束 | 工程维护、接口刚性 |

我越来越觉得，**Code 不只是执行知识的方式，也是保存过去推理成果的方式。** SQL 引擎凝结了几十年关于关系查询执行的知识。一个 Agent 使用 SQL 时，不需要每次重新推导 Join 算法、NULL 语义和事务机制。它可以在更接近意图的抽象层工作，把实现委托给可执行的知识。

所以即使模型越来越强，也不意味着所有工具都会消失。一个已知算法可能仍然比反复生成它更便宜、更快、更容易审计和验证。反过来，当一个工具的适用范围过窄时，学到模型中的策略可能有更好的泛化能力。

真正有意思的问题不是智能应该在模型内还是模型外，而是：一份经验应该沉淀在哪里，以及什么时候应该在不同表示之间迁移。

## 4. 两条闭环：执行与学习

<div role="img" aria-label="执行：需求与外部状态进入由 Model、Skill、Tool 组成的解码器，产物经过验证；学习：轨迹与反馈经过归因、抽象、验证，更新模型、技能、工具及 Context Infrastructure。" style="border:1px solid var(--global-divider-color, #888);border-radius:8px;padding:1rem;margin:1.5rem 0;text-align:center;">
  <div style="font-size:.8em;letter-spacing:.06em;font-weight:bold;">ONLINE · 执行</div>
  <div style="margin:.7rem 0;"><strong>Prompt Z</strong> &nbsp; + &nbsp; <strong>State Sₜ → Context c</strong></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:6px;padding:.7rem;margin:.4rem 0;"><strong>可复用解码器 M</strong><br>Model · Skill · Tool / Harness<br><small>推理、搜索与执行</small></div>
  <div>↓</div>
  <div><strong>产物 X̂</strong> → <strong>Verifier / 人类反馈</strong></div>
  <div>↓</div>
  <div style="border-top:1px solid var(--global-divider-color, #888);margin:.8rem 0;padding-top:.7rem;font-size:.8em;letter-spacing:.06em;font-weight:bold;">OFFLINE / CONTINUAL · 学习</div>
  <div>执行轨迹 · 失败 · 已验证的成功 · 新观测</div>
  <div>↓</div>
  <div><strong>归因 → 抽象 → 验证 → 沉淀</strong></div>
  <div>↺ Model · Skill · Tool · Context / State</div>
</div>

执行是用已经掌握的知识解决当前任务；学习是将刚才发生的事情变成未来系统的能力。

期望产物和实际产物之间的偏差，可以广义地理解为残差。对代码来说，它可能是未通过的测试；对检索来说，是遗漏的证据；对人机交互来说，是人的一次纠偏。更一般地，可以定义任务相关的损失函数 $d(X,\hat X)$，或者判断产物是否属于一组可接受结果。任意产物之间并没有天然的减法，Verifier 也只能观测质量的一部分。

失败告诉我们缺了什么，成功告诉我们什么值得复用。即使已经得到正确结果，进一步探索也可能发现更好的方法。三类证据都应该进入学习闭环。

错误的日期可能需要修复 State 或 provenance；反复出现的流程错误可能值得更新 Skill；稳定的不变量可以变成可执行校验器；跨领域的系统性缺陷才可能值得投入模型训练。更新错层，不仅代价高，还可能让系统变差。

## 5. 从 MDL 到智能累积的优化目标

[Minimum Description Length（MDL）](https://arxiv.org/abs/math/0406077) 提供了一个很好的思考起点。在经典的两段式形式里，需要权衡模型本身的描述长度与借助模型描述数据的长度：

$$
L(M) + L(\mathcal E\mid M).
$$

把每一段经验独立存储，意味着系统没有充分提取可复用结构。能够发现有效规律的系统，则可能以更经济的方式描述未来经验。

但对于 Agent 系统，单纯最小化比特数不够。人的注意力、执行时间、训练、验证和维护的代价不同。可以提出一个受 MDL 启发的系统目标：

$$
\begin{aligned}
\min_{M,Q}\quad & C_{\mathrm{build}}(M,Q)
+ C_{\mathrm{maint}}(M,Q)\\
&+ \mathbb E_{\tau\sim P}\sum_{i=1}^{N}
\big[C_{\mathrm{human},i}+C_{\mathrm{context},i}\\
&\qquad+C_{\mathrm{exec},i}+C_{\mathrm{verify},i}
+C_{\mathrm{repair},i}\big]\\
\text{s.t.}\quad & \mathbb E[d(X,\hat X)]\le \epsilon.
\end{aligned}
$$

这里 $P$ 是未来 workload 的分布（期望针对包含 $N$ 个任务的 workload），各项成本需要在同一个时间范围内转换到统一的效用或经济单位，State 获取与维护也需要计入。关键的正确性与安全约束可能需要独立的硬保证。这是一个受 MDL 启发的工程优化目标，而不是信息论定理。

经验的沉淀位置，本质上是一个摊销问题。例如一个 Tool 需要 20 小时开发，每次使用节约 5 分钟，那么忽略维护和质量差异时，需要使用 240 次才能回本。低频、变化快的经验可能更适合留在 Skill；能跨大量任务泛化的规律才可能值得训练进 Model。

此外，描述短和计算少是两个不同的目标。一个很短的程序可能运行很久，Token 数也只是计算成本的一种代理指标。我们真正希望降低的是可靠地实现意图的总成本，而不是孤立地减少 Prompt 长度或推理 Token。

## 6. 如何判断智能真的在累积？

Memory 越来越大，或者 Agent 能不断改写自己的指令，都不意味着系统真的在进化。

我更希望在一系列任务上评估智能累积，将经验采集和未来的 held-out 任务分开。在相近的经验与预算下，对比固定 Model/Harness、原始历史检索、Skill 归纳、Tool 生成、模型学习及其组合。

除了任务质量，还应测量人类澄清与纠偏成本、检索与执行成本、延迟，以及学习产物的构建和维护成本。同时测量新任务上的迁移能力、对陈旧信息的抵抗能力、旧能力是否发生 regression。要隔离环境侧的学习效果，就固定底层模型；要比较模型更新，就把训练算力计入。

核心问题很简单：**在相同的质量下，未来的任务是否因为过去的任务已经做过，而变得更便宜？** 重复完全相同的任务只是起点。更重要的是系统能否在从未见过的任务上节省工作。

这又回到了前两篇文章的信息基础设施：经验需要保留 provenance，能够被不同 Agent 访问，沉淀前需要验证，假设失效后需要撤销。学习也需要能够提供任务、干预和可信反馈的 Environment。否则被累积的可能不是智能，而是错误。

## 7. Making Intelligence Cumulative

这三篇文章分别讨论了同一个问题的三个侧面：感知、协作和累积。

Context Infrastructure 让知识可以被智能使用；Shared Information State 让知识可以跨智能体共享；跨 Model、Skill、Tool 和 Environment 的学习，则让今天智能完成的工作，成为明天智能拥有的能力。

我不认为最终形态会是一个拥有无限 Memory 的模型，也不认为会是一组越来越复杂、但固定不变的 Agent Harness。更值得探索的是一个能够在工作中发现规律、选择合适的表示方式，并让未来的智能真正使用这些规律的系统。

**目标不只是让智能变得充裕，而是让智能做过的工作可以不断累积。**
