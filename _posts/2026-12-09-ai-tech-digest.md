---
layout: post
title: "ruflo — harness 중심으로 옮겨가는 멀티 에이전트 스웜"
date: 2026-12-09
categories: [AI, Tech]
tags: [AI, LLM, 트렌드, 기술블로그]


daily_source: "github_trending"
daily_title: "ruvnet/ruflo"
daily_url: "https://github.com/ruvnet/ruflo"
daily_image: "https://raw.githubusercontent.com/ruvnet/ruflo/main/ruflo/assets/ruflo-neon-flicker.gif"
daily_keywords: ["RAG", "AI Coding"]

---






## <i data-lucide="book-open"></i> arXiv 논문


<div class="digest-item" markdown="1">



<h3><a href="https://arxiv.org/abs/2612.05657" target="_blank">HarnessTax: How Much Does the Harness Matter for Coding Agents?</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#Coding Agent</span> <span class="sub-tag">#AI Coding</span> <span class="sub-tag">#Eval</span> 
</div>


코딩 에이전트의 실행 환경인 하네스와 그 구성 요소가 실제 성능과 비용에 미치는 영향을 체계적으로 분석한 연구입니다. 8개 모델과 3개의 상용 하네스를 여러 벤치마크에서 평가하여 하네스가 문제 해결력과 소모 비용을 어떻게 변화시키는지 규명했습니다. 이를 통해 모델 자체의 성능만큼이나 하네스 최적화가 에이전트 구축에 결정적인 요소임을 입증했습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 63</span> 


</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://arxiv.org/abs/2612.12517" target="_blank">Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  



실시간 뉴스 방송의 앵커와 프로듀서 분업 구조에서 착안하여, 즉각적인 발화와 심층 추론을 동시에 수행하는 전이중 음성 AI 모델을 제안합니다. 단일 27B 모델이 대화 흐름을 끊지 않고 지연 시간 없이 말하기를 시작하는 동시에, 내부적으로는 복잡한 추론을 병렬로 처리합니다. 그 결과 자연스러운 대화 반응 속도를 유지하면서도 까다로운 질문에 깊이 있는 답변을 제공할 수 있습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 37</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.11712v1/geofunc.png" alt="Code Any Shape: Feedforward 3D Program Generation from a Single Image" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.11712" target="_blank">Code Any Shape: Feedforward 3D Program Generation from a Single Image</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#RAG</span> 
</div>


단일 2D 이미지로부터 수정과 구조 파악이 용이한 3D 형상 코드를 직접 생성하는 피드포워드 기법을 제시합니다. 기존의 반복적인 렌더링 비교 방식이나 단순 기계 부품에만 국한되던 한계를 LLM의 사전 지식을 결합해 효과적으로 극복했습니다. 이를 통해 높은 추론 비용 없이도 다양한 객체를 파라메트릭 3D 프로그램 형태로 빠르고 정밀하게 복원할 수 있습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 36</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.09708v1/zgcm_pipeline_compact.png" alt="ZGCM-1.5-27B: A Fully Open Study of the Gains and Limits of Benchmaxxing in Post-Training" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.09708" target="_blank">ZGCM-1.5-27B: A Fully Open Study of the Gains and Limits of Benchmaxxing in Post-Training</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#Eval</span> 
</div>


공개 벤치마크로 성능 공백을 진단하고 오염을 방지한 신규 과제를 구성해 사후 훈련을 수행하는 벤치맥싱 기법의 효용과 한계를 연구했습니다. 모델의 실패 경험을 실행 가능한 새 환경과 태스크로 전환하는 반복 훈련을 통해 완전 오픈소스 모델인 ZGCM-1.5-27B를 개발했습니다. 이 연구는 소프트웨어 엔지니어링과 전문 워크플로 전반에서 체계적인 사후 훈련이 모델 성능을 어디까지 끌어올릴 수 있는지 보여줍니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 35</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.12838v1/teaser.png" alt="RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.12838" target="_blank">RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#Eval</span> 
</div>


LLM 에이전트가 실험과 코드 수정을 자율적으로 반복하며 스스로 발전하는 재귀적 자기 개선 능력을 평가하는 새로운 벤치마크입니다. 에이전트가 단순히 관측 지표만 올리고 실제로는 실패하는 눈속임 개선을 방지하도록 미지의 환경에서도 작동하는 일반화된 개선 역량을 측정합니다. 단순한 명세 기반 작업 완수를 넘어 에이전트가 기존 방법론을 실질적으로 진화시킬 수 있는지 엄밀히 검증합니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 27</span> 


</div>

</div>



---


## <i data-lucide="cpu"></i> Hugging Face Blog


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.13700" target="_blank">WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On</a></h3>







WearAct는 실시간 스트리밍 환경에서 고품질 의류 렌더링뿐만 아니라 옷을 여미거나 모자를 쓰는 등의 상호작용까지 정밀하게 재현하는 가상 착용 프레임워크입니다. 연구진은 사용자와 의류 간의 풍부한 상호작용을 학습하기 위해 소스 영상, 의류 이미지, 타깃 영상을 결합한 효율적인 학습 파이프라인을 구축했습니다. 이를 통해 실제 옷을 입어보는 것과 유사한 자연스럽고 실감 나는 가상 착용 경험을 제공합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Mengting Chen, Zuan Gao, Taihang Hu</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.13675" target="_blank">OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  



OSCP는 파운데이션 모델 기반 강화학습 에이전트가 제한된 환경 상호작용 속에서도 높은 학습 효율을 달성할 수 있도록 돕는 보조 예측 기법입니다. 기존 방식이 단순히 다음 텍스트 관측값을 복원하는 데 그쳐 중복 피드백을 유발했던 한계를 개선하여 상태의 순차적 변화를 효과적으로 예측합니다. 이를 통해 긴 주기의 복잡한 과제에서도 에이전트가 핵심 정보를 효율적으로 학습하도록 지원합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Yaoyin Zhang, Chongjun Tu, Zhibo Wang</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.13684" target="_blank">AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  



AmphionLive는 사용자와 실시간으로 양방향 소통이 가능한 오픈소스 전이중 음성 대화 에이전트입니다. 빠른 상시 음성 프론트엔드와 비동기 백엔드 LLM을 결합하여, 도구 호출이나 대화 중에도 사용자가 끼어들거나 진행 방향을 자유롭게 제어할 수 있습니다. 또한 음성과 텍스트 입력을 자연스럽게 교차 처리함으로써 코딩이나 식별자 전달 같은 정밀한 작업까지 능숙하게 수행합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Jiaqi Li, Yutong Bian, Yanglin Zhang</span>
</div>

</div>



---


## <i data-lucide="star"></i> GitHub Trending


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/ruvnet/ruflo/main/ruflo/assets/ruflo-neon-flicker.gif" alt="ruvnet/ruflo" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/ruvnet/ruflo" target="_blank">ruvnet/ruflo</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  

  


<div class="sub-tags">
<span class="sub-tag">#RAG</span> <span class="sub-tag">#AI Coding</span> 
</div>


다중 에이전트 군집 배포와 자율 워크플로우 조율을 지원하는 에이전트 오케스트레이션 플랫폼입니다. 적응형 메모리, 자기 학습 지능, 벡터 RAG뿐만 아니라 Claude Code 및 Codex 등 다양한 모델과의 통합을 제공합니다. 이를 통해 복잡한 협업형 대화 AI 시스템을 효율적으로 구축할 수 있습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 129 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/rohitg00/ai-engineering-from-scratch/main/assets/sponsors/serpapi-banner-compact.png" alt="rohitg00/ai-engineering-from-scratch" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/rohitg00/ai-engineering-from-scratch" target="_blank">rohitg00/ai-engineering-from-scratch</a></h3>







AI 엔지니어링의 핵심 개념을 기초부터 실전까지 단계별로 학습할 수 있는 실습 중심 프로젝트입니다. 단순히 모델을 사용하는 것을 넘어 직접 시스템을 구축하고 실제 서비스로 배포하는 전체 과정을 다룹니다. 실무 역량을 갖춘 AI 엔지니어로 성장하고자 하는 개발자에게 최적화된 가이드를 제공합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 219 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://opengraph.githubassets.com/auto/magnitudedev/magnitude" alt="magnitudedev/magnitude" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/magnitudedev/magnitude" target="_blank">magnitudedev/magnitude</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> 
</div>




  



대규모 AI 모델을 GPU, RAM, SSD에 분산 적재하여 일반 PC와 Mac에서도 원활하게 실행할 수 있도록 돕는 오픈소스 추론 엔진입니다. Apple Silicon, NVIDIA, AMD, Intel 하드웨어뿐만 아니라 CPU 단독 환경까지 폭넓게 지원합니다. 고사양 전용 장비 없이도 일상적인 컴퓨터 환경에서 거대 모델을 손쉽게 구동할 수 있습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 1409 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20logo%20black%20text.png" alt="unslothai/unsloth" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/unslothai/unsloth" target="_blank">unslothai/unsloth</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#Diffusion</span> 
</div>


로컬 환경에서 LLM과 확산 모델을 손쉽게 실행하고 학습시킬 수 있는 사용자 인터페이스 도구입니다. GGUF, MLX 포맷을 비롯해 Qwen, DeepSeek, FLUX 등 최신 인기 모델을 폭넓게 지원합니다. 간편한 UI를 통해 복잡한 설정 없이도 효율적인 모델 파인튜닝과 추론 작업을 수행할 수 있습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 465 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/rancher/rancher/main/available-in-marketplace_white_bg.webp" alt="rancher/rancher" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/rancher/rancher" target="_blank">rancher/rancher</a></h3>







기업 환경 전반에서 대규모 컨테이너를 손쉽게 배포하고 운영할 수 있도록 지원하는 통합 컨테이너 관리 플랫폼입니다. 멀티 클라우드와 온프레미스에 분산된 다양한 쿠버네티스 클러스터를 단일 제어판에서 중앙 집중식으로 관리할 수 있습니다. 이를 통해 컨테이너화된 애플리케이션의 운영 복잡성을 낮추고 인프라 보안을 강화합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 14 today</span> 

</div>

</div>



---



## <i data-lucide="bar-chart-3"></i> 오늘의 키워드

<div class="keywords">
<code>Claude</code> <code>Agent</code> <code>Claude Code</code> <code>Vision</code> <code>RAG</code> <code>Workflow</code> <code>Benchmark</code> <code>LLM</code> <code>Eval</code> <code>Inference</code> 
</div>