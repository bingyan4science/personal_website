---
layout: research-guide
title: 从动力学数据推断催化机理
guide_order: 4
image: /images/Joule2017.jpg
topics: SPARK 研究项目 · 塔菲尔分析与热催化 CO 氧化 · 用 CatScore 预测催化剂选择性
question: 如何区分能够拟合同一组动力学数据的催化机理？
description: 了解正在开展的 SPARK 项目，以及如何利用循环伏安、塔菲尔数据和热催化 CO 氧化速率区分相互竞争的催化机理。
lang: zh-Hans
helper: false
translation_key: catalysis-mechanisms
permalink: /zh/research/catalysis-mechanisms/
reviewed: '2026-11-30'
---

两种反应机理可能预测出相同的电流或周转速率。要区分它们，就需要找到一个两者预测不同的可测量量。对于铂上的析氢反应，这个量可以是氢占据的表面比例。对于热催化 CO 氧化，这个量可以是温度升高时仍吸附在表面的 CO 的量。

关于催化剂设计背后的实验研究，请参阅[实验电催化指南]({{ '/zh/research/experimental-electrocatalysis/' | relative_url }})。该指南介绍了活性表面、电化学表面积、无膜燃料电池以及选择性 C–C 键活化。

## SPARK 如何利用动力学数据规划下一步实验？ {#spark}

我们正在开发 SPARK（Simulation-based Posterior Amortization for Reaction Kinetics），用它识别能够拟合动力学测量结果的反应路径和速率常数。这是一项尚未发表、已公开手稿草稿的研究项目，涵盖循环伏安、塔菲尔分析和热催化反应动力学。当多个机理都能拟合同一组数据时，我们会模拟每个机理在新条件下的行为，寻找能够区分它们的测量。

[阅读 SPARK 手稿草稿（PDF）]({{ '/spark.pdf' | relative_url }})

### 塔菲尔数据能否区分铂上的析氢路径？ {#hydrogen-evolution-tafel}

Jung、Jackson、Bisbey、Kogan 和 Surendranath 改变 pH，测量维持给定电流所需的电极电位。在 SPARK 对这些析氢反应（HER）数据的分析中，Volmer–Heyrovsky 机理能够拟合所测电位，另一个同时允许两个吸附氢原子通过 Tafel 步骤复合的机理也能做到这一点。这些模型预测的氢覆盖度不同。因此，在保持电流恒定的条件下，测量不同 pH 下的吸附氢，可以检验哪条路径更能解释观测结果。[Jung 等人的原始塔菲尔测量研究](https://doi.org/10.1016/j.joule.2022.01.007)

### 哪项测量能够区分热催化 CO 氧化中的氧活化路径？ {#thermal-co-oxidation}

对于铂上的热催化 CO 氧化，两条候选路径分别涉及氧的直接活化和 CO 辅助的氧活化。SPARK 结合 Allian 及其同事测得的周转速率、CO 脱附数据与计算得到的能量，对两条路径进行比较。在 CO 分压为 0.01 kPa、氧气分压为 10 kPa 时，两条路径在 358 K 下预测的 CO 覆盖度相近，但在 463 K 下的预测出现差异。在这两个温度下测量吸附 CO，可以检验这一预测。[Allian 等人关于铂催化 CO 氧化的原始研究](https://doi.org/10.1021/ja110073u)

### 循环伏安图中的回扫峰可能由什么引起？

Sheng、Sun 及其同事在钴卟啉与有机卤化物反应的循环伏安实验中观察到了一个回扫峰。SPARK 提示，钴–烷基产物的进一步还原可能对该峰有所贡献。独立制备这一产物并测量其伏安图，可以检验这一归属。[Sheng 等人的原始伏安研究](https://doi.org/10.1038/s41467-024-47210-x)

你可以通过一个模拟电子转移的示例探索循环伏安模型，也可以上传多个扫描速率下的电流–电位曲线，查看哪些机理能够重现这些曲线。[试用 SPARK 演示](https://huggingface.co/spaces/bing-yan/spark) · [演示文档](https://huggingface.co/spaces/bing-yan/spark/blob/main/README.md)

## 硫化镍上的哪个表面负责氧还原？

Yan 及其同事研究了中性水溶液电解质中 heazlewoodite（Ni₃S₂）上的氧还原反应。电化学测量、表面光谱和显微表征显示，微晶表面形成了一层薄的无序层，其名义组成为 NiS。密度泛函计算为重构表面为何可能具有活性提供了解释。周围有三个硫原子配位的镍位点具有有利于氧还原的能量特征。这篇论文可用于了解实验观察到的表面组成变化，以及局部配位与活性之间被提出的关联。[Joule 研究论文](https://doi.org/10.1016/j.joule.2017.08.020) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/ecbf2c60-4b3d-4306-9681-9fafcdd2d60e)

实验确定一个候选表面后，随之而来的计算问题是：吸附分子会如何与某种特定排列的表面原子结合？Chanussot 及其同事的 Open Catalyst 2020（OC20）数据集以密度泛函计算为参照，对指定表面上吸附物的受力、弛豫结构和能量预测进行基准评测。在硫化镍研究中，确定氧还原条件下形成了哪种表面，需要依靠光谱和显微表征。[OC20 数据集与基准评测](https://doi.org/10.1021/acscatal.0c04525)

## 键活化和电荷转移发生在哪里？

膜实验让每个步骤发生的位置成为可以检验的问题。Yan 及其同事在铂和水溶液电解质之间放置了一层同时传导电子和质子的氧化钨膜。该电极仍能氧化氢气。机理测量表明，氢气活化发生在铂–气体界面，而电子与质子的电荷分离发生在氧化物–溶液界面。氢在氧化物中的扩散将这两个过程耦合起来。[JACS 膜研究论文](https://doi.org/10.1021/jacs.9b03327)

Wesley、Román-Leshkov 和 Surendranath 探索了界面在热催化反应中的作用，研究对象是碳载铂上的乙烯加氢。他们跟踪反应过程中的铂电位，并通过两种方式改变电位，即改变水溶液的 pH，以及在有机溶剂中加入氧化还原缓冲体系。在两种介质中，加氢速率对开路电位的依赖关系相似。这一比较说明，即使反应器没有外加电压，测量催化剂电位也具有价值。[乙烯加氢研究](https://doi.org/10.1021/acscentsci.1c00293)

## 如何为拟采用的不对称催化剂评分？

对于烯烃不对称加氢，实际问题是：针对给定底物，应优先测试哪种催化剂？CatScore 根据反应物和拟采用的催化剂预测产物选择性。Yan 和 Cho 在实例级评估中报告，预测选择性与实验选择性之间的 Spearman 秩相关系数为 0.84。将这一测试用于另一类催化剂时，需要明确要预测的选择性，并将此前未见过的配体骨架留作评估。[CatScore 论文](https://doi.org/10.1039/D4DD00114A) · [CatScore 代码与数据](https://github.com/bingyan4science/CatScore)
