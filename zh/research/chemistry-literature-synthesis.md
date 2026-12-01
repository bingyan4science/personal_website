---
layout: research-guide
title: 化学文献中的证据：检索、溯源与比较
guide_order: 3
image: /images/askchem-figure.png
topics: AskChem · 参考文献推荐 · 化学数据提取
question: 化学文献中的结论，有哪些实验依据？
description: 从参考文献中寻找原始研究，用 AskChem 追溯研究结论的实验依据，再结合沸石文献中的合成数据比较不同实验条件。
lang: zh-Hans
helper: false
translation_key: chemistry-literature-synthesis
permalink: /zh/research/chemistry-literature-synthesis/
reviewed: '2026-12-01'
---

假设一篇综述提到，硫化镍在氧还原过程中会发生重构。要在自己的论文中引用这一结果，首先需要弄清几个问题：实验用的是哪一种硫化镍，采用了什么电解液，重构后的表面又是如何鉴定的。只有了解这些细节，才能判断实验结果支持的结论仅适用于某一种材料，还是可以推广到更广泛的一类催化剂。

## 从研究结论追溯实验依据

AskChem 支持跨论文检索化学研究中的具体发现。系统会为提取出的每项研究结论标注来源论文的 DOI，并附上原文摘录或注明证据在文中的位置。例如，可以检索 *nickel sulfide surface restructuring during oxygen reduction*（氧还原过程中硫化镍的表面重构）。在这项原始研究中，研究者结合光谱和显微表征，鉴定出 Ni₃S₂ 表面存在一层名义组成为 NiS 的薄膜。关于活性镍位点配位方式的判断，则来自计算。综述可以引用同一篇论文来讨论这两点，但需要分别说明，哪些判断来自实验，哪些来自计算。[AskChem](https://askchem.org/) · [AskChem 系统论文](https://aclanthology.org/2026.emnlp-demos.69/) · [硫化镍研究](https://doi.org/10.1016/j.joule.2017.08.020) · [机理证据指南]({{ '/zh/research/catalysis-mechanisms/' | relative_url }})

## 沿参考文献查找原始研究，比较不同实验

Nogueira、Jiang、Cho 和 Lin 研究了如何为论文草稿推荐参考文献。他们的系统先根据标题和摘要检索文章，再查找其中相关性较高的文章所引用的文献，扩大候选范围，最后统一排序。阅读化学文献也可以借鉴这一做法：从综述中的某项观察结果出发，顺着参考文献找到最初完成测量的研究团队。[参考文献推荐研究](https://doi.org/10.1007/s11192-020-03718-9)

找到多项实验后，还需要依据化学知识判断哪些结果具有可比性。Jensen 等人从论文的文本和表格中提取沸石合成条件，并用这些条件预测含锗沸石的骨架密度。阅读这类文献时，可以从他们公开的数据集中选取一项合成记录，对照原始论文核查组成和结晶条件，再与另一种制备方法比较。[沸石文献数据提取研究](https://doi.org/10.1021/acscentsci.9b00193) · [提取的合成数据](https://synthesisproject.mit.edu/research-2)

## 用程序检索和核查文献证据

AskChem 文档列出了两个相关接口：`GET /v1/search` 用于检索研究结论，`GET /v1/claims/{claim_id}` 用于查看某条结论及其来源。使用时，应同时保存证据所在位置和 DOI。在 AskChem 论文评估的索引中，70% 的论文仅根据摘要提取信息。如果某项结论取决于仪器设置、对照实验或数值的不确定度，应先通过 DOI 查阅原文的方法部分、相关图或补充材料，核实后再引用。[API 参考文档](https://askchem.org/api/docs) · [Python 与智能体示例](https://github.com/bingyan4science/askchem)
