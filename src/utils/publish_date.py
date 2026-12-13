"""발행 날짜(예정일) 계산.

daily-digest 는 cron '0 23 * * *' (UTC) = KST 08:00 발행 예정이다.
GitHub 의 예약 실행은 수 분~수십 시간(관측: 3~19시간) 늦게 시작될 수 있어서
실행 시각의 KST 날짜(datetime.now())를 그대로 쓰면

  - 늦게 시작한 실행이 '다음 날짜' 글을 써서 원래 날짜 글(2026-12-02)이 영영 비고,
  - 반대로 이른 실행과 늦은 실행이 같은 날짜 파일을 두 번 써서 앞선 글이 덮어써진다
    (2026-12-04 두 번 발행).

그래서 '실행 시각의 날짜'가 아니라 '지금까지 도래한 가장 최근 예약 슬롯(KST 08:00)의
날짜'를 발행 날짜로 쓴다. 지연이 24시간을 넘지 않는 한 항상 원래 예정일이 나온다.
(그보다 더 늦으면 이미 발행된 날짜가 나오고, 발행기는 같은 날짜 글을 건너뛴다.)
"""

from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from typing import Optional

KST = timezone(timedelta(hours=9))

# cron '0 23 * * *' (UTC) → KST 08:00 발행 예정
SCHEDULE_HOUR_KST = 8

DATE_FMT = "%Y-%m-%d"


def _normalize(value: str) -> str:
    return datetime.strptime(str(value).strip(), DATE_FMT).strftime(DATE_FMT)


def scheduled_slot_date(now: Optional[datetime] = None) -> str:
    """지금까지 도래한 가장 최근 예약 슬롯(KST 08:00)의 KST 날짜."""
    now_kst = (now or datetime.now(timezone.utc)).astimezone(KST)
    slot = now_kst.replace(hour=SCHEDULE_HOUR_KST, minute=0, second=0, microsecond=0)
    if now_kst < slot:
        slot -= timedelta(days=1)
    return slot.strftime(DATE_FMT)


def resolve_publish_date(
    now: Optional[datetime] = None,
    event_name: Optional[str] = None,
    override: Optional[str] = None,
) -> str:
    """발행 날짜 결정.

    - override(또는 DIGEST_DATE 환경변수): 그대로 사용 (수동 실행 입력값)
    - schedule: 예약 슬롯 날짜 (지연 실행 보정)
    - 그 외(수동 실행): 지금 KST 날짜
    """
    value = override if override and str(override).strip() else os.environ.get("DIGEST_DATE")
    if value and str(value).strip():
        try:
            return _normalize(value)
        except ValueError:
            raise SystemExit(
                f"❌ 발행 날짜 형식이 잘못됐습니다: {value!r} (YYYY-MM-DD 로 지정해 주세요)"
            )

    event = event_name if event_name is not None else os.environ.get("GITHUB_EVENT_NAME", "")
    if (event or "").strip() == "schedule":
        return scheduled_slot_date(now)

    now_kst = (now or datetime.now(timezone.utc)).astimezone(KST)
    return now_kst.strftime(DATE_FMT)
