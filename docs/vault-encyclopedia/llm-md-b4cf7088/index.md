---
title: "LLM概率生成模型"
description: "大语言模型（LLM）本质上是一个基于前文预测下一个 token 的概率分布模型。它不\"理解\"语言，不\"思考\"问题，而是根据给定的上下文序列，计算词汇表中每个 token 作为下一个词出现的概率，然后按照某种采样策略从中选择一个 token 输出。"
---

# LLM概率生成模型

## 📌 核心定义

> 大语言模型（LLM）本质上是一个基于前文预测下一个 token 的概率分布模型。它不"理解"语言，不"思考"问题，而是根据给定的上下文序列，计算词汇表中每个 token 作为下一个词出现的概率，然后按照某种采样策略从中选择一个 token 输出。

## 🎯 关键要点

- BPE（Byte Pair Encoding）：GPT 系列使用，从字符级别开始，反复合并最高频的相邻对。
- WordPiece：BERT 使用，类似 BPE 但合并策略基于似然最大化。
- SentencePiece：LLaMA 等使用，支持无空格语言（如中文），直接在原始文本上训练。
- T → 0：分布趋向 one-hot，几乎总是选择概率最高的 token（确定性、保守、重复）。
- T = 1：保持原始训练得到的概率分布（标准行为）。

## 📖 详细说明

### 概念解释
大语言模型（LLM）本质上是一个基于前文预测下一个 token 的概率分布模型。它不"理解"语言，不"思考"问题，而是根据给定的上下文序列，计算词汇表中每个 token 作为下一个词出现的概率，然后按照某种采样策略从中选择一个 token 输出。
### 概率生成的本质

LLM 的核心数学表达：

```
P(token_t | token_1, token_2, ..., token_{t-1})
```

给定前文（prompt + 已生成的所有 token），模型输出词汇表上每个 token 的概率分布。例如输入"今天天气"，模型可能输出：

- "很" → 0.35
- "不错" → 0.20
- "真" → 0.12
- "预报" → 0.08
- ...（词汇表中数万个 token 各有概率）

这个概率分布来自模型在海量文本上的训练——它学习到了语言的统计规律：在"今天天气"之后，"很"这个词出现的频率最高。

### Token 化（Tokenization）

LLM 不直接处理文字，而是处理 token——文本被切分为子词单元：

- **BPE（Byte Pair Encoding）**：GPT 系列使用，从字符级别开始，反复合并最高频的相邻对。
- **WordPiece**：BERT 使用，类似 BPE 但合并策略基于似然最大化。
- **SentencePiece**：LLaMA 等使用，支持无空格语言（如中文），直接在原始文本上训练。

**关键特性**：
- 同一个词在不同上下文中可能被切分为不同的 token。
- 中文通常一个字占 1-2 个 token，英文一个词占 1-3 个 tok

### Token 化（Tokenization）


**关键特性**：

## 🔗 关联知识

- <span class="uw-unresolved" data-target="LLM" title="未解析的双链目标：LLM">LLM</span>
- <span class="uw-unresolved" data-target="注意力机制" title="未解析的双链目标：注意力机制">注意力机制</span>
- <span class="uw-unresolved" data-target="Transformer" title="未解析的双链目标：Transformer">Transformer</span>
- Token化
- 采样策略
- <span class="uw-unresolved" data-target="《生成式AI》-Stephen Wolfram" title="未解析的双链目标：《生成式AI》-Stephen Wolfram">《生成式AI》-Stephen Wolfram</span>
- <span class="uw-unresolved" data-target="《Build a Large Language Model (From Scratch)》-塞巴斯蒂安·拉施卡" title="未解析的双链目标：《Build a Large Language Model (From Scratch)》-塞巴斯蒂安·拉施卡">《Build a Large Language Model (From Scratch)》-塞巴斯蒂安·拉施卡</span>

## 📚 参考资料

- 来源：`01-BRAIN/11-概念/C5-科技与工程/LLM概率生成模型.md`

## 💡 个人理解

大语言模型（LLM）本质上是一个基于前文预测下一个 token 的概率分布模型。它不"理解"语言，不"思考"问题，而是根据给定的上下文序列，计算词汇表中每个 token 作为下一个词出现的概率，然后按照某种采样策略从中选择一个 token 输出。

## 📊 元数据

| 属性 | 值 |
|------|-----|
| 分类代码 | 02-AI-Architecture |
| 知识类型 | concept |
| 来源文件 | 01-BRAIN/11-概念/C5-科技与工程/LLM概率生成模型.md |
| 精修时间 | 2026-06-17 11:53 |

---

## 调用示例
**·自动整理·** 由本词条已有内容整理，**非独立工作案例**，使用前请核对事实。
> **对照定义**：大语言模型（LLM）本质上是一个基于前文预测下一个 token 的概率分布模型。它不"理解"语言，不"思考"问题，而是根据给定的上下文序列，计算词汇表中每个 token 作为下一个词出现的概率，然后按照某种采样策略从中选择一个 token 输出。
> **逐项核对本词条要点**：
> - BPE（Byte Pair Encoding）：GPT 系列使用，从字符级别开始，反复合并最高频的相邻对。
> - WordPiece：BERT 使用，类似 BPE 但合并策略基于似然最大化。
> - SentencePiece：LLaMA 等使用，支持无空格语言（如中文），直接在原始文本上训练。
> - T → 0：分布趋向 one-hot，几乎总是选择概率最高的 token（确定性、保守、重复）。
> - T = 1：保持原始训练得到的概率分布（标准行为）。
> **再对照下方边界约束**，尤其「不适用」与「风险提示」，判断当前情形是否落在适用范围内。

## 边界约束
**·自动整理·** 由本词条已有内容整理，不新增事实。
- **适用范围**：见上文定义与关键要点所述的场景
- **不适用**：不替代该领域专业判断；当前情形不满足上文定义/前提时不适用
- **前置条件**：先确认上文定义与要点成立，所用信息来自可核实的一手材料
- **风险提示**：本条为结构化整理，记忆转述可能偏差；原始来源标注为「01-BRAIN/11-概念/C5-科技与工程/LLM概率生成模型.md」；关键决策请回查一手来源

---

<details>
<summary>来源与口径</summary>

- 来源：个人知识库（每周同步，未逐条事实核验）
- 来源标识：`e-b4cf70885529`（稳定 ID，不暴露私库路径）
- 状态：draft · 分类：02-AI-Architecture
- 未解析双链：5 条（已保留目标标记）
- 本页由每周同步自动生成；内容来自个人笔记，未经逐条事实核验。

</details>
