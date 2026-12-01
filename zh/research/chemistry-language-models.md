---
layout: research-guide
title: 化学中的分子表示与潜空间推理
guide_order: 1
image: /images/consistency.png
topics: SMILES 与 IUPAC 一致性 · 思维链监督 · 流匹配
question: 分子的表示方式和推理步骤如何影响化学预测？
description: 探讨 SMILES 与 IUPAC 两种表示下预测结果的一致性，以及 ReasonFlow 如何利用思维链监督，在潜空间中通过流匹配学习由光谱推断分子结构。
permalink: /zh/research/chemistry-language-models/
lang: zh-Hans
helper: false
translation_key: chemistry-language-models
reviewed: '2026-12-01'
---

根据光谱鉴定分子时，化学家往往先识别若干子结构，再确定完整结构并写出 SMILES 字符串。训练模型解析光谱时，也可以将这些中间的子结构判断作为监督信号。而对于结构已知的分子，还需要考察表示方式的影响：将同一分子分别写成 SMILES 字符串和 IUPAC 名称，模型的预测是否一致？

<span id="when-does-step-by-step-reasoning-help"></span>

## 流匹配如何从思维链中学习？ {#reasonflow}

流匹配在算术、逻辑和化学推理中的共同思路，见[面向推理的流匹配：从思维链中学习连续轨迹]({{ '/zh/research/flow-matching-reasoning/' | relative_url }})。以下以分子结构解析为例，介绍它在化学任务中的应用。

ReasonFlow 利用包含推理步骤的解答训练连续生成模型。训练时，每加入一个解题步骤，语言模型就将截至该步骤的全部解答文本编码为一个向量。这些向量构成连续轨迹上的锚点，流模型据此学习如何沿轨迹推进。推断时，模型只以问题为条件，从噪声出发，按照学到的流到达轨迹终点，再解码得到答案。这样便可将训练阶段的思维链监督用于潜空间推理，推断时无需提供推理过程。[Yan 等，*ReasonFlow: Flow Matching that Thinks Step by Step*，Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2268/)

**MolPuzzle** 要求模型根据光谱推断分子结构，训练数据中的推理过程包含对子结构的指认。在论文报告的单一随机种子实验中，ReasonFlow 对 19.5% 的测试样本生成了与参考答案一致的 SMILES。仅用问题和最终答案训练的流模型达到 14.0%，训练时要求输出推理步骤的语言模型则达到 24.6%。这些分数衡量最终结构的预测结果。若要进一步评价化学解释的质量，还需要核查推理过程中对子结构的指认。论文也评估了逆合成、反应机理、算术和逻辑推导任务。[ReasonFlow，表 1](https://aclanthology.org/2026.findings-emnlp.2268.pdf#page=6) · [代码与 GSM8K 复现说明](https://github.com/bingyan4science/reasonflow)

推理步骤也可以用于其他训练或推断方式。**StructChem** 通过提示引导语言模型选择公式、完成计算，并检查定量化学问题的答案。Deng、Choi 和 Shieber 提出的**隐式思维链推理**则在微调过程中，逐步删去训练样本中显式写出的推理步骤。他们通过算术实验检验：当这些步骤被移除后，模型能否仍然给出最终答案。[Ouyang 等，StructChem，ICML 2024](https://proceedings.mlr.press/v235/ouyang24a.html) · [Deng 等，NeurIPS 2024](https://arxiv.org/abs/2405.14838)

## 换用 SMILES 或 IUPAC 名称，预测结果是否一致？ {#which-evidence-answers-your-question}

对同一反应预测两次产物，一次用 SMILES 字符串表示反应物，另一次改用 IUPAC 名称。两次预测可能不同，也可能一致。但预测一致时，既可能同时得到正确产物，也可能同时得到同一个错误产物。因此，需要同时报告一致性和准确率，才能区分这些情况。[Yan、Chen 和 Cho，*Digital Discovery*（2025）](https://doi.org/10.1039/D5DD00176E)

- **同一分子换一种表示，预测会改变吗？** Yan、Chen 和 Cho 将同一分子的 SMILES 与 IUPAC 名称配对，用于反应预测和性质预测实验。在微调中加入一致性正则项后，两种输入下的预测更加一致，但准确率并未提高。[论文与结果](https://pubs.rsc.org/en/content/articlehtml/2025/dd/d5dd00176e)
- **模型能否处理同一反应物的不同 SMILES 表示？** 在 Graph2SMILES 中，Tu 和 Coley 用分子图编码反应物，再将预测的产物解码为 SMILES 序列。图编码器的输出不随原子编号顺序改变。这一方法可作为基线，用来考察文本模型为何会对同一分子的两个有效 SMILES 字符串给出不同预测。[Tu 和 Coley，*Journal of Chemical Information and Modeling*（2022）](https://doi.org/10.1021/acs.jcim.2c00321)
- **模型能从反应方程式中学到哪些分子信息？** MolR 学习分子嵌入时，让反应物的向量之和尽量接近产物的向量之和。对于未参与训练的反应，Wang 及其同事根据给定的反应物，利用上述向量距离对候选产物排序。他们还通过分子性质预测任务评估了所学表示。[Wang 等，ICLR 2022](https://openreview.net/forum?id=6sh3pIzKS-)

## 复现成对输入测试

公开数据集为正向反应预测、逆合成和性质预测提供了配对的 SMILES 与 IUPAC 样本。复现时，可以先使用正向反应预测的测试集。对每一对输入，保持模型、指令和解码设置一致，先检查两次预测是否对应同一种化学产物，再分别对照参考答案评分。代码仓库提供了评估脚本和一致性计算方法。[Zenodo 上的成对数据](https://doi.org/10.5281/zenodo.14430369) · [代码与评估说明](https://github.com/bingyan4science/consistency)
