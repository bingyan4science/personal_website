---
layout: research-guide
title: 化学中的分子表示与潜在空间推理
guide_order: 1
image: /images/consistency.png
topics: SMILES 与 IUPAC 一致性 · 思维链监督 · 流匹配
question: 分子的表示方式和推理步骤如何影响化学预测？
description: 了解 SMILES 与 IUPAC 表示的一致性，以及 ReasonFlow 如何在潜在空间流匹配中使用思维链监督，根据光谱预测分子结构。
permalink: /zh/research/chemistry-language-models/
lang: zh-Hans
helper: false
translation_key: chemistry-language-models
reviewed: '2026-11-30'
---

化学家根据光谱鉴定分子时，可能会先识别出几个子结构，再写出最终的 SMILES 字符串。这些中间的子结构指认可以作为训练目标，帮助模型学习解析光谱。确定分子之后，其表示方式又引出了另一个问题。同一个分子分别以 SMILES 字符串和 IUPAC 名称作为输入时，模型会作出相同的预测吗？

<span id="when-does-step-by-step-reasoning-help"></span>

## 流匹配如何从思维链中学习？ {#reasonflow}

如需了解适用于算术、逻辑和化学的一般方法，可以先阅读[用于推理的流匹配：从思维链学习连续轨迹]({{ '/zh/research/flow-matching-reasoning/' | relative_url }})。这里的例子聚焦于分子结构解析。

ReasonFlow 使用包含解题步骤的解答来训练连续生成模型。语言模型将每个解答中逐渐增长的前缀编码为向量。这些向量充当路径上的锚点，流模型学习沿着这条路径演化。推断时，模型仅以问题为条件，从噪声出发，沿着学到的流演化，并在终点解码答案。当推理过程只在训练期间可用时，这提供了一种利用思维链监督进行潜在空间推理的方法。[Yan 等，*ReasonFlow: Flow Matching that Thinks Step by Step*，Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2268/)

在 **MolPuzzle** 上，任务是根据光谱推断分子结构，训练中的推理过程包含对子结构的指认。在论文报告的单一随机种子比较中，ReasonFlow 在 19.5% 的测试样本上恢复了参考 SMILES。仅使用问题和最终答案训练的流模型达到 14.0%，而经过训练以生成推理步骤的语言模型达到 24.6%。这些分数衡量的是最终结构。若要评估化学解释本身，还需要检查对子结构的指认。论文还评估了逆合成、反应机理、算术和逻辑推导任务。[ReasonFlow，表 1](https://aclanthology.org/2026.findings-emnlp.2268.pdf#page=6) · [代码与 GSM8K 复现说明](https://github.com/bingyan4science/reasonflow)

两种相关方法展示了解题步骤的不同用途。**StructChem** 通过提示让语言模型选择公式、执行计算，并检查定量化学问题的答案。在**隐式思维链推理**中，Deng、Choi 和 Shieber 对语言模型进行微调，同时逐步移除训练样本中写出的推理步骤。他们的算术实验检验了移除这些步骤后，模型是否仍能给出最终答案。[Ouyang 等，StructChem，ICML 2024](https://proceedings.mlr.press/v235/ouyang24a.html) · [Deng 等，NeurIPS 2024](https://arxiv.org/abs/2405.14838)

## 对于 SMILES 和 IUPAC 名称，模型会给出相同的答案吗？ {#which-evidence-answers-your-question}

设想对同一个反应的产物进行两次预测，第一次用 SMILES 字符串表示反应物，第二次用 IUPAC 名称。两次预测可能不同，也可能都得到正确产物，或者都得到同一个错误产物。同时报告一致性和准确率，可以区分这些情况。[Yan、Chen 和 Cho，*Digital Discovery*（2025）](https://doi.org/10.1039/D5DD00176E)

- **同一个分子的预测是否会改变？** Yan、Chen 和 Cho 将 SMILES 与 IUPAC 输入配对，用于反应预测和性质预测。在他们的微调实验中，一致性正则项提高了预测的一致性，但没有提高准确率。[论文与结果](https://pubs.rsc.org/en/content/articlehtml/2025/dd/d5dd00176e)
- **模型能否处理同一反应物的不同 SMILES 表示？** 在 Graph2SMILES 中，Tu 和 Coley 将反应物编码为分子图，并将预测产物解码为 SMILES 序列。图编码器对原子排序具有不变性。这提供了一个基线，用于研究为什么同一输入分子的两个有效 SMILES 字符串会让文本模型产生不同的预测。[Tu 和 Coley，*Journal of Chemical Information and Modeling*（2022）](https://doi.org/10.1021/acs.jcim.2c00321)
- **模型能从反应方程式中学到哪些分子信息？** MolR 通过让反应物向量之和接近产物向量之和来学习分子嵌入。给定留出反应中的反应物，Wang 及其同事使用这一距离对候选产物进行排序。他们还在分子性质预测任务上评估了学到的表示。[Wang 等，ICLR 2022](https://openreview.net/forum?id=6sh3pIzKS-)

## 复现成对输入测试

公开数据集包含用于正向反应预测、逆合成和性质预测的成对 SMILES 与 IUPAC 样本。可以从正向反应预测的测试集开始。对每一对输入，保持模型、指令和解码设置不变。检查两次预测是否指向同一种化学产物，然后分别对照参考答案进行评分。代码仓库包含评估脚本和一致性计算。[Zenodo 上的成对数据](https://doi.org/10.5281/zenodo.14430369) · [代码与评估说明](https://github.com/bingyan4science/consistency)
