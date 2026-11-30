---
layout: research-guide
title: 分子构象生成
guide_order: 2
image: /images/eva-flow-figure.svg
topics: EVA-Flow · 蛋白质结合态构象 · 基于能量的采样
question: 分子的三维形状在真空、水、蛋白质口袋和晶体中会如何变化？
description: 了解考虑环境的构象生成、配体对接、基于能量的采样，以及分子构象基准的比较方法。
permalink: /zh/research/molecular-conformations/
lang: zh-Hans
helper: false
translation_key: molecular-conformations
reviewed: '2026-11-30'
---

一个可旋转键就能让分子具有多种可能的形状。哪些形状会出现，可能取决于邻近的水分子、蛋白质口袋的形状，或晶体中的接触相互作用。建立模型时，需要据此作出两项选择。推断时可以获得哪些环境信息？需要预测的是分子的内部几何结构、分子相对于受体的位置，还是来自指定能量分布的样本？[EVA-Flow，问题定义与环境输入](https://arxiv.org/html/2610.36280v1#S3.SS1)

## 各种方法分别预测什么？

- **根据分子图生成构象。** Mansimov、Mahmood、Kang 和 Cho 训练了一个生成式图神经网络，根据分子的连接关系预测多组三维原子坐标。Torsional Diffusion 以不同的方式处理同一任务。它对柔性键的旋转进行采样，同时保持局部键几何结构不变。当分子图已知、环境尚未指定时，可以从这两篇论文入手。[Mansimov 等，*Scientific Reports*（2019）](https://doi.org/10.1038/s41598-019-56773-5) · [Jing 等，NeurIPS 2022](https://papers.nips.cc/paper_files/paper/2022/hash/994545b2308bbbbc97e3e687ea9e464f-Abstract-Conference.html)
- **在已知环境中生成构象。** EVA-Flow 使用一个共享模型生成中心化的分子坐标。它的条件输入包括结合态配体所在的蛋白质口袋、水环境的溶剂描述符，以及用于描述晶体堆积的晶格参数和空间群。跨环境训练带来的最大提升出现在数据较少的三种环境中。[Yan 等，EVA-Flow，TMLR 2026](https://arxiv.org/abs/2610.36280)
- **预测配体相对于蛋白质的位姿。** 给定蛋白质和配体，DiffDock 对配体的平移、取向和扭转角进行采样。如果预测任务要求定位结合位点，并将分子放置在受体的坐标系中，DiffDock 就是一个相关的比较对象。[Corso 等，DiffDock](https://arxiv.org/abs/2210.01776)
- **根据粗粒化坐标生成原子级构象。** 粗粒化模拟为每组原子提供一个三维位置。多种原子级构型都可能对应同一组位置。Wang 及其同事通过以粗粒化结构为条件采样细粒度坐标，对这种不确定性进行建模。这项任务称为反向映射（backmapping）。[Wang 等，ICML 2022](https://proceedings.mlr.press/v162/wang22ag.html)
- **从指定的能量函数中采样。** Adjoint Sampling 使用未归一化的目标密度训练扩散采样器。其分子实验在多种分子上使用神经网络能量模型。作者提供了代码和基准，用于测试基于能量的构象生成。[Havens 等，ICML 2025](https://proceedings.mlr.press/v267/havens25a.html) · [代码与基准](https://github.com/facebookresearch/adjoint_sampling)

## 应该如何比较构象集合？

需要从两个方向统计覆盖率。**召回覆盖率**衡量参考构象中有多大比例能在生成集合中找到邻近构象，两者的均方根偏差（RMSD）须低于指定阈值。**精确覆盖率**则反过来，检查生成构象中有多大比例能找到邻近的参考构象。报告结果时，应说明阈值、对齐方法、参考集合，以及每个分子生成的构象数量。采样更多候选构象，会让一种方法有更多机会恢复参考形状。[EVA-Flow，评估指标](https://arxiv.org/html/2610.36280v1#A4)

在真空环境的比较中，EVA-Flow 的表 3 使用 GEOM-DRUGS，并为每个分子生成参考构象数量两倍的构象。表 2 在各环境中均为每个分子生成四个构象。对于*形状如何变化*这一问题，附录 G 跟踪出现在多个环境中的同一批分子，从而保持分子身份不变。[实验结果与同一分子的对照分析](https://arxiv.org/html/2610.36280v1)

如需复现比较，EVA-Flow 模型卡为每种环境列出了对应的评估命令。四次运行应使用同一个模型检查点，并记录所用的环境配置。获取发布的模型需要通过 Hugging Face 提交申请。[EVA-Flow 模型卡与评估说明](https://huggingface.co/facebook/eva-flow)
