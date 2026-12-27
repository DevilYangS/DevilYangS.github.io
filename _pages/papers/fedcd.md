---
layout: paper
permalink: /papers/fedcd/
nav: false
paper_title: "FedCD: A Fairness-aware Federated Cognitive Diagnosis Framework"
authors:
  - name: Shangshang Yang
    me: true
  - name: Jialin Han
  - name: Xiaoshan Yu
  - name: Ziwen Wang
  - name: Hao Jiang
  - name: Haiping Ma
    star: true
  - name: Xingyi Zhang
  - name: Geyong Min
affiliation: "ACM Transactions on Information Systems, 2026, Vol. 45, No. 1, Article 17"
venue: "TOIS 2026"
teaser: /assets/img/publication_preview/yang2026fedcd.jpg
buttons:
  - label: PDF
    url: /assets/pdf/yang2026fedcd.pdf
    icon: "fa fa-file-pdf pr-1"
  - label: Paper
    url: https://dl.acm.org/doi/full/10.1145/3860629
    icon: "fa fa-file-pdf pr-1"
  - label: arXiv
    url: https://arxiv.org/abs/2508.01296
    icon: "ai ai-arxiv pr-1"
  - label: Code
    url: https://github.com/MamboAuto/FedCD
    icon: "fab fa-github pr-1"
  - label: Homepage
    url: /
    icon: "fa fa-home pr-1"
abstract: >
  With the rapid development of Internet technologies, online intelligent education platforms
  have generated a vast amount of distributed student learning data. This influx of data
  presents opportunities for cognitive diagnosis (CD) to assess students' mastery of knowledge
  concepts while also raising significant data privacy and security challenges. To cope with
  this issue, federated learning (FL) becomes a promising solution by jointly training models
  across multiple local clients without sharing their original data. However, heterogeneous
  response distributions across different schools, arising from differences in student
  populations, educational contexts, and learning behaviors, pose an additional challenge
  to client fairness in federated CD. To address this challenge, this paper proposes a
  fairness-aware federated cognitive
  diagnosis framework (FedCD) to jointly train CD models built upon a novel parameter
  decoupling-based personalization strategy, preserving privacy of data and achieving precise
  and fair diagnosis of students on each client. As an FL paradigm, FedCD trains a local CD
  model for the students in each client based on its local student learning data, and each
  client uploads its partial model parameters to the central server for parameter aggregation
  according to the devised innovative personalization strategy. The main idea of this strategy
  is to decouple model parameters into two parts: the first is used as locally personalized
  parameters, containing diagnostic function-related model parameters, to diagnose each
  client's students fairly; the second is the globally shared parameters across clients and
  the server, containing exercise embedding parameters, which are updated via fairness-aware
  aggregation, to alleviate inter-school unfairness. Experiments on three real-world datasets
  demonstrate the effectiveness of the proposed FedCD framework and the personalization
  strategy compared to five FL approaches under three CD models.
bibtex: >-
  @article{yang2026fedcd,
    title   = {FedCD: A Fairness-aware Federated Cognitive Diagnosis Framework},
    author  = {Yang, Shangshang and Han, Jialin and Yu, Xiaoshan and Wang, Ziwen and Jiang, Hao and Ma*, Haiping and Zhang, Xingyi and Min, Geyong},
    journal = {ACM Transactions on Information Systems},
    volume  = {45},
    number  = {1},
    article = {17},
    year    = {2026},
    doi     = {10.1145/3860629}
  }
---

## Contributions

- Brings **federated learning** to cognitive diagnosis for the first time, so that schools/clients can jointly train CD models without ever sharing their raw student learning data.
- Formalizes the **client fairness issue** in federated CD under heterogeneous response distributions across schools, and devises a **parameter decoupling-based personalization strategy**: student embeddings and the diagnostic function stay *locally personalized*, while exercise embeddings are *globally shared* across clients and the server.
- Designs a **fairness-aware aggregation** mechanism that assigns larger aggregation weights to clients with larger diagnosis losses, so that schools with less-favorable response distributions are not left behind.
- Systematically evaluates client fairness from three complementary perspectives — **group-level disparity (GF)**, **overall client-performance dispersion (STD<sub>ACC</sub>)**, and **worst-client performance (WACC)** — showing that FedCD reduces disparity while maintaining diagnostic utility.

## Method

![Overview of FedCD](/assets/img/paper_method/yang2026fedcd.jpg){: .img-fluid .shadow-sm .rounded }

Each communication round consists of four steps: ① each school/client trains its own CD model, initializing its local exercise embedding with the globally shared embeddings, and computes the predicted loss on local students; ② each client uploads only its exercise embedding to the central server; ③ the server determines aggregation weights in a fairness-aware manner (loss-based weighting) and aggregates the local exercise embeddings into a global exercise embedding; ④ the server distributes the global exercise embedding back to all clients, while student embeddings and the diagnostic function never leave the client. The motivation is that students in different schools differ naturally in ability, learning behavior, and educational context — so forcing a unified student representation hurts local diagnosis — whereas exercises and knowledge concepts live in a common space across schools, meaning shared exercise representations let every client benefit from exercise-related knowledge learned elsewhere.

## Experimental Results

![Performance comparison on ASSIST2009](/assets/img/paper_results/yang2026fedcd.jpg){: .img-fluid .shadow-sm .rounded }

**Compared algorithms:** Five federated learning approaches &mdash; FedAvg, FedAtt, LoAdaBoost, F2MF, and PFedRec &mdash; under three base CD models (DINA, NCD, and KaNCD), plus GUM with HPFL, and the FedCD variants FedCD(FedAvg), FedCD(FedAtt), and FedCD<sub>per</sub>.

**Datasets:** Three real-world datasets with school-level client partitions &mdash; ASSIST2009 (21 schools / 3,180 students / 17,560 exercises / 123 concepts / 324,659 logs), ASSIST2012 (141 schools / 22,470 students / 52,447 exercises / 263 concepts / 2,570,541 logs), and SLP-Math (10 schools / 1,035 students / 544 exercises / 31 concepts / 47,816 logs) &mdash; under 60%/40%, 70%/30%, and 80%/20% train/test ratios, with every method run 10 times.

**Metrics:** Diagnosis ACC, RMSE, and AUC, together with group fairness (GF), client-accuracy standard deviation (STD<sub>ACC</sub>), worst-client ACC (WACC), and DOA for interpretability.

**Overall results:** FedCD achieves the best ACC/RMSE/AUC in most settings (e.g., it wins 27 out of 30 comparisons against FedAvg on ASSIST2009), and delivers the best client fairness on all three datasets — compared with FedAvg, it cuts GF from 0.167 / 0.121 / 0.146 down to 0.084 / 0.072 / 0.068, reduces STD<sub>ACC</sub> from 0.112 / 0.081 / 0.097 to 0.058 / 0.053 / 0.048, and raises WACC from 0.355 / 0.550 / 0.506 to 0.634 / 0.622 / 0.658. Client-wise analysis confirms the mechanism: on ASSIST2009 under NCD, schools with low correct-response rates (School 9: 0.291, School 20: 0.379) see their ACC jump from 35.46 / 41.09 (FedAvg) to 76.05 / 69.80 (FedCD), confirming both the diagnosis precision and the client fairness of the framework.
