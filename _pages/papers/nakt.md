---
layout: paper
permalink: /papers/nakt/
nav: false
paper_title: "Improving Knowledge Tracing Robustness: A Noise-Agnostic Hierarchical Fusion Modeling Approach"
authors:
  - name: Ziwen Wang
  - name: Shangshang Yang
    me: true
    star: true
  - name: Xiaoshan Yu
  - name: Haiping Ma
  - name: Xingyi Zhang
affiliation: "IEEE Transactions on Computational Social Systems, 2026"
venue: "TCSS 2026"
teaser: /assets/img/publication_preview/wang2026robustkt.jpg
buttons:
  - label: PDF
    url: /assets/pdf/wang2026robustkt.pdf
    icon: "fa fa-file-pdf pr-1"
  - label: Paper
    url: https://ieeexplore.ieee.org/document/11862151
    icon: "fa fa-file-pdf pr-1"
  - label: Code
    url: https://github.com/AhuTwelve/NAKT
    icon: "fab fa-github pr-1"
  - label: Homepage
    url: /
    icon: "fa fa-home pr-1"
abstract: >
  Accurately modeling latent human states from evolving behavioral interaction sequences is a
  fundamental problem in computational social systems. In online education, a representative
  computational social system, this problem arises as knowledge tracing (KT), which aims to infer
  students' evolving knowledge states from their exercise-response histories. Existing methods
  primarily focus on model design for improving predictive performance, but often overlook the
  robustness issue caused by inconsistencies between students' response changes and latent
  proficiency-state changes. In real-world educational data, such inconsistencies often arise from
  naturally occurring noise, such as biases, errors, or inaccurate labels, whose sources, types, and
  intensities are usually unknown, forming a noise-agnostic setting. To tackle this problem, we propose
  a novel Noise-Agnostic hierarchical fusion modeling approach for Knowledge Tracing, named NAKT, to
  improve the robustness of the model against natural noise. Specifically, we first employ a specially
  designed difficulty window to aggregate representations of exercise and concept difficulty, thereby
  effectively reducing the impact of noise on local modeling by decreasing noise sensitivity.
  Subsequently, we design an adaptive noise-agnostic suppressor, which adaptively prunes student
  interactions irrelevant to the subsequent prediction task, resulting in a sparse and clean attention
  distribution. This approach significantly purifies the dependency relations between student
  interactions. Then, we conduct state modeling at three levels: immediate feedback on exercise-solving
  ability, concept complexity, and long-term knowledge retention. The strong complementary effects
  among these three levels enable a more comprehensive capture of students' learning states, thereby
  enhancing the model's robustness against complex and diverse natural noise. Extensive experiments on
  four real-world educational datasets clearly demonstrate the effectiveness of the proposed NAKT model.
bibtex: >-
  @article{wang2026robustkt,
    title   = {Improving Knowledge Tracing Robustness: A Noise-Agnostic Hierarchical Fusion Modeling Approach},
    author  = {Wang, Ziwen and Yang*, Shangshang and Yu, Xiaoshan and Ma, Haiping and Zhang, Xingyi},
    journal = {IEEE Transactions on Computational Social Systems},
    year    = {2026},
    doi     = {10.1109/TCSS.2026.3763043}
  }
---

## Contributions

- Identifies the **robustness issue of knowledge tracing** caused by the inconsistency between students' response changes and latent proficiency-state changes, and formulates it as a **noise-agnostic setting** where the sources, types, and intensities of natural noise are unknown.
- Proposes **NAKT**, which combines a **difficulty estimation window** (smoothing local exercise/concept difficulty representations to reduce noise sensitivity), an **adaptive noise-agnostic suppressor** (pruning interactions irrelevant to the next prediction to obtain a sparse and clean attention distribution), and **hierarchical state modeling** at three levels.
- Models knowledge states hierarchically as **ESKS** (exercise-solving knowledge state), **CCKS** (concept complexity knowledge state), and **CKRS** (cognitive knowledge retention state), fusing them for stable next-response prediction.
- Validates robustness under both **simulated natural noise** (3%–12% noise ratios) and **adversarial noise** (FGM / FGSM / PGD), and reports a computational-cost analysis against representative KT models.

## Method

![Overview of NAKT](/assets/img/paper_method/wang2026robustkt.jpg){: .img-fluid .shadow-sm .rounded }

The framework consists of four parts. (1) Potentially noisy learning interactions are represented as exercise, concept, and response sequences. (2) The **difficulty estimation window** slides over the raw difficulty series of exercises and concepts, aggregating the representations inside the window by mean-pooling so that local difficulty estimates become smooth and less sensitive to noisy responses. (3) The **adaptive noise-agnostic suppressor** uses multi-head attention to produce a score matrix, blocks causal dependencies, and learns a binary adaptive mask that keeps strong dependencies while pruning weak or irrelevant ones, yielding a sparse and clean attention distribution. (4) Three complementary knowledge states — **ESKS** (immediate exercise-solving ability), **CCKS** (concept complexity / generalization ability), and **CKRS** (long-term knowledge retention, with knowledge acquisition and decay driven by the interval-time embedding) — are fused hierarchically to predict the next response.

## Experimental Results

![Main experimental results](/assets/img/paper_results/wang2026robustkt.jpg){: .img-fluid .shadow-sm .rounded }

**Compared algorithms:** Fourteen knowledge tracing models — DKT, DKT+Forgetting, SAKT, AKT, GIKT, HawkesKT, ATKT, DIMKT, CL4KT, DTransformer, QIKT, HD-KT, and DenoiseKT.

**Datasets:** Four real-world educational datasets — ASSIST09 (5.7k students / 16.9k exercises / 110 concepts / 324.5k interactions), ASSIST12 (41.5k / 50.9k / 245 / 2,612.5k), Slepemapy.cz (147.5k / 2.9k / 1,458 / 9,781.3k), and SLP-Math (8.5k / 0.2k / 40 / 582.6k).

**Metrics:** ACC, AUC, and RMSE.

**Overall results:** NAKT achieves the best ACC/AUC/RMSE on all four datasets, with statistically significant improvements over the strongest baseline — e.g., 0.8278 AUC on ASSIST09, 0.8260 on ASSIST12, 0.8307 on Slepemapy.cz, and 0.9270 on SLP-Math (versus 0.9172 for DenoiseKT). Under simulated noise its AUC decline rates are the lowest or near-lowest across all datasets (e.g., only 2.23% at a 12% noise ratio on ASSIST09 versus 3.00% for CL4KT and 7.72% for DKT), and it also stays robust under adversarial noise. Ablation studies show that removing the adaptive noise-agnostic suppressor causes the largest performance drop, while the computational-cost analysis shows that NAKT needs only 0.0475 GFLOPs per forward pass — about 14.5× and 7.8× cheaper than AKT (0.6873 GFLOPs) and DTransformer (0.3702 GFLOPs), respectively.
