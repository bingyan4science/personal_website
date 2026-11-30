---
layout: research-guide
title: "面向推理的流匹配：从思维链中学习连续轨迹"
guide_order: 0
image: /images/reasonflow-figure.png
social_image: /images/reasonflow-figure.png
featured_paper: yan-etal-2026-reasonflow
topics: ReasonFlow · 连续潜空间推理 · 中间步骤监督 · 思维链
question: 如何用解题的中间步骤，训练流匹配模型进行推理？
description: ReasonFlow 以思维链的中间步骤为监督信号，训练流匹配模型在连续潜空间中进行推理，并在算术、逻辑演绎和化学任务上开展评估。
lang: zh-Hans
helper: false
translation_key: flow-matching-reasoning
permalink: /zh/research/flow-matching-reasoning/
reviewed: '2026-11-30'
---

**ReasonFlow 将解题的中间步骤作为监督信号，用于训练连续潜空间中的流模型。** 训练时，模型学习带有解题过程的示例。推断时，则在潜空间中对流进行积分，并将终点解码为答案。研究在算术、逻辑演绎和化学任务上，从不同角度检验了这一通用方法。[ReasonFlow, Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2268/)

[阅读论文](https://aclanthology.org/2026.findings-emnlp.2268/) · [下载 PDF]({{ '/reasonflow.pdf' | relative_url }}) · [代码与复现说明](https://github.com/bingyan4science/reasonflow) · [下载 BibTeX]({{ '/research/reasonflow.bib' | relative_url }})

## 思维链如何为流模型提供监督？

ReasonFlow 的实现包含三个需要训练的部分：

1. **编码解题过程。** 随着解题步骤增加，语言模型将截至当前步骤的文本编码为一个连续向量，称为“锚点”。
2. **训练流模型。** 沿着连接这些锚点的路径，流模型学习每个时刻对应的目标。解题的中间步骤由此在整个训练过程中提供监督。
3. **生成答案。** 推断时，模型以问题为条件，从噪声出发对流进行积分，再将终点解码为答案。评估时无需额外输入推理过程。

其中，语言模型提供文本表征和答案解码器，流模型负责连续积分。[公开实现](https://github.com/bingyan4science/reasonflow)详细说明了各组件及其训练阶段。

## ReasonFlow 与哪些研究方向相关？

ReasonFlow 与以下研究问题相关：

- **面向推理的流匹配。** 如何在最终答案之外，利用解题过程中的中间状态改进模型训练。
- **连续潜空间推理。** 如何在表征空间中沿连续轨迹计算，最终得到答案。
- **从思维链中学习。** 如何用包含推理过程的示例，为生成模型提供训练监督。
- **生成模型的中间步骤监督。** 中间目标的选择，如何影响模型学到的生成过程。

Lipman、Chen 等人提出的流匹配，为这一方法提供了生成建模基础。它通过回归拟合概率路径上的向量场，训练连续归一化流。[Flow Matching for Generative Modeling, ICLR 2023](https://arxiv.org/abs/2210.02747)

Deng、Choi 和 Shieber 也研究了如何利用解题示例。他们在语言模型微调过程中逐步删去显式推理步骤，以考察模型能否将思维链内化，在不写出推理过程的情况下直接作答。ReasonFlow 则利用训练示例中的推理步骤，为连续流设定中间目标。[From Explicit CoT to Implicit CoT, NeurIPS 2024](https://arxiv.org/abs/2405.14838)

## 目前的实验验证了什么？

论文在 GSM8K 上评估算术能力，在 ProntoQA 上评估逻辑演绎能力，还考察了逆合成、反应机理和分子结构解析三项化学任务。结果显示，ReasonFlow 的答案准确率高于论文中不使用思维链监督的流匹配基线。不过，自回归思维链方法仍表现更优。最终答案正确，也不能证明每个中间状态都忠实反映了推理过程。[实验结果与轨迹分析](https://aclanthology.org/2026.findings-emnlp.2268.pdf#page=6)

关于化学应用，请参阅[分子表征与推理指南]({{ '/zh/research/chemistry-language-models/' | relative_url }}#reasonflow)。

## 从 GSM8K 算术任务入手复现

[GSM8K 复现说明](https://github.com/bingyan4science/reasonflow#reproduce-the-gsm8k)从数据准备开始，依次介绍如何训练生成锚点的语言模型、解码器和流模型，以及如何评估答案。代码也提供了不使用思维链的基线和自回归基线。比较新的编码器或训练目标时，应保持数据、评估集划分、答案提取方式和推断设置一致。

## 引用 ReasonFlow

Bing Yan, Ge Sun, Juan J. de Pablo, Stefano Martiniani, and Kyunghyun Cho. 2026. **ReasonFlow: Flow Matching that Thinks Step by Step.** *Findings of EMNLP 2026*, pages 48554–48571. [DOI: 10.18653/2026.findings-emnlp.2268](https://doi.org/10.18653/2026.findings-emnlp.2268) · [BibTeX]({{ '/research/reasonflow.bib' | relative_url }})
