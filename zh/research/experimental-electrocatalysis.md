---
layout: research-guide
title: 实验电催化：活性位点、表面积与选择性键活化
guide_order: 5
image: /images/Joule2017.jpg
topics: 电化学表面积 · 硫化镍氧还原 · 无膜燃料电池 · 介体参与的 C–C 键断裂
question: 如何测量活性表面并控制电催化中的键活化？
description: 实验电催化阅读指南，涵盖电化学表面积测量、硫化镍活性位点识别、无膜燃料电池，以及介体参与的 C–C 键断裂。
lang: zh-Hans
helper: false
translation_key: experimental-electrocatalysis
permalink: /zh/research/experimental-electrocatalysis/
reviewed: '2026-11-30'
---

电极电流取决于暴露的表面积、反应过程中存在的位点，以及反应物到达这些位点的方式。厘清这些因素的贡献，有助于比较催化剂，并设计有利于目标反应的界面。

本指南串联了我在 MIT 博士期间与 Yogesh Surendranath，以及博士后期间与 Yuriy Román-Leshkov 合作开展实验研究的六篇论文。它们探讨的问题从电化学表面积的测量，到利用选择性催化剂和氧化还原介体控制化学转化。

## 如何避免离子转移干扰，测量电化学表面积？ {#ecsa}

更大的催化电流可能来自更大的暴露表面积，而不一定意味着材料本身活性更高。双电层电容可用于估算电化学活性表面积（ECSA），但离子吸附、嵌入及其他离子转移过程会产生额外电流，使测量变得复杂。

Youngmin Yoon、Bing Yan 和 Yogesh Surendranath 考察了 17 种材料，涵盖金属、导电氧化物和硫族化物。在弱配位的六氟磷酸钾乙腈溶液（KPF₆/MeCN）中测量电容时，不同材料单位真实表面积的电容，比在水溶液电解质中测量时一致得多。该方法减少了离子转移干扰，为估算这些材料的 ECSA 提供了依据。

在选择基于电容的表面积测量方法，或解释活性归一化为何取决于电解质时，这篇论文可作为参考。文中报告的标定关系适用于所测试的材料和条件。基于电容的 ECSA 测量估算的是面积，统计催化位点数量则需要额外证据。[ECSA 测量论文，JACS 2018](https://doi.org/10.1021/jacs.7b10966)

## 介体参与的氢原子转移如何实现电化学 C–C 键断裂？ {#mediated-hat}

氧化氧化还原介体，可以在比直接氧化底物更低的电极电位下引发反应。Bing Yan、Changxia Shi、Gregg T. Beckham、Eugene Y.-X. Chen 和 Yuriy Román-Leshkov 使用 N-羟基邻苯二甲酰亚胺（NHPI）作为介体。电化学氧化生成邻苯二甲酰亚胺氮氧自由基（PINO），从苄位 C–H 键夺取一个氢原子。氧气捕获随后生成的碳中心自由基，形成过氧化物中间体，并进一步生成含氧的 C–C 键断裂产物。

这项研究将模型化合物实验与苯乙烯低聚物和聚苯乙烯的转化联系起来，将后两者转化为含氧的单体、二聚体和低聚物。它可用于了解介体参与的电化学键活化、键强度与断裂选择性的关系，以及聚苯乙烯的氧化解构。已展示的化学反应取决于底物及其苄位结构。[介体参与的氢原子转移论文，ChemSusChem 2022](https://doi.org/10.1002/cssc.202102317)

## 硫化镍在氧还原过程中，哪个表面具有活性？ {#nickel-sulfide-surface}

催化剂在反应前的组成，并不一定能代表真正执行反应的表面。Bing Yan、Dilip Krishnamurthy、Christopher H. Hendon、Siddharth Deshpande、Yogesh Surendranath 和 Venkatasubramanian Viswanathan 结合电化学测量、表面光谱、显微表征和密度泛函理论，研究了氧还原条件下的硫化镍。

晶态 Ni₃S₂ 的表面形成了一层厚约 2 nm 的无序层，其名义组成为 NiS。计算提示，暴露镍位点周围硫原子的局部配位有助于解释氧还原活性，其中三个硫原子配位的镍位点具有有利的能量特征。实验确立了表面转化这一现象，而计算提出了局部结构与活性之间的关联。

讨论催化剂重构、非晶活性表面，或为什么仅凭体相组成不足以识别活性位点时，可以参考这篇论文。[表面重构论文，Joule 2017](https://doi.org/10.1016/j.joule.2017.08.020) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/ecbf2c60-4b3d-4306-9681-9fafcdd2d60e)

## 键活化与电荷转移能否发生在不同的界面？ {#separated-interfaces}

Bing Yan、Ryan P. Bisbey、Alexander Alabugin 和 Yogesh Surendranath 在铂和水溶液电解质之间放置了一层电子–质子混合导电的氧化钨膜。尽管铂催化剂与溶液隔开，该复合电极仍能氧化氢气。

机理测量支持以下解释：氢气活化发生在铂–气体界面，电子与质子的电荷分离发生在氧化钨–溶液界面，而氢穿过氧化物的传输将两者耦合起来。这种结构还减少了催化剂与电解质中毒化物和杂质的接触。该论文以实验展示了如何将底物活化和电荷转移置于不同环境中，所验证的反应是氢气氧化。[电子–质子混合导体论文，JACS 2019](https://doi.org/10.1021/jacs.9b03327)

## 催化剂选择性如何实现中性 pH 下的无膜甲酸盐燃料电池？ {#membrane-free-fuel-cell}

燃料电池膜有助于防止燃料和氧化剂在非目标电极上发生反应。另一种设计思路是选择在两种反应物同时存在时仍能保持选择性的催化剂。

Bing Yan、Nolan M. Concannon、Jarrod D. Milshtein、Fikile R. Brushett 和 Yogesh Surendranath 将 Ni₃S₂ 氧还原阴极与碳载钯甲酸盐氧化阳极结合。硫化镍在高浓度甲酸盐存在时仍保持氧还原选择性，从而实现了在中性水溶液电解质中、室温下工作的无膜燃料电池。

这一概念验证可用于讨论电极选择性如何简化器件结构。其实验验证范围是所报告条件下的硫化镍/钯甲酸盐燃料电池。[无膜甲酸盐燃料电池论文，Angewandte Chemie 2017](https://doi.org/10.1002/anie.201702578) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/2043743c-ac99-43e2-be93-84c05d162fea)

## 哪些硫化镍催化剂能在中性电解质中将氧还原为水？ {#heazlewoodite}

Joseph M. Falkowski、Nolan M. Concannon、Bing Yan 和 Yogesh Surendranath 表明，heazlewoodite（Ni₃S₂）能够在中性水溶液电解质中催化氧还原为水。他们在 pH 7 的磷酸盐缓冲液中测试了电沉积薄膜和纳米颗粒，发现该催化剂兼具氧还原活性以及耐毒化和耐腐蚀性能。

该论文确立了这种催化剂在这一电解质中的性能，也是后续表面重构和无膜燃料电池研究的起点。引用 Ni₃S₂ 氧还原的最初实验验证时，可使用这篇论文。后来的 Joule 论文则回答了另一个问题，即运行过程中形成了什么表面。[Heazlewoodite 论文，JACS 2015](https://doi.org/10.1021/jacs.5b03426) · [MIT 公开手稿](https://dspace.mit.edu/entities/publication/175f0a89-3c65-4ed9-ba14-1a898c6cbcb9)

## 提出一个机理后，下一步应该做什么实验？

这些研究通过互补的测量，检验催化解释的不同部分，包括表面积、表面组成、反应选择性和键活化位置。当多个机理仍与测得的速率一致时，下一步就需要选择一项这些机理预测不同的测量。[从动力学数据推断催化机理的指南]({{ '/zh/research/catalysis-mechanisms/' | relative_url }})通过 SPARK 探讨这一问题。SPARK 是一项尚未发表、已公开手稿草稿的研究项目。
