"""Jekyll 블로그 발행기"""

import base64
import re
import requests
from typing import Dict, Any, Set
from pathlib import Path
from jinja2 import Template
from datetime import datetime, timedelta


class JekyllPublisher:
    """GitHub API를 통한 Jekyll 블로그 포스트 발행"""

    def __init__(self, gh_token: str, repo: str, branch: str = "gh-pages"):
        self.gh_token = gh_token
        self.repo = repo  # "owner/repo" 형식
        self.branch = branch
        self.api_base = f"https://api.github.com/repos/{repo}/contents"

    def fetch_recent_daily_titles(self, days: int = 14, base_date: str = None) -> Set[str]:
        """최근 N일치 게시된 representative title 모음 (오늘 제외).

        scoring.select_representative 의 seen_titles 인자로 그대로 넘기면
        과거 며칠 대표였던 항목이 또 1순위로 뽑히는 것을 방지한다.
        네트워크/파싱 실패는 무시하고 부분 결과라도 반환 — 페널티 일부 적용이
        '전혀 미적용' 보다 낫다. raw.githubusercontent.com 은 공개 repo 면 토큰 불필요.

        base_date 는 발행 날짜(YYYY-MM-DD). 주지 않으면 지금 KST 날짜 기준.
        """
        seen: Set[str] = set()
        try:
            today = (datetime.strptime(base_date, "%Y-%m-%d").date()
                     if base_date else datetime.now().date())
        except ValueError:
            today = datetime.now().date()
        base = f"https://raw.githubusercontent.com/{self.repo}/{self.branch}/_posts"
        for i in range(1, max(1, days) + 1):
            d = today - timedelta(days=i)
            url = f"{base}/{d.isoformat()}-ai-tech-digest.md"
            try:
                r = requests.get(url, timeout=5)
                if r.status_code != 200:
                    continue
                title = self._extract_daily_title(r.text)
                if title:
                    seen.add(title)
            except Exception:
                continue
        return seen

    @staticmethod
    def _extract_daily_title(content: str) -> str:
        """Jekyll frontmatter 에서 daily_title 값만 뽑아낸다 (간단 파서)."""
        if not content.startswith("---"):
            return ""
        end = content.find("\n---", 3)
        if end == -1:
            return ""
        for line in content[3:end].split("\n"):
            m = re.match(r'\s*daily_title\s*:\s*(.+?)\s*$', line)
            if not m:
                continue
            value = m.group(1).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
                value = value[1:-1]
            return value
        return ""

    def _post_path(self, date: str) -> str:
        return f"_posts/{date}-ai-tech-digest.md"

    def file_exists(self, path: str) -> bool:
        """발행 브랜치에 해당 파일이 이미 있는지.

        확인 실패(네트워크/권한)는 '없음'으로 처리해 발행을 막지 않는다 —
        이 경우에만 기존 동작(같은 날짜 덮어쓰기)이 남을 수 있다.
        """
        url = f"{self.api_base}/{path}"
        headers = {
            "Authorization": f"token {self.gh_token}",
            "Accept": "application/vnd.github.v3+json",
        }
        try:
            response = requests.get(url, headers=headers,
                                    params={"ref": self.branch}, timeout=15)
            if response.status_code == 200:
                return True
            if response.status_code != 404:
                print(f"  ⚠️ 기존 글 확인 실패 ({response.status_code}) — 발행 계속")
            return False
        except Exception as e:
            print(f"  ⚠️ 기존 글 확인 예외 ({e}) — 발행 계속")
            return False

    def publish(self, summary: Dict[str, Any], force: bool = False) -> bool:
        """Jekyll 포스트 발행 — daily_image self-host 후 글 commit.

        같은 날짜 글이 이미 있으면 건너뛴다(force=True 면 덮어쓴다).
        예약 실행이 같은 슬롯에 두 번 돌거나 하루 넘게 지연됐을 때 앞선 글을
        덮어쓰지 않기 위한 가드.
        """
        if not self.gh_token:
            print("⚠️ GitHub 토큰 없음")
            return False

        date = summary.get("date") or datetime.now().strftime("%Y-%m-%d")
        filename = self._post_path(date)

        if not force and self.file_exists(filename):
            print(f"⏭️ 같은 날짜 글이 이미 있습니다 — 건너뜀: {filename}")
            return True

        # 외부 daily_image 다운로드 → assets/og/ 에 commit + summary 의 URL 교체
        # Why: opengraph.githubassets.com 등 외부 호스트가 429 / 다운되면 사이트 이미지가
        #      동시에 깨짐. 모든 이미지를 repo 정적 자산으로 들고와 의존도 0.
        self._self_host_image(summary)

        # 포스트 내용 생성 (image_url 이 이미 로컬 경로로 교체된 상태)
        content = self._build_post(summary)

        # GitHub API로 파일 생성/업데이트
        return self._create_or_update_file(filename, content)

    BASE_URL = "/ai-tech-digest"
    _EXT_MAP = {
        "image/png": ".png", "image/jpeg": ".jpg", "image/jpg": ".jpg",
        "image/webp": ".webp", "image/gif": ".gif",
    }

    def _self_host_image(self, summary: Dict[str, Any]) -> None:
        """daily_image 가 외부 URL 인데 **빌드 시점에 깨져있을 때만** self-host.

        평소 정책: 외부 URL 그대로 사용 (repo 깨끗 유지).
        예외: HEAD 가 429/404/SVG/너무 작은 응답이면 자가 호스트로 fallback.

        Why: opengraph.githubassets.com 같은 호스트가 가끔 429 → 사이트 깨짐.
             빌드 시점에 죽어있는 글만 골라서 repo 자산으로 백업."""
        rep = (summary.get("representative") or {})
        item = rep.get("item") or {}
        url = (item.get("image_url") or "").strip()
        if not url or url.startswith("/"):
            return
        if url.endswith(".svg") or "skills.sh" in url:
            return

        # 1) HEAD 로 외부 URL 살아있는지 확인 — 정상이면 self-host 안 함
        try:
            head = requests.head(url, headers={
                "User-Agent": "Mozilla/5.0 (compatible; ai-tech-digest-mirror/1.0)",
                "Accept": "image/*",
            }, timeout=10, allow_redirects=True)
            ct_head = (head.headers.get("content-type") or "").split(";")[0].strip().lower()
            cl_head = int(head.headers.get("content-length") or 0)
            if (head.status_code == 200
                    and ct_head.startswith("image/")
                    and ct_head != "image/svg+xml"
                    and (cl_head == 0 or cl_head >= 5000)):
                # 외부 URL 정상 — repo 깨끗 유지
                return
            print(f"  ⚠️ 외부 깨짐 감지 ({head.status_code}/{ct_head}/{cl_head}) → self-host fallback")
        except Exception as e:
            print(f"  ⚠️ HEAD 실패 ({e}) → self-host fallback 시도")

        # 2) 외부 깨짐 확인됨 — 다운로드 시도
        date = summary.get("date", datetime.now().strftime("%Y-%m-%d"))
        src = (rep.get("source_id") or rep.get("source") or "unknown").replace("/", "-")

        try:
            r = requests.get(url, headers={
                "User-Agent": "Mozilla/5.0 (compatible; ai-tech-digest-mirror/1.0)",
                "Accept": "image/*",
            }, timeout=20)
            r.raise_for_status()
        except Exception as e:
            print(f"  ⚠️ self-host 다운로드도 실패 ({url[:50]}): {e}")
            return

        ct = (r.headers.get("content-type") or "").split(";")[0].strip().lower()
        if ct == "image/svg+xml" or (ct and not ct.startswith("image/")):
            print(f"  ⚠️ self-host skip (non-image ct={ct})")
            return

        ext = self._EXT_MAP.get(ct, ".png")
        asset_path = f"assets/og/{date}-{src}{ext}"
        if not self._upload_binary(asset_path, r.content):
            return

        new_url = f"{self.BASE_URL}/{asset_path}"
        item["image_url"] = new_url
        print(f"  ✅ self-host fallback: {asset_path} ({len(r.content)//1024}KB)")

    def _upload_binary(self, path: str, data: bytes) -> bool:
        """GitHub API 로 바이너리 파일 upload (Contents API). 기존 있으면 sha 같이 보내 update."""
        url = f"{self.api_base}/{path}"
        headers = {
            "Authorization": f"token {self.gh_token}",
            "Accept": "application/vnd.github.v3+json",
        }
        sha = None
        try:
            check = requests.get(url, headers=headers, params={"ref": self.branch}, timeout=15)
            if check.status_code == 200:
                sha = check.json().get("sha")
        except Exception:
            pass
        body = {
            "message": f"chore(og): self-host image {path}",
            "content": base64.b64encode(data).decode("ascii"),
            "branch": self.branch,
        }
        if sha:
            body["sha"] = sha
        try:
            resp = requests.put(url, headers=headers, json=body, timeout=30)
            if resp.status_code not in (200, 201):
                print(f"  ⚠️ upload 실패 {resp.status_code}: {resp.text[:120]}")
                return False
            return True
        except Exception as e:
            print(f"  ⚠️ upload 예외: {e}")
            return False

    def _build_post(self, summary: Dict[str, Any]) -> str:
        """Jekyll 포스트 생성"""
        template_path = Path(__file__).parent.parent.parent / "templates" / "jekyll_post.j2"

        if template_path.exists():
            with open(template_path, "r", encoding="utf-8") as f:
                template = Template(f.read())

            # 상위 키워드 추출
            top_keywords = []
            for source in summary.get("sources", []):
                for item in source.get("items", []):
                    for cat in item.get("categories", []):
                        kw = cat.get("matched_keyword", "")
                        if kw and kw not in top_keywords:
                            top_keywords.append(kw)

            return template.render(
                date=summary["date"],
                headline=summary.get("headline", "").strip(),
                sources=summary.get("sources", []),
                top_keywords=top_keywords[:10],
                representative=summary.get("representative") or {},
            )

        # 기본 포스트
        return self._default_post(summary)

    def _default_post(self, summary: Dict[str, Any]) -> str:
        """기본 포스트 포맷"""
        date = summary.get("date", datetime.now().strftime("%Y-%m-%d"))

        lines = [
            "---",
            "layout: post",
            f'title: "AI 기술 다이제스트 - {date}"',
            f"date: {date}",
            "categories: [AI, Tech]",
            "tags: [AI, LLM, 트렌드]",
            "---",
            "",
            "> 🤖 AI 기술 트렌드를 자동으로 수집하고 요약한 다이제스트입니다.",
            "",
        ]

        for source in summary.get("sources", []):
            lines.append(f"## {source['emoji']} {source['name']}")
            lines.append("")
            for item in source.get("items", []):
                lines.append(f"### [{item.get('title', '')}]({item.get('url', '')})")
                lines.append(f"- **요약**: {item.get('summary', '')[:200]}...")
                lines.append("")
            lines.append("---")
            lines.append("")

        return "\n".join(lines)

    def _create_or_update_file(self, path: str, content: str) -> bool:
        """GitHub API로 파일 생성/업데이트"""
        url = f"{self.api_base}/{path}"
        headers = {
            "Authorization": f"token {self.gh_token}",
            "Accept": "application/vnd.github.v3+json",
        }

        # 기존 파일 확인 (SHA 필요)
        sha = None
        try:
            response = requests.get(url, headers=headers, params={"ref": self.branch})
            if response.status_code == 200:
                sha = response.json().get("sha")
        except Exception:
            pass

        # 파일 생성/업데이트
        data = {
            "message": f"📝 AI Tech Digest - {datetime.now().strftime('%Y-%m-%d')}",
            "content": base64.b64encode(content.encode("utf-8")).decode("utf-8"),
            "branch": self.branch,
        }
        if sha:
            data["sha"] = sha

        try:
            response = requests.put(url, headers=headers, json=data)
            response.raise_for_status()
            print(f"✅ Jekyll 포스트 발행 성공: {path}")
            return True
        except Exception as e:
            print(f"⚠️ Jekyll 발행 실패: {e}")
            return False
