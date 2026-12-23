---
layout: post
title: "DeepSeek, AI 훈련과 추론을 위한 고성능 분산 파일 시스템 3FS 공개"
date: 2026-12-23
categories: [AI, Tech]
tags: [AI, LLM, 트렌드, 기술블로그]


daily_source: "github_trending"
daily_title: "deepseek-ai/3FS"
daily_url: "https://github.com/deepseek-ai/3FS"
daily_image: "https://raw.githubusercontent.com/deepseek-ai/3FS/vnext/docs/images/3fs_architecture.png"
daily_keywords: []

---






## <i data-lucide="book-open"></i> arXiv 논문


<div class="digest-item" markdown="1">



<h3><a href="https://arxiv.org/abs/2612.34628" target="_blank">Self-Managing Agent Teams Achieve Collective Intelligence</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#Multi-Agent</span> 
</div>


기존 다중 에이전트 시스템은 설계자나 단일 오케스트레이터가 역할과 정보 흐름을 사전에 고정하여 장기 과제 수행에 한계를 보였습니다. 본 연구에서는 에이전트 팀이 스스로 작업을 분배하고 조직하는 자기 관리 방식을 도입하여 진정한 집단 지성을 구현합니다. 이를 통해 개별 에이전트가 단독으로 처리하기 어려운 복잡한 작업을 효율적으로 완수할 수 있음을 입증했습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 181</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.33656v1/figs/fire.png" alt="Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.33656" target="_blank">Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#Embedding</span> <span class="sub-tag">#Eval</span> 
</div>


현재 코드 검색 벤치마크는 유효한 대체 구현 코드들을 오답으로 잘못 처리하여 모델의 실제 성능을 과소평가하는 구조적 문제를 안고 있습니다. 대규모 검증 결과 관련성이 매우 높은 코드의 상당수가 기존 정답 레이블에서 누락되어 모델 간 성능 비교를 왜곡하는 것으로 나타났습니다. 이러한 평가 불일치 문제를 바로잡음으로써 코드 지능 시스템의 역량을 공정하고 안정적으로 측정할 수 있는 기반을 마련했습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 76</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.34550v1/figure1-results-overview.png" alt="Ichnia: From General to Medical Deep Research" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.34550" target="_blank">Ichnia: From General to Medical Deep Research</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  



심층 연구 에이전트는 다각적 검색을 통해 신뢰할 수 있는 정보를 종합해야 하며, 특히 의료 분야에서는 증거의 타당성과 임상 적용 가능성을 엄격히 평가해야 합니다. 본 논문에서는 일반 연구와 의료 연구에 특화된 심층 연구 에이전트 제품군인 Ichnia를 제안합니다. 두 에이전트는 문맥 압축 과정에서도 핵심 정보를 안정적으로 유지하여 정확한 의학적 의사결정과 지식 탐색을 돕습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 46</span> 


</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://arxiv.org/html/2612.34577v1/figures/cover.jpg" alt="LLScenes: A Dataset of High-Fidelity 3D Scenes Modeled Agentically from Real-World Scans" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://arxiv.org/abs/2612.34577" target="_blank">LLScenes: A Dataset of High-Fidelity 3D Scenes Modeled Agentically from Real-World Scans</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#Coding Agent</span> 
</div>


LLScenes는 실제 환경의 스캔 이미지로부터 자율 에이전트를 활용해 복원한 고품질 편집형 3D 장면 데이터셋입니다. 코딩 에이전트가 다각도 뷰에서 공간 구조를 추정하고 파이썬 코드를 작성하여 3D 기하 구조, 재질, 조명을 자동으로 구축합니다. 이렇게 생성된 장면은 원본 환경을 정밀하게 재현할 뿐만 아니라 다양한 물리 시뮬레이션의 기초 데이터로 활용될 수 있습니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 42</span> 


</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://arxiv.org/abs/2612.35234" target="_blank">Keep Moving, Robot</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#VLM</span> 
</div>


시각-언어 모델(VLM)은 관측 데이터와 자연어 명령을 바탕으로 로봇의 제어 명령을 직접 생성하는 에이전트로 주목받고 있습니다. 하지만 명령을 생성할 때마다 로봇이 멈춰 서서 다음 추론 결과를 기다리는 동기식 루프는 작업의 연속성을 심각하게 해칩니다. 본 연구는 이러한 지연 문제를 해결하여 로봇이 중간에 멈추지 않고 매끄럽게 동작을 이어가도록 돕는 새로운 제어 방식을 제시합니다.

<div class="item-meta">


<span class="meta-pill meta-hf"><i data-lucide="thumbs-up"></i> 41</span> 


</div>

</div>



---


## <i data-lucide="cpu"></i> Hugging Face Blog


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.35593" target="_blank">MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#GUI Agent</span> 
</div>


기존의 컴퓨터 제어 에이전트는 무거운 추론 과정과 턴 기반 방식 때문에 실시간 데스크톱 협업에 적용하기 어려웠습니다. MiniSkydive는 별도의 추가 학습 없이도 실시간 상호작용과 컴퓨터 사용을 지원하는 오픈소스 전이중 멀티모달 에이전트입니다. 이를 통해 사용자는 지연 없이 AI와 자연스럽게 소통하며 데스크톱 작업을 협업할 수 있습니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Chang Nie, Xiaoyu Liu, Yuhao Ji</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.35527" target="_blank">StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#Eval</span> 
</div>


긴 문맥 추론에서 쿼리 기반 KV 캐시 검색은 GPU 메모리를 절약하지만, 빈번한 데이터 로딩으로 인해 디코딩 지연이 크게 발생하는 한계가 있습니다. StrideKV는 검색된 KV 캐시를 주기적으로 재사용하여 대규모 배치 디코딩 환경에서의 병목 현상을 해결합니다. 결과적으로 긴 문맥 처리 시 시스템 오버헤드를 대폭 줄이고 전반적인 추론 속도를 효과적으로 가속합니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Bin Xiao, Yuanhao Guo, Li Yuan</span>
</div>

</div>


<div class="digest-item" markdown="1">



<h3><a href="https://huggingface.co/papers/2612.35519" target="_blank">OmegaLoop: Towards Scalable Deep Looping in Language Models</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  


<div class="sub-tags">
<span class="sub-tag">#Transformer</span> 
</div>


루프 트랜스포머는 파라미터를 추가하지 않고 연산 깊이를 늘릴 수 있지만, 반복 횟수가 늘어날수록 성능 향상 폭은 줄고 지연 시간만 늘어나는 문제가 있었습니다. OmegaLoop는 이러한 한계를 극복하여 루프 단계가 깊어질수록 신뢰성 있게 정확도가 향상되도록 설계된 기법입니다. 이를 통해 언어 모델의 연산 자원을 효율적으로 활용하면서 안정적인 모델 확장성을 확보할 수 있습니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> Jingbo Zhou, Huan Ma, Xinjiang Lu</span>
</div>

</div>



---


## <i data-lucide="credit-card"></i> 토스 기술블로그


<div class="digest-item" markdown="1">



<h3><a href="https://toss.tech/article/paper-zero-4" target="_blank">페이퍼 제로 #4: 스캐너에 올리면 끝, 버튼 한 번으로 OCR까지</a></h3>







기존에 직원이 스캔한 서류를 직접 찾아 업무 시스템에 등록하던 번거로운 방식을 개선하여, 시작 버튼 한 번으로 OCR 접수까지 자동 처리되도록 구현했습니다. 이를 통해 반복적인 수작업을 없애고 서류 처리 업무의 효율성과 속도를 크게 높였습니다.

<div class="item-meta">




<span class="meta-pill meta-author"><i data-lucide="user"></i> 토스</span>
</div>

</div>



---


## <i data-lucide="star"></i> GitHub Trending


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/google/GNM/main/assets/readme/gnm_logo.png" alt="google/GNM" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/google/GNM" target="_blank">google/GNM</a></h3>







구글이 공개한 매개변수 기반 인체 모델 및 시각 인지 기술 생태계 오픈소스 프로젝트입니다. 첫 단계인 'GNM Head'를 시작으로 사실적인 두부 및 인체 표현 기술을 지원합니다. 개발자와 연구자가 손쉽게 디지털 휴먼과 컴퓨터 비전 애플리케이션을 구축하도록 돕습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 2312 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/deepseek-ai/3FS/vnext/docs/images/3fs_architecture.png" alt="deepseek-ai/3FS" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/deepseek-ai/3FS" target="_blank">deepseek-ai/3FS</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="search"></i> 추론/검색</span> 
</div>




  

  



DeepSeek에서 대규모 AI 모델의 학습 및 추론 워크로드를 위해 개발한 고성능 분산 파일 시스템입니다. 대규모 인프라 환경에서 발생하는 I/O 병목 현상과 처리량 문제를 효과적으로 해결하도록 설계되었습니다. 대규모 데이터셋을 다루는 AI 연구 및 서비스 파이프라인의 효율을 극대화합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 568 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/kalil0321/reverse-api-engineer/main/assets/rae-desktop-demo.gif" alt="kalil0321/reverse-api-engineer" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/kalil0321/reverse-api-engineer" target="_blank">kalil0321/reverse-api-engineer</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  


<div class="sub-tags">
<span class="sub-tag">#AI Coding</span> 
</div>


웹사이트의 네트워크 동작을 역공학하여 타입이 정의된 API 클라이언트로 자동 변환해 주는 도구입니다. Claude Code, Codex, Cursor 등 다양한 AI 코딩 도구와 원활하게 연동됩니다. 복잡한 웹 서비스의 비공식 API를 추출하고 규격화된 코드를 생성할 때 매우 유용합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 324 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://raw.githubusercontent.com/sickn33/agentic-awesome-skills/main/apps/core-remote/plugin/assets/aas-logo.png" alt="sickn33/agentic-awesome-skills" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/sickn33/agentic-awesome-skills" target="_blank">sickn33/agentic-awesome-skills</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> <span class="category-tag"><i data-lucide="bot"></i> 에이전트</span> <span class="category-tag"><i data-lucide="code-2"></i> 개발 도구</span> 
</div>




  

  

  


<div class="sub-tags">
<span class="sub-tag">#MCP</span> <span class="sub-tag">#AI Coding</span> 
</div>


Claude Code, Cursor, Gemini CLI 등 주요 코딩 에이전트에서 즉시 사용할 수 있는 3,900개 이상의 재사용 가능한 AI 스킬 모음입니다. 로컬 스킬 카탈로그 탐색과 에이전트 주도형 스킬 선택, 실행 계획 미리보기 기능을 제공합니다. CLI, MCP, 플러그인 형태로 연동되어 에이전트의 작업 수행 능력을 대폭 확장합니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 828 today</span> 

</div>

</div>


<div class="digest-item has-thumb" markdown="1">


<div class="digest-thumb">
  <img src="https://opengraph.githubassets.com/auto/NVIDIA/garak" alt="NVIDIA/garak" loading="lazy" referrerpolicy="no-referrer">
</div>


<h3><a href="https://github.com/NVIDIA/garak" target="_blank">NVIDIA/garak</a></h3>


<div class="categories">
<span class="category-tag"><i data-lucide="brain"></i> 모델/아키텍처</span> 
</div>




  



NVIDIA에서 개발한 오픈소스 LLM 전용 보안 취약점 진단 및 스캐너 도구입니다. 프롬프트 인젝션, 데이터 유출, 환각 유발 등 모델의 다양한 보안 위협과 잠재적 약점을 자동으로 탐지합니다. LLM을 실제 상용 환경에 안전하게 배포하기 전에 체계적으로 견고성을 검증할 수 있습니다.

<div class="item-meta">



<span class="meta-pill meta-stars"><i data-lucide="star"></i> 1025 today</span> 

</div>

</div>



---



## <i data-lucide="bar-chart-3"></i> 오늘의 키워드

<div class="keywords">
<code>Agent</code> <code>GPT</code> <code>Retrieval</code> <code>Eval</code> <code>Vision</code> <code>Inference</code> <code>Multimodal</code> <code>LLM</code> <code>DeepSeek</code> <code>Claude</code> 
</div>