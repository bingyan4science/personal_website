---
layout: research-guide
title: 从动力学数据推断催化机理
guide_order: 4
image: /images/Joule2017.jpg
topics: SPARK 研究项目 · 塔菲尔分析与热催化 CO 氧化 · 用 CatScore 预测催化剂选择性
question: 如何区分能够拟合同一组动力学数据的催化机理？
description: 了解正在开展的 SPARK 项目，以及如何利用循环伏安、塔菲尔数据和热催化 CO 氧化速率区分不同的候选催化机理。
lang: zh-Hans
helper: false
translation_key: catalysis-mechanisms
permalink: /zh/research/catalysis-mechanisms/
reviewed: '2026-11-30'
---

不同的反应机理可能给出相同的电流或周转速率预测。要区分这些机理，就需要寻找预测结果存在差异、又能通过实验测定的物理量。例如，在铂上的析氢反应中，可以测量吸附氢的表面覆盖度。在热催化 CO 氧化中，则可以考察温度升高后表面还保留了多少吸附态 CO。

与催化剂设计相关的实验研究，见[实验电催化指南]({{ '/zh/research/experimental-electrocatalysis/' | relative_url }})，其中介绍了活性表面的识别、电化学表面积的测量、无膜燃料电池和选择性 C–C 键活化。

## SPARK 如何利用动力学数据规划下一步实验？ {#spark}

我们正在开发 SPARK（Simulation-based Posterior Amortization for Reaction Kinetics），从动力学数据中推断可能的反应路径及相应的速率常数。这项研究尚未发表，论文草稿已公开，研究范围涵盖循环伏安、塔菲尔（Tafel）分析和热催化反应动力学。当多个机理都能拟合同一组数据时，我们会分别模拟它们在新条件下的响应，再据此选择能够区分这些机理的实验测量。

[阅读 SPARK 论文草稿（PDF）]({{ '/spark.pdf' | relative_url }})

### 塔菲尔数据能否区分铂上的析氢路径？ {#hydrogen-evolution-tafel}

Jung、Jackson、Bisbey、Kogan 和 Surendranath 在不同 pH 下，测量了维持给定电流所需的电极电位。SPARK 对这些析氢反应（HER）数据的分析发现，Volmer–Heyrovsky 机理能够拟合所测电位，在此基础上加入 Tafel 步骤、允许两个吸附氢原子复合的机理也能拟合。然而，两种机理预测的氢覆盖度不同。因此，可以保持电流恒定，测量吸附氢的覆盖度随 pH 的变化，以检验哪条路径更符合实验观测。[Jung 等人的原始塔菲尔测量研究](https://doi.org/10.1016/j.joule.2022.01.007)

### 哪项测量能够区分热催化 CO 氧化中的氧活化路径？ {#thermal-co-oxidation}

在铂上的热催化 CO 氧化反应中，氧可能直接活化，也可能经由 CO 辅助的路径活化。SPARK 将 Allian 及其同事测得的周转速率和 CO 脱附数据与相应的能量计算结果相结合，比较这两条候选路径。当 CO 分压为 0.01 kPa、氧气分压为 10 kPa 时，两条路径在 358 K 下预测的 CO 覆盖度相近，但在 463 K 下出现差异。在这两个温度下测量吸附态 CO 的覆盖度，就可以检验这一预测。[Allian 等人关于铂催化 CO 氧化的原始研究](https://doi.org/10.1021/ja110073u)

### 循环伏安图中的回扫峰可能由什么引起？

Sheng、Sun 及其同事用循环伏安法研究钴卟啉与有机卤化物的反应时，观察到了一个回扫峰。SPARK 分析提示，该峰可能部分源于钴–烷基产物的进一步还原。独立制备这一产物，再测量其伏安曲线，可以检验这一归属是否合理。[Sheng 等人的原始伏安研究](https://doi.org/10.1038/s41467-024-47210-x)

SPARK 演示提供了一个电子转移模拟示例，可用于了解循环伏安模型。也可以上传在多个扫描速率下测得的电流–电位曲线，查看哪些机理能够重现这些数据。[试用 SPARK 演示](https://huggingface.co/spaces/bing-yan/spark) · [演示文档](https://huggingface.co/spaces/bing-yan/spark/blob/main/README.md)

## 硫化镍在氧还原过程中形成了怎样的活性表面？

Yan 及其同事研究了 heazlewoodite（Ni₃S₂）在中性水系电解液中的氧还原反应。电化学测量、表面光谱和显微表征显示，微晶表面形成了一层薄的无序层，其名义组成为 NiS。密度泛函计算提示，与三个硫原子配位的镍位点在能量上有利于氧还原，为理解重构表面的活性提供了可能的解释。该研究既记录了实验观察到的表面组成变化，也通过计算探讨了局部配位与活性的关系。[Joule 研究论文](https://doi.org/10.1016/j.joule.2017.08.020) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/ecbf2c60-4b3d-4306-9681-9fafcdd2d60e)

实验确定可能的表面结构后，可以进一步通过计算研究分子如何与这些表面原子结合。Chanussot 及其同事建立的 Open Catalyst 2020（OC20）数据集，以密度泛函计算结果为参照，评估模型对给定表面上吸附物受力、弛豫结构和能量的预测能力。而在硫化镍研究中，要确定氧还原条件下实际形成了什么表面，仍需依靠光谱和显微表征。[OC20 数据集与基准评测](https://doi.org/10.1021/acscatal.0c04525)

## 键活化和电荷转移发生在哪里？

通过膜将不同界面隔开，可以检验各反应步骤发生的位置。Yan 及其同事在铂与水系电解液之间引入了一层同时传导电子和质子的氧化钨膜，发现电极仍能氧化氢气。机理研究表明，氢气在铂–气体界面活化，电子与质子的电荷分离则发生在氧化物–溶液界面。氢在氧化物中的扩散将这两个过程耦合起来。[JACS 膜研究论文](https://doi.org/10.1021/jacs.9b03327)

Wesley、Román-Leshkov 和 Surendranath 以碳载铂催化的乙烯加氢为例，研究了界面在热催化反应中的作用。他们跟踪反应过程中铂的电位，并分别通过改变水溶液的 pH、向有机溶剂中加入氧化还原缓冲体系来调节电位。在这两种介质中，加氢速率随开路电位的变化呈现相似规律。这表明，即使反应器没有外加电压，测量催化剂电位仍有助于理解反应行为。[乙烯加氢研究](https://doi.org/10.1021/acscentsci.1c00293)

## 如何评价候选不对称催化剂的选择性？

在烯烃不对称加氢中，一个实际问题是：对于给定底物，应优先测试哪种催化剂？CatScore 根据反应物和候选催化剂预测产物选择性。Yan 和 Cho 报告，在以反应实例为单位的评估中，预测选择性与实验选择性的 Spearman 秩相关系数为 0.84。将这一评估方法用于其他催化剂体系时，需要先明确所要预测的选择性指标，并将模型此前未见过的配体骨架留作评估。[CatScore 论文](https://doi.org/10.1039/D4DD00114A) · [CatScore 代码与数据](https://github.com/bingyan4science/CatScore)
