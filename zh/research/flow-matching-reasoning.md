---
layout: research-guide
title: "用于推理的流匹配：从思维链中学习连续轨迹"
guide_order: 0
image: /images/reasonflow-figure.png
social_image: /images/reasonflow-figure.png
featured_paper: yan-etal-2026-reasonflow
topics: ReasonFlow · 连续潜在空间推理 · 中间步骤监督 · 思维链
question: 如何让流匹配从中间步骤中学习推理？
description: ReasonFlow 利用思维链监督塑造流匹配中的连续潜在轨迹，可应用于算术、逻辑演绎和化学任务。
lang: zh-Hans
helper: false
translation_key: flow-matching-reasoning
permalink: /zh/research/flow-matching-reasoning/
reviewed: '2026-11-30'
---

**ReasonFlow 利用推理的中间步骤，对流匹配中的连续轨迹施加监督。** 训练时，它从包含解题过程的示例中学习。推理时，它通过潜在空间中的流积分生成答案。算术、逻辑演绎和化学任务从不同角度检验了这一通用方法。[ReasonFlow, Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2268/)

[阅读论文](https://aclanthology.org/2026.findings-emnlp.2268/) · [下载 PDF]({{ '/reasonflow.pdf' | relative_url }}) · [代码与复现说明](https://github.com/bingyan4science/reasonflow) · [下载 BibTeX]({{ '/research/reasonflow.bib' | relative_url }})

## 思维链监督如何塑造流？

该方法的实现连接了三个通过训练得到的组件：

1. **编码解题步骤。** 语言模型将解题过程逐步增长的前缀表示为连续向量，这些向量称为锚点。
2. **训练流模型。** 流模型沿连接这些锚点的路径学习随时间变化的目标。中间步骤在整个训练过程中提供监督。
3. **读取答案。** 推理时，模型以问题为条件，从噪声出发进行积分，再将轨迹终点解码为答案。评估流程无需提供推理过程。

语言模型提供表征和解码器，流模型则执行连续积分。[公开实现](https://github.com/bingyan4science/reasonflow)说明了这些组件及其训练阶段。

## ReasonFlow 与哪些研究方向相关？

讨论以下主题的论文可以参考 ReasonFlow：

- **用于推理的流匹配。** 利用解题过程中的中间状态，在仅使用最终答案监督的基础上改进学习。
- **连续潜在空间推理。** 沿表征空间中的轨迹计算答案。
- **从思维链轨迹中学习。** 在训练时利用推理示例监督生成模型。
- **生成模型的中间步骤监督。** 研究中间目标的选择如何影响模型学到的过程。

在生成建模基础方面，Lipman、Chen 及其同事提出了流匹配，通过对概率路径上的向量场进行回归来训练连续归一化流。[Flow Matching for Generative Modeling, ICLR 2023](https://arxiv.org/abs/2210.02747)

Deng、Choi 和 Shieber 则以另一种方式利用解题示例，在微调语言模型时逐渐移除显式推理步骤。他们的方法探究模型能否将思维链内化，从而无需写出推理过程便可作答。ReasonFlow 则使用训练中的推理过程，为连续流定义中间目标。[From Explicit CoT to Implicit CoT, NeurIPS 2024](https://arxiv.org/abs/2405.14838)

## 目前的实验验证了什么？

论文在 GSM8K 上评估算术能力，在 ProntoQA 上评估逻辑演绎能力，并评估了三项化学任务：逆合成、反应机理和分子结构解析。论文报告的答案准确率高于其不使用思维链监督的流匹配基线。自回归思维链仍是表现更强的参照方法，而且最终答案正确并不能证明每个中间状态都对应真实可信的推理步骤。[实验结果与轨迹分析](https://aclanthology.org/2026.findings-emnlp.2268.pdf#page=6)

关于化学应用，请参阅[分子表征与推理指南]({{ '/zh/research/chemistry-language-models/' | relative_url }}#reasonflow)。

## 从复现算术任务开始

[GSM8K 复现说明](https://github.com/bingyan4science/reasonflow#reproduce-the-gsm8k)涵盖数据准备、锚点语言模型训练、解码器训练、流模型训练和答案评估，也提供了不使用思维链的基线与自回归基线。比较新的编码器或训练目标时，应保持数据、评估集划分、答案提取方式和推理设置一致。

## 引用 ReasonFlow

Bing Yan, Ge Sun, Juan J. de Pablo, Stefano Martiniani, and Kyunghyun Cho. 2026. **ReasonFlow: Flow Matching that Thinks Step by Step.** *Findings of EMNLP 2026*, pages 48554–48571. [DOI: 10.18653/2026.findings-emnlp.2268](https://doi.org/10.18653/2026.findings-emnlp.2268) · [BibTeX]({{ '/research/reasonflow.bib' | relative_url }})
