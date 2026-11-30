---
layout: research-guide
title: 化学文献综合分析
guide_order: 3
image: /images/askchem-figure.png
topics: AskChem · 参考文献推荐 · 化学数据提取
question: 化学文献中的一项论断由哪个实验支持？
description: 沿参考文献查找化学论文，借助 AskChem 将论断追溯至实验，并比较从沸石文献中提取的合成条件。
lang: zh-Hans
helper: false
translation_key: chemistry-literature-synthesis
permalink: /zh/research/chemistry-literature-synthesis/
reviewed: '2026-11-30'
---

假设一篇综述指出，硫化镍在氧还原过程中发生重构。要在论文中引用这一结果，化学研究者需要了解作者测试的是哪一种硫化镍，使用了什么电解液，以及如何鉴定重构后形成的表面。这些细节决定了实验支持的论断适用于某一种特定材料，还是更广泛的一类催化剂。

## 找到论断，并追溯至实验

AskChem 让读者能够跨化学论文检索具体研究发现。每条提取的论断都附有来源 DOI，以及证据原文引文或证据定位信息。可以尝试检索 *nickel sulfide surface restructuring during oxygen reduction*（氧还原过程中硫化镍的表面重构）。在原始研究中，光谱和显微表征帮助研究者鉴定出 Ni₃S₂ 表面的一层薄膜，其名义组成为 NiS。对于活性镍位点配位方式的判断则来自计算。综述可以引用同一篇论文来说明这两点，同时明确各自的证据来源。[AskChem](https://askchem.org/) · [AskChem 系统论文](https://aclanthology.org/2026.emnlp-demos.69/) · [硫化镍研究](https://doi.org/10.1016/j.joule.2017.08.020) · [机理证据指南]({{ '/zh/research/catalysis-mechanisms/' | relative_url }})

## 沿参考文献追溯，并比较不同论文中的实验

Nogueira、Jiang、Cho 和 Lin 研究了如何为论文草稿推荐参考文献。他们的系统利用标题和摘要检索一组初始文章，追踪相关候选文章中的参考文献，再对扩展后的文章集合进行排序。化学研究者也可以采用这一思路，沿着综述的参考文献，将某项观察结果追溯到最初进行测量的研究团队。[参考文献推荐研究](https://doi.org/10.1007/s11192-020-03718-9)

找到多个实验之后，判断哪些结果可以相互比较仍需要化学专业判断。Jensen 及其同事从文本和表格中提取沸石合成条件，再利用文献报告的条件预测含锗沸石的骨架密度。他们公开的数据集很适合用作文献阅读练习。选择一项合成，在与另一种制备方法比较之前，先对照原始论文核查其报告的组成和结晶条件。[沸石文献数据提取研究](https://doi.org/10.1021/acscentsci.9b00193) · [提取的合成数据](https://synthesisproject.mit.edu/research-2)

## 通过程序处理证据

AskChem 的文档提供了两个接口：`GET /v1/search` 用于查找候选论断，`GET /v1/claims/{claim_id}` 用于查看某条论断及其来源信息。应将证据定位信息与 DOI 一同保存。在 AskChem 论文评估的索引中，70% 的论文仅根据摘要进行处理。如果某项结论依赖仪器设置、对照实验或数值不确定度，应先沿 DOI 查阅方法、图或补充材料，再进行引用。[API 参考文档](https://askchem.org/api/docs) · [Python 与智能体示例](https://github.com/bingyan4science/askchem)
