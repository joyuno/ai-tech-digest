---
layout: post
title: "motty — AI assistant와 MCP를 지원하는 Go 기반 원격 데스크톱 도구"
date: 2027-01-02
categories: [AI, Tech]
tags: [AI, LLM, 트렌드, 기술블로그]


daily_source: "github_trending"
daily_title: "t8y2/motty"
daily_url: "https://github.com/t8y2/motty"
daily_image: "https://raw.githubusercontent.com/t8y2/motty/main/assets/readme-hero.png"
daily_keywords: ["MCP"]

---






## <i data-lucide="book-open"></i> arXiv 논문


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.48821v1/01_realtime.png" alt="SkyCUA: Towards Real-Time Computer-Use Agents" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.48821" target="_blank">SkyCUA: Towards Real-Time Computer-Use Agents</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#VLM</span> 
</div>


기존 컴퓨터 제어 에이전트는 클릭 동작을 실행하기 전에 매번 추론 과정을 거치면서 지연 시간이 발생하는 한계가 있었습니다. SkyCUA는 고정된 백본을 공유하며 직접적인 행동 예측과 명시적 추론을 함께 학습하는 이중 속도 프레임워크를 제안합니다. 이를 통해 한 번의 연산만으로 신속하게 행동을 예측하고 느린 교사 모델의 지식을 증류하여 실시간에 준하는 반응 속도를 구현했습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 86</span> 


</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://arxiv.org/abs/2612.48633" target="_blank">Youtu-VL-GUI: A Compact GUI-Only Agent Toward High-Performance Computer Use</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#GUI Agent</span> 
</div>


Youtu-VL-GUI는 소형 모델 기반으로 오직 스크린샷과 마우스, 키보드만 사용하여 운영체제를 제어하는 오픈소스 GUI 에이전트입니다. 터미널 명령어를 사용하는 기존 방식 대신 사람이 컴퓨터를 조작하는 GUI 방식을 직접 채택하여 현실적인 조작 환경을 구축했습니다. 이를 바탕으로 경량화된 구조임에도 macOS, Windows, Ubuntu 등 다양한 플랫폼에서 높은 작업 수행 능력을 보여줍니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 46</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.39189v1/Figure_1.png" alt="MetaEnv: Learning to Build an Agent-Native World" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.39189" target="_blank">MetaEnv: Learning to Build an Agent-Native World</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  



기존 연구들이 AI 에이전트를 인간 세상에 적응시키는 데 초점을 맞췄다면, 이 연구는 환경 자체를 에이전트 친화적으로 최적화해야 한다는 역발상을 제시합니다. 이를 구현하기 위해 인간 중심의 상호작용 생태계를 AI 에이전트의 역량과 한계에 맞춰 변환하는 최적화 패러다임인 MetaEnv를 도입했습니다. 이 접근법은 에이전트가 복잡한 디지털 환경 속에서 더욱 효율적이고 안정적으로 작동할 수 있도록 돕습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 37</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.51192v1/img_framework.png" alt="DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.51192" target="_blank">DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="target"></i> 신뢰성/안전</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#Eval</span> 
</div>


DreamOne은 물리적 상호작용이 담긴 비디오를 상상하는 과정을 통해 로봇의 행동 예측 능력을 스스로 개선하는 통합 세계-행동 모델입니다. 성공적인 미래 비디오를 생성하도록 학습시키는 과정이 로봇의 실제 조작 성능 향상으로 직결된다는 점에 착안했습니다. 또한 생성된 비디오의 타당성은 멀티모달 방식으로 손쉽게 검증할 수 있어, 경험하지 못한 새로운 작업에 대한 일반화 성능을 대폭 강화합니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 36</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.49973v1/figure1.png" alt="ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.49973" target="_blank">ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  



ABForge는 연구 논문에서 특정 기법의 기여도를 검증하는 제거 실험을 LLM이 직접 설계할 수 있도록 지원하는 사후 학습 프레임워크입니다. 검증 대상을 정의하는 목표 식별 과정과 통제 변인을 고려한 실험 합성 과정을 두 가지 핵심 과제로 공식화했습니다. 이를 통해 논문 원문에서 기준 모델과 실험 프로토콜을 정밀하게 복원하며 인공지능의 과학적 실험 추론 능력을 크게 향상시킵니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 27</span> 


</div>

</div>



---


## <i data-lucide="cpu"></i> Hugging Face Blog


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.51192" target="_blank">DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="target"></i> 신뢰성/안전</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#Eval</span> 
</div>


이 연구는 세계-행동 모델이 비디오 기반의 물리 상호작용 지식을 로봇 행동으로 효과적으로 전이할 수 있도록 돕는 DreamOne 프레임워크를 제안합니다. 성공적인 미래 영상을 상상하게 하고 이를 멀티모달 방식으로 검증하여 행동 예측 능력을 자가 개선합니다. 이를 통해 이전에 학습하지 않은 새로운 작업에서도 로봇이 뛰어난 일반화 성능을 발휘하도록 지원합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Junyu Zhang, Mingtong Zhang, Runpei Dong</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.51119" target="_blank">It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#VLM</span> <span class="sub-tag">#VLA</span> 
</div>


비전-언어-행동 모델의 실패 사례에서 최적의 교정 행동을 학습하기 위한 사후 학습 방법론인 RoboITT를 제시합니다. 오류 발생 직전에 선제적으로 개입해 실패를 예방하고, 오류 발생 시점에는 반응적으로 개입해 복구하는 두 가지 개입 전략을 활용합니다. 이를 통해 시뮬레이션과 실제 로봇 환경 모두에서 실패 상황을 효과적으로 극복하는 제어 능력을 기릅니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Zengyi Wo, Yukang Cao, Shiyu Zhang</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.51060" target="_blank">ARM-FAT: Adaptive veRtex Mixup Federated Adversarial Training Against Adversarial Attacks</a></h3>







연합학습은 데이터 프라이버시를 보호하는 장점이 있지만, 분산 환경 특성상 적대적 공격에 취약하다는 한계가 있습니다. 본 연구에서는 이러한 보안 취약점을 해결하기 위해 적응형 버텍스 믹스업을 적용한 연합 적대적 훈련 기법인 ARM-FAT를 제안합니다. 이 기법은 분산 데이터 환경의 안전성을 유지하면서도 다양한 적대적 공격에 대한 모델의 방어 성능을 대폭 강화합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Eyüpcan Çelik, Mehmet Kemal Güllü</span>
</div>

</div>



---


## <i data-lucide="star"></i> GitHub Trending


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://res.cloudinary.com/total-typescript/image/upload/v1777382277/skill-repo-light_2x.png" alt="mattpocock/skills" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/mattpocock/skills" target="_blank">mattpocock/skills</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  



실제 현업 엔지니어들을 위한 AI 에이전트 스킬 및 워크플로를 모아놓은 오픈소스 저장소입니다. 저자의 실제 에이전트 디렉터리에서 엄선한 실용적인 설정과 노하우를 담고 있어 개발 자동화에 큰 도움을 줍니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 1051 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/t8y2/motty/main/assets/readme-hero.png" alt="t8y2/motty" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/t8y2/motty" target="_blank">t8y2/motty</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#MCP</span> 
</div>


SSH, SFTP, 포트 포워딩, VNC 및 RDP 원격 접속과 AI 어시스턴트 기능을 하나의 창에 통합한 올인원 데스크톱 앱입니다. 웹뷰 없이 Go 언어로 구현되어 가볍고 빠르며, Docker를 통해 브라우저 환경에서도 간편하게 구동할 수 있습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 124 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/AlexsJones/llmfit/main/assets/demo.gif" alt="AlexsJones/llmfit" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/AlexsJones/llmfit" target="_blank">AlexsJones/llmfit</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  



사용자의 PC 및 서버 하드웨어 사양에서 원활히 실행되는 최적의 모델을 단 하나의 명령어로 찾아주는 유용한 도구입니다. 수백 개 이상의 오픈소스 모델과 제공업체를 대조하여 로컬 환경에 적합한 LLM을 손쉽게 선별해 줍니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 45 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/KeygraphHQ/shannon/main/assets/shannon-demo.gif" alt="KeygraphHQ/shannon" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/KeygraphHQ/shannon" target="_blank">KeygraphHQ/shannon</a></h3>







웹 애플리케이션과 API를 자동으로 점검하는 인공지능 기반 침투 테스트 도구입니다. 소스 코드를 면밀히 분석해 공격 경로를 탐지하고 실제 모의 공격을 수행하여 배포 전 취약점을 사전에 검증합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 444 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/soxoj/maigret/main/static/report_alexaimephotography_html_screenshot.png" alt="soxoj/maigret" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/soxoj/maigret" target="_blank">soxoj/maigret</a></h3>







사용자 아이디 하나만 입력하면 3만 개 이상의 웹사이트를 추적하여 특정 인물의 디지털 프로필을 수집하는 오픈소스 도구입니다. 인터넷 전반에 흩어져 있는 계정 활동과 흔적을 종합 분석하여 상세한 보고서 형태로 제공합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 684 today</span> 

</div>

</div>



---



## <i data-lucide="bar-chart-3"></i> 오늘의 키워드

<div class="keywords">
<code>Vision</code> <code>Agent</code> <code>AI Agent</code> <code>Multimodal</code> <code>Grounding</code> <code>Eval</code> <code>LLM</code> <code>MCP</code> 
</div>