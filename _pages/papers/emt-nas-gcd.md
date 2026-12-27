---
layout: paper
permalink: /papers/emt-nas-gcd/
nav: false
paper_title: "Evolutionary Multitasking-based Neural Architecture Search for Generalized Cognitive Diagnosis in Intelligent Education"
authors:
  - name: Shangshang Yang
    me: true
  - name: Linrui Qin
  - name: Cheng Zhen
  - name: Haiping Ma
    star: true
  - name: Ye Tian
  - name: Ying Bi
  - name: Ran Cheng
  - name: Xingyi Zhang
affiliation: "IEEE Transactions on Artificial Intelligence, 2026"
venue: "TAI 2026"
teaser: /assets/img/publication_preview/yang2026emtnascd.jpg
buttons:
  - label: PDF
    url: /assets/pdf/yang2026emtnascd.pdf
    icon: "fa fa-file-pdf pr-1"
  - label: Paper
    url: https://ieeexplore.ieee.org/abstract/document/11829217
    icon: "fa fa-file-pdf pr-1"
  - label: Homepage
    url: /
    icon: "fa fa-home pr-1"
abstract: >
  High generalization of cognitive diagnosis models (CDMs) is crucial for accurately diagnosing
  students across different datasets in intelligent education platforms. Recent neural architecture
  search-based approaches have shown promising performance by formulating generalized CDM search as a
  multi-objective optimization problem (MOP), where model performance on multiple datasets is optimized
  simultaneously. However, this MOP is expensive and heterogeneous, since different objectives require
  different evaluation costs. This may slow the convergence of less-expensive objectives and further
  hinder the overall search efficiency. To address this issue, this paper proposes an evolutionary
  multitasking-based neural architecture search approach for generalized cognitive diagnosis, named
  EMT-NAS-GCD. Specifically, the original MOP is treated as the main task, while the optimization of
  each objective is constructed as an auxiliary single-objective task. Each task is evolved by an
  independent population, enabling objective-wise search without unnecessary waiting. To promote the
  convergence of the main task, a multi-stage knowledge transfer strategy is devised to exchange
  population knowledge between the main and auxiliary tasks, exploiting the faster convergence of
  auxiliary tasks and the better diversity of the main task. Moreover, a semantic-maintenance strategy
  is introduced to preserve the interpretability of generated CDMs. Experiments on multiple educational
  datasets show that the CDMs found by EMT-NAS-GCD achieve better generalization than compared CDMs.
  The effectiveness of the multitasking framework, knowledge transfer strategy, and semantic-maintenance
  strategy is also validated.
bibtex: >-
  @article{yang2026emtnascd,
    title   = {Evolutionary Multitasking-based Neural Architecture Search for Generalized Cognitive Diagnosis in Intelligent Education},
    author  = {Yang, Shangshang and Qin, Linrui and Zhen, Cheng and Ma, Haiping and Tian, Ye and Bi, Ying and Cheng, Ran and Zhang, Xingyi},
    journal = {IEEE Transactions on Artificial Intelligence},
    year    = {2026},
    doi     = {10.1109/TAI.2026.3760730}
  }
---

## Contributions

- Directly solves the **original** (non-simplified) multi-objective problem of generalized CDM search by **evolutionary multitasking**: the MOP itself is the *main task*, while each objective becomes an *auxiliary single-objective task* with its own population, so objective-wise search proceeds without waiting for the more expensive evaluations.
- Devises a **multi-stage knowledge transfer strategy** that first exploits the faster convergence of auxiliary tasks to accelerate the main task, and then adaptively **switches the transfer direction** according to the auxiliary population states.
- Introduces a **semantic-maintenance strategy** (tree shape constraints + semantic-aware Exchange/Replace genetic sub-operations) that suppresses GP bloat and keeps the found CDMs interpretable.
- Demonstrates better generalization than hand-crafted and NAS-based CDMs on both **observed** (SLP, FrcSub) and **unobserved** (ASSISTments2009, JunYi, e-Math, ASSISTments2012) datasets.

## Method

![Overview of EMT-NAS-GCD](/assets/img/paper_method/yang2026emtnascd.jpg){: .img-fluid .shadow-sm .rounded }

CDMs are encoded as computation trees over a tree-based search space, which covers interpretable psychometric diagnostic functions as well as neural diagnostic functions. The main task evolves a population with NSGA-II-style non-dominated sorting and crowding-distance selection, while each auxiliary task evolves an independent population with single-objective selection; every task thus performs mating-pool selection, genetic operation, deduplication, evaluation, and environmental selection at its own pace. The **multi-stage knowledge transfer strategy** is the core mechanism: in the *first stage*, fast-converging auxiliary populations transfer individuals to accelerate the main population; in the *second and third stages*, the direction is adaptively **switched** so that the more diverse main population helps the auxiliary populations escape local optima, and vice versa. Offspring are generated by Exchange / Delete / Insert / Replace operators, where Exchange and Replace are replaced by semantic-aware sub-operations that exchange or substitute subtrees/operators with similar semantics to keep models interpretable.

## Experimental Results

![Main experimental results](/assets/img/paper_results/yang2026emtnascd.jpg){: .img-fluid .shadow-sm .rounded }

**Compared algorithms:** Seven CDMs — DINA, IRT, MIRT, NCD, KaNCD, RCD-native, and NAS-GCD (the state-of-the-art NAS-based generalized CDM approach).

**Datasets:** Two observed datasets for search (SLP and FrcSub, differing greatly in scale — 57,244 vs. 10,720 logs, with average training times of 6.53 s and 21.53 s per 1,000 architectures) and four unobserved datasets for generalization testing (ASSISTments2009, JunYi, e-Math, ASSISTments2012).

**Metrics:** ACC, RMSE, and AUC under 50%/50%, 60%/40%, 70%/30%, and 80%/20% train/test ratios, with Wilcoxon rank-sum tests at the 5% significance level.

**Overall results:** On the observed datasets, EMT-NAS-GCD-best reaches 0.8603 AUC on SLP and 0.8860 AUC on FrcSub at the 80%/20% split, clearly surpassing NAS-GCD-best (0.8604 / 0.8671) and all hand-crafted CDMs. On the **unobserved** datasets it achieves the best or competitive results almost everywhere — e.g., 0.7737 ACC / 0.8286 AUC on ASSISTments2009 (versus 0.7358 / 0.7736 for NAS-GCD), 0.7812 ACC / 0.8287 AUC on JunYi, 0.7089 ACC / 0.7742 AUC on e-Math, and 0.7442 ACC / 0.7530 AUC on ASSISTments2012. The Wilcoxon rank-sum tests confirm that EMT-NAS-GCD-best obtains significantly more wins than losses against every compared method, and the ablation variants (EMT-NAS-GCD(main), (first), (single)) verify the effectiveness of the multitasking framework and the complete multi-stage transfer strategy.
