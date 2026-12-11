# -*- coding: utf-8 -*-
r"""회차 지표 도구 — audit/last-audit.md 의 운영 회차 기록에서 개선 탐색 지표표(1절)의 '기록 유래 열'을 잰다.

읽기 전용: 파일 쓰기 0 · 네트워크 0. 표준 출력에 마크다운 표(| 열 | 값 |) 하나.
다음 개선 회차는 이 도구의 열 그대로 잰다(첫 기준선 = 2026-12-11 "## 개선 탐색 기준선(리포트 스킬 개선, 2026-12-11)" 절 1 지표표).

    "$PY" scripts/round_metrics.py [--audit audit/last-audit.md] [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--detail]

--since/--until : 운영 회차 머리의 날짜로 자른다(양 끝 포함 · 기본 전체). 파일 전체 열(바이트 · 이월)은 창과 무관.
--detail        : 열마다 센 회차 날짜를 표 아래에 더 찍는다(대조용 · 표는 그대로).

[못 잼] 값을 못 찾은 열은 0 이 아니라 '못 잼(까닭)'으로 찍는다 — 0 이면 개선으로 잘못 읽힌다.
  · 효율 줄 열: 창 안에 그 칸이 적힌 회차가 0 이면 못 잼.
  · 센 열(종류별 회차): 그 항목이 기록에 적힌 회차(아래 '적힘' 정규식)가 창 안에 0 이면 못 잼. 적힌 회차가 있고 걸린 회차가 0 이면 0(진짜 0).

────────────────────────────────────── 공통 정의
운영 회차   = 머리가 "## 갱신 회차" 로 시작하는 절. 절 = 그 머리 줄부터 다음 "## " 머리 줄 앞까지(### 는 절 안).
              날짜 · 시작 · 끝 = 머리의 "(YYYY-MM-DD HH:MM~HH:MM". 날짜가 없는 머리는 운영 회차로 세지 않는다.
데이터 회차 = 머리에 "2-1 같음" 이 없는 운영 회차 / 2-1 같음 다시 적용 = 있는 회차.
흐름 글     = 절 본문에서 "- 다음" 으로 시작하는 줄("- 다음 회차:" · "- 다음에 볼 것") 을 뺀 글 — 지난 일의 메모가 그 회차 사실로 세이지 않게.
효율 줄     = 절 본문에서 처음 나오는 "**효율:" 로 시작하는 줄(옛 꼴 · 새 꼴 같은 머리). "**효율**:" 꼴(수정 · 검증 기록)은 운영 회차 절에 없다.
              9/30 ~ 10/6 초기 5회차는 효율 줄이 절 밖(파일 끝 효율표)에 있어 '효율 줄 없음'으로 센다(1절 "효율 줄 있는 회차 77" 과 같은 셈).
중앙값      = statistics.median(짝수 개면 가운데 둘의 평균 — 212.5 처럼 .5 가 나올 수 있다).
90%선       = 가장 가까운 순위(nearest-rank): 오름차순 xs 에서 xs[ceil(0.9·n) − 1]. 정수 셈 (9n + 9) // 10 으로 부동소수 오차 없음.

효율 줄 두 꼴(③ 둘 다 읽는다):
  옛 꼴  **효율: 벽시계 약 12분(06:51~07:03, 사용자 답 대기 약 3분 포함) · 도구 호출 약 45회 · 즉석 코드 약 230행**(그룹 판정 15 · … · n1209 만들기 약 150(…) — …)
  새 꼴  **효율: 벽시계 12분(06:51~07:03) · 답 대기 3분 · 도구 호출 45회 · 즉석 코드 230행**(work 스크립트 152 · 판단 파일 0 · 그 밖 78 — 갈래: 그룹 판정 15 · …)
         (SKILL.md 8단계 양식 · 2026-12-11 U6 — 답 대기 칸을 따로 둠 · 즉석 코드 = work 스크립트 + 판단 파일 + 그 밖, 앞 둘은 wc -l 값)
  벽시계   r"벽시계 (?:약 )?(?:(\d+)시간 ?)?(?:(\d+)분)?"  → 분(시간 × 60 + 분). 둘 다 없으면 못 잼.
  답 대기  새 꼴 r"(?:^|· )답 대기 (?:약 )?(\d+)분" (굵은 글 맨 위 칸 · 0 가능)
           옛 꼴 괄호 안 "사용자 답 대기 …": "약 N분" → N · "약 N시간( M분)" → 60N+M · "1분 미만" → 0 · "N번(… 약 M분)" → M ·
                 "사용자 답 대기 포함"(분 없음) → 모름(그 회차는 답 대기 열의 분모에서 빠진다).
  도구 호출 r"도구 호출 (?:약 )?(\d+)회" → 회.   즉석 코드 r"즉석 코드 (?:약 )?(\d+)행" → 행.
  갈래 괄호 = 굵은 글 바로 뒤 첫 괄호(짝 맞춤). 안쪽 괄호를 지우고 " — 갈래:" · " — " 를 " · " 로 바꿔 " · " 로 가른 항목마다
           끝 숫자 r"(?:약 )?(\d+)행?$" 를 그 항목 값으로. 항목 → 갈래(먼저 맞는 것):
             선례 조회      r"선례"
             그룹 판정      r"그룹 판정"
             값 뽑기        r"값 뽑기"
             서술 스크립트  r"만들기|서술 스크립트"(옛 꼴 nMMDD 만들기 · 서술 스크립트 `work/nMMDD.py`) · "work 스크립트" + "판단 파일"(새 꼴 — 두 값의 합)
             경쟁사 증감과 이름 조회  r"경쟁사|이름|첫 등장"
             (그 밖 · 웹 검색 등은 갈래 밖)

────────────────────────────────────── 열(1절 표와 같은 이름)
출력 차례 = 1절 표 20행 차례 그대로(아래 '도구 밖' 5열이 1절 자리에 끼어 있다 — ORDER). 이름이 창에 묶인 두 열만 창과 무관한 이름으로:
1절 "〃 갈래별(12월 10회차 중앙값)" → "〃 갈래별(최근 데이터 회차 10개 · 중앙값)" · "구간 중앙값(11 ~ 12월 38회차 · 커밋 시각)" → "구간 중앙값(커밋 시각)".
1  운영 회차 수 — 분모 없음(센 수). 값: 운영 회차 N(데이터 회차 a · 2-1 같음 다시 적용 b) · 효율 줄 있는 회차 c(새 꼴 d — 답 대기 칸이 있는 줄). N = 0 이면 못 잼.
2  벽시계 중앙값 / 90%선 — 분모: 벽시계가 적힌 운영 회차(n) · 단위 분. 덧붙임: 데이터 회차만의 중앙값 / 90%선.
3  〃 사용자 답 대기 뺀 값 — 회차마다 (벽시계 − 답 대기), 답 대기를 모르는 회차는 벽시계 그대로(1절 셈). 분모: 벽시계가 적힌 회차.
     답 대기가 적힌 회차가 창 안에 0 이면 못 잼(뺀 것이 없어 2 와 같아지므로 — 12월 회차는 대기 분이 없다).
4  도구 호출 중앙값 / 90%선 — 분모: 도구 호출이 적힌 운영 회차 · 단위 회(세션이 적은 어림값 — 새 꼴도 어림).
5  즉석 코드 행 중앙값 / 90%선(데이터 회차) — 분모: 즉석 코드가 적힌 데이터 회차 · 단위 행.
6  〃 갈래별 — 창 안 데이터 회차 중 갈래 괄호가 있는 가장 최근 10회차(날짜 · 시작 시각 차례 · 1절은 12월 10회차 = 이 정의의 2026-12-11 값).
     갈래마다 10회차의 중앙값 — 그 갈래 항목이 없는 회차는 0행(그 회차는 그 갈래 코드를 안 씀 · 1절 '선례 조회 5' 와 같은 셈).
     분모 = 10(또는 그보다 적은 회차 수) · 괄호 (k) = 그 갈래가 적힌 회차 수. 한 회차에 같은 갈래 항목이 둘이면 더한다.
     k = 0 인 갈래는 못 잼(꼴이 바뀌어 안 읽힌 것과 구별 못 함 — 새 꼴 양식은 네 갈래를 0 이어도 적는다).
7  사용자 답 대기 10분 이상 회차 — 답 대기 ≥ 10(분)인 회차 수와 날짜. 분모: 답 대기가 적힌 회차(0 이면 못 잼). '이상'(≥) — 10분 정각 포함(11-23).
8  last-audit.md 바이트 — 파일 전체 UTF-8 바이트 · 줄 = '\n' 개수(wc -l). 창과 무관.
9  운영 회차 절 한 개 바이트(중앙값) — 절 바이트 = 머리 줄부터 다음 "## " 앞까지를 '\n' 으로 이은 UTF-8 + 1. 달마다 그 달 첫 10회차(창 안 · 날짜 차례 ·
     2-1 같음 포함)의 중앙값 · 단위 KB(1,000B · 소수 첫째 자리). 1절 "11월 초 10.6 → 12월 13.7" 이 이 정의(달 첫 10회차)와 같다.
10 수집 실패 종류별 회차 — 흐름 글에서(적힘 / 걸림):
     본 수집      적힘 r"① 수집"                         걸림 r"① 수집 (?:exit [1-9]|FAIL|실패)"
     변경이력     적힘 r"변경 ?이력"                     걸림 r"변경 ?이력:? ?(?:이번 수집 )?(?:실패|fail)"(fetch 끝 줄 '변경이력 실패' · 1x '[주의] 변경 이력: 이번 수집 fail')
     성별 · 연령대 적힘 r"성별"                          걸림 r"(?:성별|연령대) 실패"
11 [주의] 종류별 회차 — 흐름 글에서(스크립트가 그 회차에 찍은 것만 — '다음에 볼 것'의 이월 문장은 세지 않는다):
     장부 확인 못 함        적힘 r"장부"                          걸림 r"\[주의\]`? ?장부 확인 못 함"
     성별·연령대 합 ≠ 키워드 적힘 r"성별·연령대"                   걸림 r"노출 합 [\d,]+ ≠ 키워드(?:\(제외 전\))? [\d,]+"
         — 정규식 고름(7절 '46 ↔ 54'): 54 = 이 문구가 절 어디든 나온 회차(11/2 ~ 11/19 '다음에 볼 것'의 "10월 조각 … 차 7(구현 이월 2)"·
           "이번 fetch 는 11월치라 WARN 없음" 같은 이월 메모 포함 — 그 회차엔 경고가 안 났다). 이 도구는 두 숫자가 다 찍힌 스크립트 출력 꼴만 센다(1절 46 은 정규식 기록이 없어 재현 못 함).
     변경자 규칙 밖         적힘 r"변경 ?이력"                    걸림 r"변경자 규칙"
     변경 이력 fail         적힘 r"extras\.py store|1x"           걸림 r"\[주의\]`? ?변경 이력: 이번 수집 fail"
     쌍둥이                 적힘 r"쌍둥이"                        걸림 r"쌍둥이 `?\[주의\]`? ?[1-9]|\[주의\]`? 쌍둥이 [1-9]"
         — 정규식 고름(7절 '5 ↔ 41'): 41 = "쌍둥이" 낱말이 있는 회차(dry-run 의 "쌍둥이 0" 포함). 걸림은 [주의] 가 1 이상 찍힌 회차만.
     public 다름            적힘 r"public (?:같음|다름)"          걸림 r"public 다름"
     콘텐츠 재발            적힘 r"콘텐츠 재발"                   걸림 r"콘텐츠 재발 `?\[주의\]`? ?[1-9]"
12 답이 오지 않은 질문 종류별 회차 — 절 본문 전부에서(적힘 = 걸림 정규식의 질문 낱말):
     (5) 지난주 숫자 질문    적힘 r"\(5\)"        걸림 r"\(5\)는 답 없음|\(5\) 미입력|\(5\)[^·]{0,20}답 없"
     하루예산 화면 대조       적힘 r"화면 대조"    걸림 r"화면 대조 결과는 (?:아직 )?듣지 못함"
     변경 이력 원인           적힘 r"변경 ?이력"   걸림 r"변경 ?이력 원인을 따로 볼지"(정보 질문을 보낸 회차 — 답이 오면 '사용자 답 해석' 줄에 적힌다)
     상계동 차트 전환         적힘 r"상계동"       걸림 r"2번 조건 도달"(리포트 11번(옛 12번) 2번 '조건 도달' 줄 — 사장님 결정을 묻는 채로 실린 회차)
13 '다음에 볼 것' 3회차 넘게 되풀이된 항목 — "- 다음에 볼 것" 줄을 ①②… 로 가른 항목마다 주제 정규식(아래 TOPICS)을 대고, 주제마다 걸린 회차 수 > 3 인 주제만
     (넘게 = 초과 · 4회차부터). 분모 = '다음에 볼 것' 줄이 있는 회차(0 이면 못 잼). 주제 목록은 1절 12주제로 고정 — 새 주제는 TOPICS 에 한 줄 더한다.
14 이월 줄 수 — 파일 전체에서 머리가 "## 이월" 인 절(### 는 아님)마다 "-"·"*"·"N." · "N)" 로 시작하는 줄 수의 합("---" 구분선은 뺀다). 값: N절 M줄. 창과 무관. 절 0 이면 못 잼.
     (1절의 '닫힘 · 다음에 · 유지' 판정은 사람 몫 — 도구 밖)
15 precheck 를 다시 돌린 회차 — 흐름 글에서 적힘 r"precheck" · 걸림 r"precheck[^→⏎\n]{0,40}?\d회 재실행|precheck \*{0,2}1회째 FAIL|precheck [2-9]회째".
     덧붙임 '서술 스크립트 다시 돌림까지' = 걸림 ∪ r"다시 돌림|세 번 다시|고쳐 다시|첫 실행은|두 번째 실행|[2-9]회째 (?:전부 )?(?:통과|PASS)|assert 1회째[^→\n]{0,40}어긋".

도구 밖(기록이 아닌 열 — 재는 법 한 줄만 찍는다): 구간 중앙값(커밋 시각) · 매 회차 읽게 한 규칙 문서 바이트 합 · 배포 작업본 '확인 못 함' 수 ·
추가 수집 걸린 시간 · 저장소 밖에 쌓이는 파일 수.
"""
import argparse
import io
import re
import statistics
import sys
from datetime import date

NOT_MEASURED = "못 잼"

HEAD_RX = re.compile(r"\((\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})~(\d{2}:\d{2}|\d{2}:\d)")
EFF_RX = re.compile(r"^\*\*효율:(?P<bold>[^*]*)\*\*(?P<rest>.*)$")
WALL_RX = re.compile(r"벽시계 (?:약 )?(?:(\d+)시간 ?)?(?:(\d+)분)?")
WAIT_NEW_RX = re.compile(r"(?:^|· )답 대기 (?:약 )?(\d+)분")
WAIT_OLD_RX = re.compile(r"사용자 답 대기(?: \d번\([^)]*?약 (\d+)분\)| 약 (\d+)시간(?: ?(\d+)분)?| 약 (\d+)분| (1)분 미만)")
TOOLS_RX = re.compile(r"도구 호출 (?:약 )?(\d+)회")
CODE_RX = re.compile(r"즉석 코드 (?:약 )?(\d+)행")
ITEM_NUM_RX = re.compile(r"(?:약 )?(\d+)행?\s*$")

BRANCHES = ["서술 스크립트", "그룹 판정", "경쟁사 증감과 이름 조회", "값 뽑기", "선례 조회"]

COLLECT_FAIL = [  # (이름, 적힘, 걸림) — 흐름 글
    ("본 수집", r"① 수집", r"① 수집 (?:exit [1-9]|FAIL|실패)"),
    ("변경이력", r"변경 ?이력", r"변경 ?이력:? ?(?:이번 수집 )?(?:실패|fail)"),
    ("성별 · 연령대", r"성별", r"(?:성별|연령대) 실패"),
]
CAUTION = [  # [주의] 종류 — 흐름 글
    ("장부 확인 못 함", r"장부", r"\[주의\]`? ?장부 확인 못 함"),
    ("성별 · 연령대 합 ≠ 키워드", r"성별·연령대", r"노출 합 [\d,]+ ≠ 키워드(?:\(제외 전\))? [\d,]+"),
    ("변경자 규칙 밖", r"변경 ?이력", r"변경자 규칙"),
    ("변경 이력 fail", r"extras\.py store|1x", r"\[주의\]`? ?변경 이력: 이번 수집 fail"),
    ("쌍둥이", r"쌍둥이", r"쌍둥이 `?\[주의\]`? ?[1-9]|\[주의\]`? 쌍둥이 [1-9]"),
    ("public 다름", r"public (?:같음|다름)", r"public 다름"),
    ("콘텐츠 재발", r"콘텐츠 재발", r"콘텐츠 재발 `?\[주의\]`? ?[1-9]"),
]
UNANSWERED = [  # 답이 오지 않은 질문 — 절 본문 전부
    ("(5) 지난주 숫자 질문", r"\(5\)", r"\(5\)는 답 없음|\(5\) 미입력|\(5\)[^·]{0,20}답 없"),
    ("하루예산 화면 대조", r"화면 대조", r"화면 대조 결과는 (?:아직 )?듣지 못함"),
    ("변경 이력 원인", r"변경 ?이력", r"변경 ?이력 원인을 따로 볼지"),
    ("상계동 차트 전환", r"상계동", r"2번 조건 도달"),
]
TOPICS = [  # '다음에 볼 것' 항목(①… 로 가른 한 항목)에 대는 주제 정규식 — 1절 12주제
    ("파워링크 연속", r"^파워링크"),
    ("상호형 이름 추적", r"종결|보류"),
    ("잔액", r"잔액 [\d,]+원"),
    ("노출 추세", r"^노출"),
    ("합 ≠ 키워드", r"합 ?≠ ?키워드"),
    ("그룹 최근 3일", r"최근 3일"),
    ("화면 대조", r"화면 대조"),
    ("09 최다", r"^09 |09 최다|최다 (?:클릭|시간)"),
    ("이름 포함 규칙", r"포함 규칙"),
    ("변경이력 실패", r"변경 ?이력[^.]{0,60}(?:실패|다운로드)"),
    ("멈춤 최근 7일", r"멈춤 최근 7일|최근 7일 \d+번"),
    ("노원M", r"노원M|노원역엠"),
]
PRECHECK_SEEN = r"precheck"
PRECHECK_RERUN = r"precheck[^→⏎\n]{0,40}?\d회 재실행|precheck \*{0,2}1회째 FAIL|precheck [2-9]회째"
NARR_RERUN = (r"다시 돌림|세 번 다시|고쳐 다시|첫 실행은|두 번째 실행|[2-9]회째 (?:전부 )?(?:통과|PASS)"
              r"|assert 1회째[^→\n]{0,40}어긋")

OUTSIDE = [  # (열, 재는 법 한 줄) — 기록이 아닌 열
    ("구간 중앙값(커밋 시각)",
     "도구 밖 — 재는 법: 회차마다 S0 시각(기록 흐름 줄) · 보관본 · registry · 배포 저장소 · 기록 커밋 시각을 `git log --format=%cI` 로 뽑아 구간 차의 중앙값"),
    ("매 회차 읽게 한 규칙 문서 바이트 합",
     "도구 밖 — 재는 법: 진입 스킬 2번 줄이 읽게 한 파일(local/q-saero-run/SKILL.md · references/code-tab.md · SKILL.md)의 `wc -c` + last-audit 맨 위 절 바이트"),
    ("배포 작업본 '확인 못 함' 수",
     "도구 밖 — 재는 법: 운영 `work/index.html`(그 회차 배포본)에서 `grep -o '확인 못 함' | wc -l`"),
    ("추가 수집 걸린 시간(시작 ~ 끝)",
     "도구 밖 — 재는 법: `~/saero-fetch` 의 날짜 폴더마다 summary_extra.json 의 history 시작 · 끝 시각 차(초) — 성공 · 실패 나눠 범위"),
    ("저장소 밖에 쌓이는 파일 수",
     "도구 밖 — 재는 법: `~/saero-fetch/downloads` 날짜 폴더 수 · 기록 구간 `.bak-*` · extra-archive `.bak` · 운영 `work/` 파일 수와 `du -sh`"),
]
ORDER = [  # 1절 표 차례(20행) — 기록 유래 15열 + 도구 밖 5열
    "운영 회차 수", "벽시계 중앙값 / 90%선", "〃 사용자 답 대기 뺀 값", "구간 중앙값(커밋 시각)",
    "도구 호출 중앙값 / 90%선", "즉석 코드 행 중앙값 / 90%선(데이터 회차)", "〃 갈래별(최근 데이터 회차 10개 · 중앙값)",
    "사용자 답 대기 10분 이상 회차", "매 회차 읽게 한 규칙 문서 바이트 합", "last-audit.md 바이트",
    "운영 회차 절 한 개 바이트(중앙값)", "배포 작업본 '확인 못 함' 수", "수집 실패 종류별 회차", "추가 수집 걸린 시간(시작 ~ 끝)",
    "[주의] 종류별 회차", "답이 오지 않은 질문 종류별 회차", "'다음에 볼 것' 3회차 넘게 되풀이된 항목",
    "이월 줄 수(## 이월 절)", "precheck 를 다시 돌린 회차", "저장소 밖에 쌓이는 파일 수",
]


# ---------------------------------------------------------------- 읽기
def split_sections(text):
    """[(머리 줄 번호(0부터), 머리 줄, 본문 줄 목록)] — '## ' 로 시작하는 줄마다 한 절."""
    lines = text.split("\n")
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")]
    out = []
    for k, i in enumerate(heads):
        j = heads[k + 1] if k + 1 < len(heads) else len(lines)
        out.append((i, lines[i], lines[i + 1:j]))
    return out


def parse_wait(bold):
    """효율 굵은 글 → 답 대기 분(int) · 모르면 None."""
    m = WAIT_NEW_RX.search(bold)
    if m:
        return int(m.group(1))
    m = WAIT_OLD_RX.search(bold)
    if not m:
        return None
    if m.group(1):
        return int(m.group(1))
    if m.group(2):
        return int(m.group(2)) * 60 + int(m.group(3) or 0)
    if m.group(4):
        return int(m.group(4))
    return 0  # 1분 미만


def balanced_paren(s):
    """s 가 '(' 로 시작하면 짝 맞춘 괄호 안 글, 아니면 None."""
    s = s.lstrip()
    if not s.startswith("("):
        return None
    depth = 0
    for k, ch in enumerate(s):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return s[1:k]
    return s[1:]  # 짝이 안 맞으면 끝까지


def branch_of(label):
    if re.search(r"선례", label):
        return "선례 조회"
    if re.search(r"그룹 판정", label):
        return "그룹 판정"
    if re.search(r"값 뽑기", label):
        return "값 뽑기"
    if re.search(r"만들기|서술 스크립트|work 스크립트|판단 파일", label):
        return "서술 스크립트"
    if re.search(r"경쟁사|이름|첫 등장", label):
        return "경쟁사 증감과 이름 조회"
    return None


def parse_branches(rest):
    """효율 줄 굵은 글 뒤 → {갈래: 행} (괄호 없으면 None)."""
    inner = balanced_paren(rest)
    if inner is None:
        return None
    flat, depth = [], 0
    for ch in inner:  # 안쪽 괄호 지움
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif depth == 0:
            flat.append(ch)
    flat = "".join(flat).replace(" — 갈래:", " · ").replace(" — ", " · ")
    out = {}
    for item in flat.split(" · "):
        item = item.strip()
        m = ITEM_NUM_RX.search(item)
        b = branch_of(item)
        if m and b:
            out[b] = out.get(b, 0) + int(m.group(1))
    return out


def parse_efficiency(body_lines):
    for l in body_lines:
        m = EFF_RX.match(l)
        if not m:
            continue
        bold, rest = m.group("bold"), m.group("rest")
        w = WALL_RX.search(bold)
        wall = None
        if w and (w.group(1) or w.group(2)):
            wall = int(w.group(1) or 0) * 60 + int(w.group(2) or 0)
        t = TOOLS_RX.search(bold)
        c = CODE_RX.search(bold)
        return {"wall": wall, "wait": parse_wait(bold),
                "tools": int(t.group(1)) if t else None,
                "code": int(c.group(1)) if c else None,
                "branches": parse_branches(rest),
                "new_form": bool(WAIT_NEW_RX.search(bold))}
    return None


def parse_rounds(text):
    rounds = []
    for i, head, body in split_sections(text):
        if not head.startswith("## 갱신 회차"):
            continue
        hm = HEAD_RX.search(head)
        if not hm:
            continue
        section = "\n".join([head] + body) + "\n"
        flow = "\n".join(l for l in body if not l.startswith("- 다음"))
        nexts = " ".join(l for l in body if l.startswith("- 다음에 볼 것"))
        items = [x.strip() for x in re.split(r"[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]", nexts)[1:]]
        rounds.append({
            "line": i + 1, "date": hm.group(1), "start": hm.group(2), "head": head,
            "same": "2-1 같음" in head,
            "body": "\n".join(body), "flow": flow,
            "has_next": bool(nexts), "next_items": items,
            "bytes": len(section.encode("utf-8")),
            "eff": parse_efficiency(body),
        })
    return rounds


# ---------------------------------------------------------------- 셈
def p90(xs):
    xs = sorted(xs)
    return xs[(9 * len(xs) + 9) // 10 - 1]


def num(x):
    if isinstance(x, float):
        return str(int(x)) if x == int(x) else f"{x:.1f}"
    return str(x)


def med_p90(xs, unit):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return f"{num(statistics.median(xs))}{unit} / {num(p90(xs))}{unit}", len(xs)


def md(d):
    return d[5:]


def count_kinds(rounds, kinds, field):
    """[(이름, 걸린 회차 날짜 목록 | None(못 잼), 적힌 회차 수)]."""
    out = []
    for name, seen, hit in kinds:
        srx, hrx = re.compile(seen), re.compile(hit)
        seen_n = sum(1 for r in rounds if srx.search(r[field]))
        if seen_n == 0:
            out.append((name, None, 0))
        else:
            out.append((name, [r["date"] for r in rounds if hrx.search(r[field])], seen_n))
    return out


def fmt_kinds(res, show_dates=0):
    parts = []
    for name, ds, seen_n in res:
        if ds is None:
            parts.append(f"{name} {NOT_MEASURED}(적힌 회차 0)")
        elif show_dates and 0 < len(ds) <= show_dates:
            parts.append(f"{name} {len(ds)}({' · '.join(md(d) for d in ds)})")
        else:
            parts.append(f"{name} {len(ds)}")
    return " · ".join(parts)


def measure(text, since=None, until=None):
    """→ (rows, detail): rows = [(열, 값)] (1절 차례), detail = [(열, 회차 날짜 목록)]."""
    allr = parse_rounds(text)
    rs = [r for r in allr if (since is None or r["date"] >= since) and (until is None or r["date"] <= until)]
    rs.sort(key=lambda r: (r["date"], r["start"]))
    rows, detail = [], []
    nm = lambda why: f"{NOT_MEASURED}({why})"

    # 1 운영 회차 수
    data = [r for r in rs if not r["same"]]
    eff = [r for r in rs if r["eff"]]
    if rs:
        rows.append(("운영 회차 수", f"{len(rs)}(데이터 회차 {len(data)} · 2-1 같음 다시 적용 {len(rs) - len(data)}) · 효율 줄 있는 회차 {len(eff)}(새 꼴 {sum(1 for r in eff if r['eff']['new_form'])})"))
    else:
        rows.append(("운영 회차 수", nm("창 안 운영 회차 0")))

    # 2 벽시계
    walls = [r["eff"]["wall"] for r in eff if r["eff"]["wall"] is not None]
    a = med_p90(walls, "분")
    b = med_p90([r["eff"]["wall"] for r in data if r["eff"] and r["eff"]["wall"] is not None], "분")
    rows.append(("벽시계 중앙값 / 90%선",
                 f"{a[0]}(벽시계 적힌 회차 {a[1]}) · 데이터 회차 {b[0] if b else NOT_MEASURED}" if a else nm("벽시계 적힌 회차 0")))

    # 3 답 대기 뺀 값
    waits_known = [r for r in eff if r["eff"]["wait"] is not None]
    if not walls:
        rows.append(("〃 사용자 답 대기 뺀 값", nm("벽시계 적힌 회차 0")))
    elif not waits_known:
        rows.append(("〃 사용자 답 대기 뺀 값", nm("답 대기 분이 적힌 회차 0")))
    else:
        net = [max(0, r["eff"]["wall"] - (r["eff"]["wait"] or 0)) for r in eff if r["eff"]["wall"] is not None]
        c = med_p90(net, "분")
        rows.append(("〃 사용자 답 대기 뺀 값", f"{c[0]}(답 대기 분이 적힌 {len(waits_known)}회차만 뺌 · 나머지는 벽시계 그대로)"))

    # 4 도구 호출
    t = med_p90([r["eff"]["tools"] for r in eff], "회")
    rows.append(("도구 호출 중앙값 / 90%선", f"{t[0]}(적힌 회차 {t[1]} · 세션이 적은 어림값)" if t else nm("도구 호출 적힌 회차 0")))

    # 5 즉석 코드
    cd = med_p90([r["eff"]["code"] for r in data if r["eff"]], "행")
    rows.append(("즉석 코드 행 중앙값 / 90%선(데이터 회차)", f"{cd[0]}(적힌 데이터 회차 {cd[1]})" if cd else nm("즉석 코드 적힌 데이터 회차 0")))

    # 6 갈래별
    withb = [r for r in data if r["eff"] and r["eff"]["branches"]]
    last10 = withb[-10:]
    if not last10:
        rows.append(("〃 갈래별(최근 데이터 회차 10개 · 중앙값)", nm("갈래 괄호 있는 데이터 회차 0")))
    else:
        parts = []
        for bname in BRANCHES:
            k = sum(1 for r in last10 if bname in r["eff"]["branches"])
            vals = [r["eff"]["branches"].get(bname, 0) for r in last10]
            parts.append(f"{bname} {num(statistics.median(vals))}({k})" if k else f"{bname} {NOT_MEASURED}(적힌 회차 0)")
        rows.append(("〃 갈래별(최근 데이터 회차 10개 · 중앙값)",
                     " · ".join(parts) + f" — {md(last10[0]['date'])} ~ {md(last10[-1]['date'])} {len(last10)}회차 · 없는 갈래 = 0행 · 괄호 = 그 갈래가 적힌 회차 수"))
        detail.append(("갈래별 회차", [r["date"] for r in last10]))

    # 7 답 대기 10분 이상
    if not waits_known:
        rows.append(("사용자 답 대기 10분 이상 회차", nm("답 대기 분이 적힌 회차 0")))
    else:
        ten = [r for r in waits_known if r["eff"]["wait"] >= 10]
        ten_desc = sorted(ten, key=lambda r: (r["date"], r["start"]), reverse=True)
        rows.append(("사용자 답 대기 10분 이상 회차",
                     f"적힌 것 {len(ten)}({' · '.join(md(r['date']) for r in ten_desc)}) · 분모 = 답 대기 분이 적힌 {len(waits_known)}회차"))

    # 8 last-audit.md 바이트
    rows.append(("last-audit.md 바이트", f"{len(text.encode('utf-8')):,}B({text.count(chr(10)):,}줄)"))

    # 9 회차 절 바이트(달 첫 10회차 중앙값)
    if not rs:
        rows.append(("운영 회차 절 한 개 바이트(중앙값)", nm("창 안 운영 회차 0")))
    else:
        months = {}
        for r in rs:
            months.setdefault(r["date"][:7], []).append(r)
        parts = []
        for ym in sorted(months):
            first = months[ym][:10]
            parts.append(f"{ym} {statistics.median([r['bytes'] for r in first]) / 1000:.1f}KB({len(first)})")
        rows.append(("운영 회차 절 한 개 바이트(중앙값)", " → ".join(parts) + " — 달마다 그 달 첫 10회차 · 괄호 = 센 회차 수"))

    # 10 수집 실패
    res = count_kinds(rs, COLLECT_FAIL, "flow")
    rows.append(("수집 실패 종류별 회차", fmt_kinds(res, show_dates=8)))
    detail += [(f"수집 실패 · {n}", ds or []) for n, ds, _ in res]

    # 11 [주의]
    res = count_kinds(rs, CAUTION, "flow")
    rows.append(("[주의] 종류별 회차", fmt_kinds(res)))
    detail += [(f"[주의] · {n}", ds or []) for n, ds, _ in res]

    # 12 답이 오지 않은 질문
    res = count_kinds(rs, UNANSWERED, "body")
    rows.append(("답이 오지 않은 질문 종류별 회차", fmt_kinds(res)))
    detail += [(f"답 없음 · {n}", ds or []) for n, ds, _ in res]

    # 13 다음에 볼 것
    withn = [r for r in rs if r["has_next"]]
    if not withn:
        rows.append(("'다음에 볼 것' 3회차 넘게 되풀이된 항목", nm("'다음에 볼 것' 줄 있는 회차 0")))
    else:
        hits = []
        for name, pat in TOPICS:
            rx = re.compile(pat)
            ds = [r["date"] for r in withn if any(rx.search(x) for x in r["next_items"])]
            detail.append((f"다음에 볼 것 · {name}", ds))
            if len(ds) > 3:
                hits.append((name, len(ds)))
        hits.sort(key=lambda x: -x[1])
        rows.append(("'다음에 볼 것' 3회차 넘게 되풀이된 항목",
                     (f"{len(hits)}주제({' · '.join(f'{n} {c}' for n, c in hits)})" if hits else "0주제(3회차 넘은 주제 없음)")
                     + f" · 분모 = '다음에 볼 것' 줄 있는 {len(withn)}회차"))

    # 14 이월 줄 수
    secs = [(h, body) for _, h, body in split_sections(text) if h.startswith("## 이월")]
    if not secs:
        rows.append(("이월 줄 수(## 이월 절)", nm("## 이월 절 0")))
    else:
        n = sum(1 for _, body in secs for l in body
                if re.match(r"\s*(?:[-*]|\d+[.)])", l) and not re.fullmatch(r"\s*-{3,}\s*", l))  # '---' 구분선은 이월 줄 아님
        rows.append(("이월 줄 수(## 이월 절)", f"{len(secs)}절 {n}줄(파일 전체 · 닫힘 · 다음에 · 유지 판정은 사람 몫)"))

    # 15 precheck 다시 돌림
    seen = [r for r in rs if re.search(PRECHECK_SEEN, r["flow"])]
    if not seen:
        rows.append(("precheck 를 다시 돌린 회차", nm("precheck 적힌 회차 0")))
    else:
        pre = [r for r in seen if re.search(PRECHECK_RERUN, r["flow"])]
        narr = [r for r in rs if re.search(PRECHECK_RERUN, r["flow"]) or re.search(NARR_RERUN, r["flow"])]
        rows.append(("precheck 를 다시 돌린 회차",
                     f"{len(pre)}({' · '.join(md(r['date']) for r in pre)}) · 서술 스크립트 다시 돌림까지 {len(narr)}회차"))
        detail.append(("서술 스크립트 다시 돌림까지", [r["date"] for r in narr]))

    got = dict(rows + OUTSIDE)
    assert sorted(got) == sorted(ORDER) and len(got) == len(rows) + len(OUTSIDE), sorted(set(got) ^ set(ORDER))
    return [(k, got[k]) for k in ORDER], detail, rs


def render(rows, audit, since, until, rs):
    lo = since or (rs[0]["date"] if rs else "?")
    hi = until or (rs[-1]["date"] if rs else "?")
    out = [f"회차 지표(round_metrics) — {audit} · 창 {lo} ~ {hi} · 운영 회차 {len(rs)}", "",
           "| 열 | 값 |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in rows]
    return "\n".join(out) + "\n"


def iso_date(s):
    try:
        date.fromisoformat(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"YYYY-MM-DD 꼴이 아님: {s}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        raise argparse.ArgumentTypeError(f"YYYY-MM-DD 꼴이 아님: {s}")
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description="회차 지표 도구(읽기 전용) — last-audit.md 운영 회차 기록에서 1절 지표표의 기록 유래 열을 잰다.")
    ap.add_argument("--audit", default="audit/last-audit.md", help="기록 파일(기본 audit/last-audit.md)")
    ap.add_argument("--since", type=iso_date, help="창 시작 YYYY-MM-DD(포함)")
    ap.add_argument("--until", type=iso_date, help="창 끝 YYYY-MM-DD(포함)")
    ap.add_argument("--detail", action="store_true", help="열마다 센 회차 날짜를 표 아래에 더 찍는다")
    a = ap.parse_args(argv)
    if a.since and a.until and a.since > a.until:
        ap.error("--since 가 --until 보다 뒤")
    try:
        with open(a.audit, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"[FAIL] 기록 파일을 못 읽음: {a.audit} — {e}", file=sys.stderr)
        return 1
    rows, detail, rs = measure(text, a.since, a.until)
    out = render(rows, a.audit, a.since, a.until, rs)
    if a.detail:
        out += "\n" + "\n".join(f"- {k}: {len(ds)} — {' · '.join(md(d) for d in ds)}" for k, ds in detail) + "\n"
    stream = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", newline="\n") if hasattr(sys.stdout, "buffer") else sys.stdout
    stream.write(out)
    stream.flush()
    if stream is not sys.stdout:
        stream.detach()
    return 0


if __name__ == "__main__":
    sys.exit(main())
