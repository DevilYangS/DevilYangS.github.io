---
layout: about
title: About
permalink: /
subtitle: Associate Professor at <a href='https://cs.ahu.edu.cn/'>School of Computer Science and Technology</a>, <a href='https://www.ahu.edu.cn/'>Anhui University</a>

profile:
  align: right
  image: prof_pic.png
  image_circular: false # crops the image to make it circular
  more_info: >
    <p>School of Computer Science and Technology</p>
    <p>Anhui University</p>
    <p>Hefei, China</p>

selected_papers: true # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page

announcements:
  enabled: false # news block is included manually inside the content (above Education)
  scrollable: true # adds a vertical scroll bar if there are more than 3 news items
  limit: 5 # leave blank to include all the news in the `_news` folder

latest_posts:
  enabled: false
---

I work as an <b>Associate Professor</b> at the [BIMK Research Group](https://bimk.ahu.edu.cn/main.htm) in [School of Computer Science and Technology](https://cs.ahu.edu.cn/), Anhui University in China.

I graduated from [the School of Computer Science and Technology](https://cs.ahu.edu.cn/), Anhui University with a bachelor's degree and a doctoral degree. I was also a [Visiting Ph.D. student](https://pub.uni-bielefeld.de/person/371292748) at Bielefeld University, Germany in 2022.

My research interests include automated machine learning, neural architecture search, and evolutionary computation for smart education applications. I have authored/coauthored <b>50+ peer-reviewed papers</b>, with <b>30+ papers</b> published in prestigious IEEE Trans. (TNNLS, TEVC, TETCI, etc.) and top-tier conferences (NeurIPS, AAAI, IJCAI, KDD, SIGIR, etc.). I have received the National Scholarship for Postgraduate (2019), multiple best paper/poster awards at top conferences, and the Postdoctoral Fellowship Program (Grade B) of the China Postdoctoral Science Foundation.

<div class="scholar-strip" markdown="0">
  <a class="scholar-btn" href="https://scholar.google.com.hk/citations?user=arzbiNUAAAAJ&amp;hl=en" target="_blank" rel="noopener">
    <i class="ai ai-google-scholar"></i> Google Scholar
  </a>
  <a class="scholar-stat" href="https://scholar.google.com.hk/citations?user=arzbiNUAAAAJ&amp;hl=en" target="_blank" rel="noopener" title="Total citations on Google Scholar">
    <span class="v">{{ site.data.scholar_metrics.citations | default: "1,388" }}</span><span class="k">Citations</span>
  </a>
  <a class="scholar-stat" href="https://scholar.google.com.hk/citations?user=arzbiNUAAAAJ&amp;hl=en" target="_blank" rel="noopener" title="h-index on Google Scholar">
    <span class="v">{{ site.data.scholar_metrics.h_index | default: 22 }}</span><span class="k">h-index</span>
  </a>
  <a class="scholar-stat" href="https://scholar.google.com.hk/citations?user=arzbiNUAAAAJ&amp;hl=en" target="_blank" rel="noopener" title="i10-index on Google Scholar">
    <span class="v">{{ site.data.scholar_metrics.i10_index | default: 35 }}</span><span class="k">i10-index</span>
  </a>
</div>
<p class="scholar-note">Google Scholar metrics as of {{ site.data.scholar_metrics.last_updated | default: "Dec. 10, 2026" }} &middot; {{ site.data.scholar_metrics.citations_since | default: "1,363" }} citations since 2021. Auto-refreshed periodically.</p>

<div class="profile-links" markdown="0">
  <a class="profile-link" href="https://orcid.org/0000-0003-0837-5424" target="_blank" rel="noopener" title="ORCID iD: 0000-0003-0837-5424">
    <i class="ai ai-orcid"></i>ORCID
  </a>
  <a class="profile-link" href="https://dblp.org/pid/232/8063.html" target="_blank" rel="noopener" title="DBLP publication list">
    <i class="ai ai-dblp"></i>DBLP
  </a>
  <a class="profile-link" href="https://scholar.google.com.hk/citations?user=arzbiNUAAAAJ&amp;hl=en" target="_blank" rel="noopener" title="Google Scholar profile">
    <i class="ai ai-google-scholar"></i>Scholar
  </a>
  <a class="profile-link" href="https://github.com/DevilYangS" target="_blank" rel="noopener" title="GitHub">
    <i class="fa-brands fa-github"></i>GitHub
  </a>
  <a class="profile-link" href="mailto:yangshang0308@gmail.com" title="Email me">
    <i class="fa-solid fa-envelope"></i>Email
  </a>
  <a class="profile-link" href="{{ '/assets/pdf/CV-ShangshangYang.pdf' | relative_url }}" target="_blank" title="Curriculum Vitae (PDF)">
    <i class="fa-solid fa-file-pdf"></i>CV (PDF)
  </a>
</div>

<span class='anchor' id='news'></span>
<h2><a href="{{ '/news/' | relative_url }}" style="color: inherit">📰 News</a></h2>

{% include news.liquid limit=true %}

<span class='anchor' id='education'></span>
## 📖 Education
- **Ph.D.**: *Sep. 2017 - Dec. 2022*, Computer Science and Technology, Anhui University
- **Visiting Ph.D.**: *Mar. 2022 - Sep. 2022*, Bielefeld University, Germany
- **B.E.**: *Sep. 2013 - Jun. 2017*, Network Engineering, Anhui University

<span class='anchor' id='mambo'></span>
## 🚀 Mambo Research Group

<div class="mambo-intro" markdown="0">
  <a href="https://mambolab.cc/" target="_blank" rel="noopener" class="mambo-logo-link">
    <img src="{{ '/assets/img/mambo_logo.png' | relative_url }}" alt="Mambo Research Group logo" class="mambo-logo">
  </a>
  <p>
    I am a member of <a href="https://bimk.ahu.edu.cn/main.htm" target="_blank">BIMK</a> (Institute of Artificial Intelligence, Anhui University) and the leader of the <a href="https://mambolab.cc/" target="_blank" rel="noopener"><b>Mambo Research Group</b></a> (曼波课题组, <b>M</b>achine learning <b>A</b>ugmented <b>M</b>etaheuristics: <b>B</b>eyond <b>O</b>ptimization).
    The group focuses on <b>machine learning &amp; optimization</b> — including evolutionary computation, neural architecture search, and trustworthy intelligent education — and open-sources its work on
    <a href="https://github.com/MamboAuto" target="_blank" rel="noopener">GitHub <i class="fa-brands fa-github"></i></a>
    (e.g., <a href="https://github.com/MamboAuto/FedCD" target="_blank">FedCD</a>, whose paper is published in <a href="https://doi.org/10.1145/3860629" target="_blank"><i>ACM TOIS</i> 2026</a>, and <a href="https://github.com/MamboAuto/NeuroEA-RL" target="_blank">NeuroEA-RL</a>).
    Prospective students interested in these directions are welcome to reach out by email. More about the group on our <a href="https://mambolab.cc/" target="_blank" rel="noopener">homepage</a>.
  </p>
</div>

<span class='anchor' id='work-experience'></span>
## 💼 Work Experience
- **Associate Professor**: *Apr. 2026 - Present*, School of Computer Science and Technology, Anhui University
- **Research Assistant**: *Aug. 2025 - Apr. 2026*, School of Computer Science and Technology, Anhui University
- **Research Assistant**: *Jun. 2025 - Jul. 2025*, Hong Kong Polytechnic University
- **Postdoctoral Researcher**: *Mar. 2023 - May 2025*, School of Artificial Intelligence, Anhui University
- **Intern-researcher**: *Jul. 2021 - Aug. 2021*, Tencent Technology (Beijing) Co., Ltd

<span class='anchor' id='research-interest'></span>
## 💻 Research Interest
1. <em><strong><span style="color: blue; text-decoration: underline;">Trustworthy Intelligent Education</span></strong></em>
  - Generalized Cognitive Diagnosis (Fairness)
  - Interpretable Cognitive Diagnosis (Interpretability)
  - Federated Cognitive Diagnosis (Privacy)
  - Robust Cognitive Diagnosis (Robustness)
2. <em><strong><span style="color: blue; text-decoration: underline;">Automated X</span></strong></em>
  - Neural Architecture Search
  - Automatic Algorithm Design
  - Symbolic Regression
3. <em><strong><span style="color: blue; text-decoration: underline;">Evolutionary Multiobjective Optimization for 1️⃣ & 2️⃣</span></strong></em>
