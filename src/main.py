#!/usr/bin/env python3
"""
AI Tech Digest - Main Entry Point

매일 AI 기술 트렌드를 수집, 요약하여 Jekyll 블로그 포스팅
"""

import os
import sys
import json
import yaml
import argparse
from datetime import datetime
from pathlib import Path

# 모듈 경로 추가
sys.path.insert(0, str(Path(__file__).parent))

# Collectors
from collectors.arxiv_collector import ArxivCollector
from collectors.huggingface_collector import HuggingFaceCollector
from collectors.twitter_collector import TwitterCollector
from collectors.toss_collector import TossCollector
from collectors.musinsa_collector import MusinsaCollector
from collectors.github_trending_collector import GitHubTrendingCollector
from collectors.aiweekly_collector import AIWeeklyCollector

# Processors
from processors.ontology_classifier import OntologyClassifier
from processors.openrouter_summarizer import OpenRouterSummarizer

# Publishers
from publishers.jekyll_publisher import JekyllPublisher

# Utils
from utils.dedup_tracker import DedupTracker
from utils.publish_date import resolve_publish_date

# 중복 방지 대상 소스 (최신순 정렬 소스들)
DEDUP_SOURCES = ["toss", "musinsa", "aiweekly"]


def load_config():
    """설정 파일 로드"""
    config_dir = Path(__file__).parent.parent / "config"

    with open(config_dir / "sources.yaml", "r", encoding="utf-8") as f:
        sources_config = yaml.safe_load(f)

    with open(config_dir / "ontology.yaml", "r", encoding="utf-8") as f:
        ontology_config = yaml.safe_load(f)

    return sources_config, ontology_config


def collect_all_sources(sources_config: dict, dedup_tracker: DedupTracker = None) -> dict:
    """모든 소스에서 데이터 수집"""
    collectors = {
        "arxiv": ArxivCollector,
        "huggingface": HuggingFaceCollector,
        "twitter": TwitterCollector,
        "toss": TossCollector,
        "musinsa": MusinsaCollector,
        "github_trending": GitHubTrendingCollector,
        "aiweekly": AIWeeklyCollector,
    }

    collected_data = {}
    total_items = 0

    for source_name, collector_class in collectors.items():
        source_cfg = sources_config["sources"].get(source_name, {})
        if source_cfg.get("enabled", False):
            print(f"📥 수집 중: {source_name}")
            try:
                collector = collector_class(source_cfg)
                items = collector.collect()

                # 중복 방지 대상 소스는 필터링
                if dedup_tracker and source_name in DEDUP_SOURCES:
                    original_count = len(items)
                    items = dedup_tracker.filter_new_items(source_name, items)
                    if original_count > len(items):
                        print(f"   🔄 중복 제거: {original_count - len(items)}개 스킵")

                    # 새 항목 기록
                    if items:
                        urls = [item.get("url", "") for item in items if item.get("url")]
                        dedup_tracker.mark_collected(source_name, urls)

                collected_data[source_name] = items
                total_items += len(items)
                print(f"   ✓ {len(items)}개 수집 완료")
            except Exception as e:
                print(f"   ⚠️ 수집 실패: {e}")
                collected_data[source_name] = []
        else:
            print(f"⏭️ 스킵: {source_name} (비활성화)")

    print(f"\n📊 총 {total_items}개 항목 수집")
    return collected_data


def save_output(data: dict, output_dir: Path, filename: str):
    """결과를 파일로 저장"""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / filename

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)

    print(f"💾 저장됨: {output_path}")


def parse_args():
    parser = argparse.ArgumentParser(description="AI Tech Digest (daily)")
    parser.add_argument(
        "--date", default=None,
        help="발행 날짜 고정 (YYYY-MM-DD). 없으면 예약 슬롯(지연 보정) 기준",
    )
    parser.add_argument(
        "--force", action="store_true",
        help="같은 날짜 글이 이미 있어도 재발행",
    )
    return parser.parse_args()


def main():
    """메인 실행 함수"""
    args = parse_args()
    start_time = datetime.now()

    # 발행 날짜는 '실행 시각'이 아니라 '예정 슬롯' 기준 (예약 실행 지연 보정)
    publish_date = resolve_publish_date(
        event_name=os.environ.get("GITHUB_EVENT_NAME", ""),
        override=args.date,
    )
    today = publish_date

    print("=" * 60)
    print("🚀 AI Tech Digest 시작")
    print(f"📅 발행 날짜: {today} (실행 시각 {start_time.strftime('%Y-%m-%d %H:%M:%S')})")
    print(f"🔁 재발행(force): {args.force}")
    print("=" * 60)

    # 출력 디렉토리 설정
    output_dir = Path(__file__).parent.parent / "output" / today

    try:
        # 1. 설정 로드
        print("\n📂 설정 로드...")
        sources_config, ontology_config = load_config()
        print("   ✓ 설정 로드 완료")

        # 2. 데이터 수집
        print("\n" + "=" * 60)
        print("📥 데이터 수집")
        print("=" * 60)

        # 중복 방지 트래커 초기화
        gh_token = os.environ.get("GH_PAT")
        dedup_tracker = None
        if gh_token:
            jekyll_config = sources_config.get("output", {}).get("jekyll", {})
            dedup_tracker = DedupTracker(
                gh_token=gh_token,
                repo=jekyll_config.get("repo", "joyuno/ai-tech-digest"),
                branch=jekyll_config.get("branch", "gh-pages")
            )
            print("  🔄 중복 방지 트래커 활성화")

        collected_data = collect_all_sources(sources_config, dedup_tracker)

        # 중복 방지 이력 저장
        if dedup_tracker:
            dedup_tracker.save()

        # 수집 결과 저장
        save_output(collected_data, output_dir, "collected_data.json")

        # 수집된 데이터가 없으면 발행할 것이 없다 — 조용히 성공한 것처럼 끝내지 않는다.
        total_items = sum(len(items) for items in collected_data.values())
        if total_items == 0:
            print("\n❌ 수집된 데이터가 없습니다. 발행할 글이 없으므로 실패로 종료합니다.")
            sys.exit(1)

        # 3. 온톨로지 분류
        print("\n" + "=" * 60)
        print("🏷️ 온톨로지 분류")
        print("=" * 60)
        classifier = OntologyClassifier(ontology_config)
        classified_data = classifier.classify_all(collected_data)

        # 분류 통계
        for source, items in classified_data.items():
            categorized = sum(1 for item in items if item.get("categories"))
            print(f"   {source}: {len(items)}개 중 {categorized}개 분류됨")

        # 상위 키워드 추출
        top_keywords = classifier.get_top_keywords(classified_data, top_n=10)
        print(f"\n   🔑 상위 키워드: {', '.join(top_keywords[:5])}")

        # 4. AI 요약 (OpenRouter + gemini-2.5-pro)
        print("\n" + "=" * 60)
        print("✨ AI 요약 생성 (OpenRouter)")
        print("=" * 60)

        summary_model = (
            sources_config.get("openrouter", {}).get("model")
            or sources_config.get("gemini", {}).get("model")  # 구설정 호환
            or "google/gemini-2.5-flash"
        )
        print(f"   모델: {summary_model}")

        summarizer = OpenRouterSummarizer(
            api_key=os.environ.get("OPENROUTER_API_KEY"),
            model=summary_model,
        )

        # JekyllPublisher 를 먼저 만들어서 (a) 최근 N일 대표 title 을 가져와
        # 중복 페널티(scoring.seen_titles) 에 먹이고, (b) 마지막 publish 단계에서
        # 같은 인스턴스를 재사용한다. 토큰 없으면 페널티 미적용으로 진행.
        gh_token = os.environ.get("GH_PAT")
        jekyll = None
        seen_titles = set()
        if gh_token:
            jekyll_config = sources_config.get("output", {}).get("jekyll", {})
            jekyll = JekyllPublisher(
                gh_token=gh_token,
                repo=jekyll_config.get("repo", "joyuno/ai-tech-digest"),
                branch=jekyll_config.get("branch", "gh-pages"),
            )
            try:
                seen_titles = jekyll.fetch_recent_daily_titles(days=14, base_date=today)
                if seen_titles:
                    print(f"   📜 최근 14일 대표 {len(seen_titles)}개 로드 — 중복 페널티 활성")
            except Exception as e:
                print(f"   ⚠️ 최근 대표 로드 실패 ({e}) — 페널티 미적용 진행")

        summary = summarizer.summarize(
            classified_data, seen_titles=seen_titles, date=today
        )
        summary["top_keywords"] = top_keywords

        # 요약 결과 저장
        save_output(summary, output_dir, "summary.json")

        # 5. Jekyll 블로그 포스팅
        print("\n" + "=" * 60)
        print("📝 Jekyll 블로그 포스팅")
        print("=" * 60)

        if jekyll:
            if not jekyll.publish(summary, force=args.force):
                print("   ❌ Jekyll 포스팅 실패")
                sys.exit(1)
            print("   ✓ Jekyll 포스팅 처리 완료")
        else:
            print("   ⏭️ 스킵 (GitHub 토큰 없음)")
            sys.exit(1)

        # 완료
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        print("\n" + "=" * 60)
        print("✅ AI Tech Digest 완료!")
        print(f"⏱️ 소요 시간: {duration:.1f}초")
        print(f"📊 처리 항목: {total_items}개")
        print(f"📁 출력 디렉토리: {output_dir}")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
