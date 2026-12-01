---
layout: research-guide
title: 实验电催化：活性位点、表面积与选择性键活化
guide_order: 5
image: /images/Joule2017.jpg
topics: 电化学表面积 · 硫化镍氧还原 · 无膜燃料电池 · 介体参与的 C–C 键断裂
question: 如何表征电催化剂的活性表面，并调控键活化？
description: 实验电催化阅读指南，涵盖电化学表面积测量、硫化镍活性位点识别、无膜燃料电池，以及介体参与的 C–C 键断裂。
lang: zh-Hans
helper: false
translation_key: experimental-electrocatalysis
permalink: /zh/research/experimental-electrocatalysis/
reviewed: '2026-12-01'
---

电极电流受多种因素影响，包括与电解液接触的表面积、反应时存在的活性位点，以及反应物向这些位点的传质过程。厘清各因素的贡献，才能合理比较催化剂性能，并设计有利于目标反应的界面。

这里介绍我在 MIT 从事实验研究期间发表的六篇论文。博士期间，我与 Yogesh Surendranath 合作，博士后期间则与 Yuriy Román-Leshkov 合作。这些工作涉及电化学表面积测量，以及如何利用催化剂的选择性和氧化还原介体调控反应。

## 如何减少离子转移对电化学表面积测量的干扰？ {#ecsa}

催化电流增大，可能只是因为与电解液接触的表面积增大，并不一定意味着材料的本征活性提高。双电层电容可用于估算电化学活性表面积（ECSA），但离子吸附、嵌入及其他离子转移过程会产生额外电流，干扰测量结果。

Youngmin Yoon、Bing Yan 和 Yogesh Surendranath 考察了 17 种材料，包括金属、导电氧化物和硫族化物。以配位作用较弱的六氟磷酸钾乙腈溶液（KPF₆/MeCN）为电解液时，这些材料单位真实表面积所对应的电容，比在水系电解液中测得的数值更为接近。这种方法减少了离子转移的干扰，为估算不同材料的 ECSA 提供了依据。

这篇论文可供选择电容法测定表面积时参考，也有助于理解电解液如何影响按表面积归一化的活性结果。文中的标定关系适用于所测试的材料和条件。电容法估算的是活性表面积，要进一步确定催化位点的数量，还需要其他证据。[ECSA 测量论文，JACS 2018](https://doi.org/10.1021/jacs.7b10966)

## 介体参与的氢原子转移如何实现电化学 C–C 键断裂？ {#mediated-hat}

通过电极氧化介体来引发反应，所需电位可以低于直接氧化底物的电位。Bing Yan、Changxia Shi、Gregg T. Beckham、Eugene Y.-X. Chen 和 Yuriy Román-Leshkov 使用 N-羟基邻苯二甲酰亚胺（NHPI）作为氧化还原介体。NHPI 经电化学氧化后生成邻苯二甲酰亚胺氮氧自由基（PINO），从底物的苄位 C–H 键夺取氢原子。随后，氧气捕获生成的碳中心自由基，形成过氧化物中间体，并经 C–C 键断裂生成含氧产物。

这项研究从模型化合物出发，进一步考察了苯乙烯低聚物和聚苯乙烯，将其转化为含氧的单体、二聚体和低聚物。论文讨论了介体参与的电化学键活化、键强度与断裂选择性的关系，以及聚苯乙烯的氧化解构。所展示反应的适用性取决于具体底物及其苄位结构。[介体参与的氢原子转移论文，ChemSusChem 2022](https://doi.org/10.1002/cssc.202102317)

## 硫化镍在氧还原过程中形成了怎样的活性表面？ {#nickel-sulfide-surface}

催化剂在反应过程中可能发生表面重构，因此反应前的组成未必能反映实际参与催化的表面结构。Bing Yan、Dilip Krishnamurthy、Christopher H. Hendon、Siddharth Deshpande、Yogesh Surendranath 和 Venkatasubramanian Viswanathan 结合电化学测量、表面光谱、显微表征和密度泛函理论计算，研究了氧还原条件下硫化镍的表面变化。

晶态 Ni₃S₂ 的表面形成了一层厚约 2 nm 的无序层，其名义组成为 NiS。计算提示，表面镍位点周围的硫配位环境可能与氧还原活性有关，其中与三个硫原子配位的镍位点在能量上有利于氧还原。实验确认了表面重构的发生，计算则为局部结构如何影响活性提供了可能的解释。

这篇论文可作为讨论催化剂表面重构和非晶活性表面的实例，也说明了为什么仅凭体相组成可能无法识别活性位点。[表面重构论文，Joule 2017](https://doi.org/10.1016/j.joule.2017.08.020) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/ecbf2c60-4b3d-4306-9681-9fafcdd2d60e)

## 键活化与电荷转移能否发生在不同的界面？ {#separated-interfaces}

Bing Yan、Ryan P. Bisbey、Alexander Alabugin 和 Yogesh Surendranath 在铂与水系电解液之间引入了一层同时传导电子和质子的氧化钨膜。虽然铂催化剂与溶液被膜隔开，这种复合电极仍能氧化氢气。

机理研究结果支持将氢气活化归于铂–气体界面，将电子与质子的电荷分离归于氧化钨–溶液界面。氢在氧化物中的传输将两个过程耦合起来。这种结构还减少了催化剂与电解液中催化毒物和杂质的接触。该研究通过氢气氧化实验，展示了将底物活化与电荷转移分隔在不同界面的可行性。[电子–质子混合导体论文，JACS 2019](https://doi.org/10.1021/jacs.9b03327)

## 如何利用催化剂选择性构建中性条件下的无膜甲酸盐燃料电池？ {#membrane-free-fuel-cell}

燃料电池通常利用膜将燃料和氧化剂隔开，减少它们在另一侧电极上发生的非目标反应。另一种设计思路是利用催化剂的选择性，让两种反应物即使同时存在，也能分别在各自的电极上反应。

Bing Yan、Nolan M. Concannon、Jarrod D. Milshtein、Fikile R. Brushett 和 Yogesh Surendranath 采用 Ni₃S₂ 催化阴极氧还原，并以碳载钯催化阳极甲酸盐氧化。硫化镍在高浓度甲酸盐存在时仍能选择性地催化氧还原，由此构建了在中性水系电解液中、室温下运行的无膜燃料电池。

这一概念验证展示了利用电极选择性简化器件结构的可行性。结论适用于论文所报告条件下的硫化镍/钯甲酸盐燃料电池。[无膜甲酸盐燃料电池论文，Angewandte Chemie 2017](https://doi.org/10.1002/anie.201702578) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/2043743c-ac99-43e2-be93-84c05d162fea)

## 哪些硫化镍催化剂能在中性电解液中将氧还原为水？ {#heazlewoodite}

Joseph M. Falkowski、Nolan M. Concannon、Bing Yan 和 Yogesh Surendranath 证明，heazlewoodite（Ni₃S₂）能够在中性水系电解液中催化氧还原为水。他们在 pH 7 的磷酸盐缓冲液中测试了电沉积薄膜和纳米颗粒，发现该催化剂在具有氧还原活性的同时，也具有抗中毒和耐腐蚀性能。

这篇论文首次验证了 Ni₃S₂ 在上述电解液中的氧还原性能，为后续研究表面重构和无膜燃料电池奠定了基础。引用 Ni₃S₂ 催化氧还原的最初实验结果时，可参考这篇论文。后续的 Joule 研究则进一步考察了催化剂在反应过程中形成的表面结构。[Heazlewoodite 论文，JACS 2015](https://doi.org/10.1021/jacs.5b03426) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/175f0a89-3c65-4ed9-ba14-1a898c6cbcb9)

## 提出一个机理后，下一步应该做什么实验？

这些研究从表面积、表面组成、反应选择性和键活化位置等方面入手，通过相互补充的测量检验对催化过程的解释。如果多个机理都能解释测得的反应速率，下一步就需要寻找它们预测不同的物理量，再通过实验加以区分。[从动力学数据推断催化机理的指南]({{ '/zh/research/catalysis-mechanisms/' | relative_url }})以 SPARK 为例讨论了这一思路。SPARK 是一项尚未发表的研究项目，论文草稿已公开。
