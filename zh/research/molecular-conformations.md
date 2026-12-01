---
layout: research-guide
title: 分子构象生成
guide_order: 2
image: /images/eva-flow-figure.svg
topics: EVA-Flow · 蛋白质结合态构象 · 基于能量的采样
question: 分子的三维形状在真空、水、蛋白质口袋和晶体中会如何变化？
description: 了解如何在给定环境下生成分子构象，以及配体对接、基于能量的采样和构象集合的评估方法。
permalink: /zh/research/molecular-conformations/
lang: zh-Hans
helper: false
translation_key: molecular-conformations
reviewed: '2026-12-01'
---

分子绕可旋转键转动，就可能形成不同的三维构象。周围的水分子、蛋白质结合口袋的形状，以及晶体中分子间的相互作用，都会影响分子可能采取的构象。因此，建立模型前需要先明确两个问题：推断时能获得哪些环境信息？希望预测的是分子的内部几何结构、分子相对于受体的位置，还是从指定能量分布中采样得到的构象？[EVA-Flow，问题定义与环境输入](https://arxiv.org/html/2610.36280v1#S3.SS1)

## 各种方法分别预测什么？

- **根据分子图生成构象。** Mansimov、Mahmood、Kang 和 Cho 训练了一个生成式图神经网络，根据原子间的连接关系预测多组三维坐标。Torsional Diffusion 则通过采样柔性键的旋转来生成构象，同时保持局部键几何不变。如果已知分子图，但尚未指定环境，可以从这两篇论文了解构象生成的基本方法。[Mansimov 等，*Scientific Reports*（2019）](https://doi.org/10.1038/s41598-019-56773-5) · [Jing 等，NeurIPS 2022](https://papers.nips.cc/paper_files/paper/2022/hash/994545b2308bbbbc97e3e687ea9e464f-Abstract-Conference.html)
- **在给定环境下生成构象。** EVA-Flow 在不同环境中使用同一个模型，生成经过中心化处理的分子坐标。环境信息作为条件输入：蛋白质结合态使用配体所在的蛋白质口袋，水环境使用溶剂描述符，晶体环境使用描述晶体堆积的晶格参数和空间群。跨环境联合训练带来的提升，在数据较少的三种环境中最为明显。[Yan 等，EVA-Flow，TMLR 2026](https://arxiv.org/abs/2610.36280)
- **预测配体相对于蛋白质的位姿。** 给定蛋白质和配体后，DiffDock 对配体的平移、取向和扭转角进行采样。对于需要定位结合位点、并将配体置于受体坐标系中的预测任务，可以将 DiffDock 作为比较方法。[Corso 等，DiffDock](https://arxiv.org/abs/2210.01776)
- **根据粗粒化坐标生成原子级构象。** 粗粒化模拟用一个三维位置表示一组原子，因此，同一套粗粒化坐标可能对应多种原子级构型。Wang 及其同事以粗粒化结构为条件，对细粒度坐标进行采样，从而描述这种不确定性。这一任务称为反向映射（backmapping）。[Wang 等，ICML 2022](https://proceedings.mlr.press/v162/wang22ag.html)
- **按指定的能量函数采样。** Adjoint Sampling 根据未归一化的目标密度训练扩散采样器。在分子实验中，作者使用神经网络能量模型，对多种分子进行采样，并提供了用于评估这类构象生成方法的代码和基准。[Havens 等，ICML 2025](https://proceedings.mlr.press/v267/havens25a.html) · [代码与基准](https://github.com/facebookresearch/adjoint_sampling)

## 应该如何比较构象集合？

比较构象集合时，需要同时考察两个方向的覆盖率。**召回覆盖率**以参考集合为基准，统计其中有多大比例的构象能在生成集合中找到相近构象，两者的均方根偏差（RMSD）须低于指定阈值。**精确覆盖率**则以生成集合为基准，统计其中有多大比例的构象能在参考集合中找到满足同一阈值的构象。报告结果时，应说明 RMSD 阈值、对齐方法、所用的参考集合，以及每个分子生成的构象数量。候选构象越多，覆盖到参考构象的机会也越大，因此比较时必须考虑采样数量。[EVA-Flow，评估指标](https://arxiv.org/html/2610.36280v1#A4)

EVA-Flow 表 3 的真空环境评估使用 GEOM-DRUGS，每个分子的生成构象数为其参考构象数的两倍。表 2 则在各环境中统一为每个分子生成四个构象。如果关注的是*环境如何改变分子形状*，可以参看附录 G。该分析选取在多种环境中均有数据的分子，比较同一分子在不同环境中的构象。[实验结果与同一分子的对照分析](https://arxiv.org/html/2610.36280v1)

复现时，可按照 EVA-Flow 模型卡列出的命令，分别在四种环境中运行评估。四次运行应使用同一个模型检查点，并记录各次运行的环境配置。使用已发布的模型前，需要通过 Hugging Face 申请访问权限。[EVA-Flow 模型卡与评估说明](https://huggingface.co/facebook/eva-flow)
