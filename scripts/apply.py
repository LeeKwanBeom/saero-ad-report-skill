#!/usr/bin/env python3
"""compute.json → 작업본 index.html 의 기계 자리 교체(5단계, E2 — 2026-10-06 저장소화) + 레이아웃 판 변환(2026-10-06 회차 2 · 판 C 01 차트 회차 1 · 판 D 모바일 기간 접기 2026-10-07 ·
판 E 01 모바일 터치 날짜 2026-10-08 · 판 F 광고비 잔액 카드 2026-10-09 · 판 G 보고서 더 받기 A + B 2026-10-12 · 판 H 07 정식표 접기 2026-10-17 · 판 I 콘텐츠 지면 빼기 2026-10-23 ·
판 J 불필요 항목 빼기 2026-10-23 오후 · 판 K 01 요일 카드 2026-10-26 · 판 L 하루예산 카드 2026-10-27).

사용법: "$PY" scripts/apply.py --layout [--html work/index.html] [--compute work/compute.json]

- 레이아웃 판(config `report_layout`, references/report-structure.md "레이아웃 판" 절 — 지금 r2026-10-L):
  · `<meta name="report-layout" content="…">` 가 config `layout_id` 와 같으면 그 판으로 값만 바꾼다 — `--layout` 이 있어도 변환은 건너뜀(멱등).
  · 판 사슬(`STEPS`): r2026-10-B(접기형) → r2026-10-C(`convert_b_to_c` — meta · 왼쪽 페이드 CSS · 01·06 차트 블록을 PC/모바일 두 모양 템플릿으로 ·
    차트 스크립트 끝 분기 도우미 · 가로 안내 스크립트 4줄) → r2026-10-D(`convert_c_to_d` — meta · 펼치기 버튼 CSS · 01 비용 라벨 간격 두 곳 ·
    분기 도우미를 판 D 도우미로(모바일 01·06 처음 최근 `mobile.recent_days` 일 + 펼치기 버튼, 인쇄 때 전 기간)) → r2026-10-E(`convert_d_to_e` — meta ·
    01 모바일 모양의 interaction 한 줄에 axis:'y' — 가로 막대에서 터치한 줄(날짜)의 팝업이 뜨게) → r2026-10-F(`convert_e_to_f` — meta ·
    `.kpi-wide` CSS · KPI 카드 넷 아래 한 줄 전체 광고비 잔액 카드 하나(.kpi-row 다섯째 자식 — 카드 넷 그대로)) → r2026-10-G(`convert_f_to_g` — meta ·
    04 구역 끝(본 표·note 뒤) 계정 변경 기록 블록 · 05 구역 끝(차트 카드 아래) 성별·연령대 블록 — 표지 `<!-- saero:extra history|gender-age -->` 짝 · 새 CSS 0) → r2026-10-H(`convert_g_to_h` —
    meta · 07 정식표 wrapper 바로 뒤(범례·클릭 1건 목록 앞) 접힌 표 하나(details.fold · 같은 머리 · 빈 tbody · summary "나머지 0행 펼치기") — details 5 → 6 · 새 CSS·JS 0) →
    r2026-10-I(`convert_h_to_i` — meta · 01 ① 머리글 "노출·CTR 변화" · ① 칸 머리 검색·콘텐츠 둘 빼기 · 10번 "검색 지면 vs 콘텐츠 지면" 구역 통째 · placementChart 스크립트 블록 ·
    11·12 구역 주석·번호 배지 → 10·11 · 고정 표지 12-basis 의 "KPI·01~07·10번에서 제외" → "KPI·01~07번에서 제외" — 구역 11 · 캔버스 7 · 새 CSS·JS·색 0) →
    r2026-10-J(`convert_i_to_j` — 불필요 항목 빼기, 사용자 결정 "추천대로": meta · masthead 제목 '주간' 빼기 · KPI 평균 클릭률 보조 줄 '업종 평균 수준' 빼기 · KPI 클릭 단위 '건' ·
    02 groupChart 이름 '(4개 그룹 · 자동매칭 포함)' · 고정 표지 04-foot·07-src·12-desc 새 글 · 12-basis 세 줄(집계 기간 · 타겟 지역 줄 빼기 · 클릭률 강조) · 07-legend 끝 '노출 N회 미만' 한 구 ·
    서술 표지 03-desc·08-note·09-desc·09-call 종류 매회차 → 고정(compare 가 그 숫자를 전부 읽는다 — 숫자를 빼도 narrative 미교체 FAIL 이 안 나게). 새 CSS·JS·색 0) →
    r2026-10-K(`convert_j_to_k` — 01 요일 카드, 사용자 결정 "추천대로 진행해줘": meta · 01 차트 카드(dailyChart) 바로 뒤 · ① 박스 앞 카드 하나(머리 '요일별 하루 평균' · 보조 줄 data-weekday="sub" ·
    캔버스 weekdayChart) · 차트 스크립트 끝(분기 도우미 뒤) 차트 블록 하나(막대 7 = 하루 평균 노출 · clicks = 하루 평균 클릭 라벨) — 캔버스 7 → 8 · 새 구역·CSS·색 0) →
    r2026-10-L(`convert_k_to_l` — 하루예산 카드, 사용자 결정 "추천대로 7건만 보여주고 진행해줘": meta · `</style>` 앞 CSS 두 줄(카드 안 접기·목록 줄) · 광고비 잔액 카드 바로 뒤
    (.kpi-row 마지막 자식 — 01 섹션 앞) 한 줄 전체 카드 하나(머리 '하루예산 · 예산 도달 멈춤' · 값·보조 줄 · 접기 하나(details.fold — 목록 = 멈춘 줄 전부 최신 위)) —
    details 6 → 7 · `.kpi-wide` 둘 · 새 구역·색 0).
    meta 가 사슬 위의 옛 판이면 `--layout` 일 때 config 판까지 차례로 변환한 뒤 값을 바꾼다. `--layout` 없이 옛 판이면 `[FAIL] apply: ApplyError: 레이아웃 판 meta r2026-10-J ≠ config …`.
  · meta 가 없는 옛 판은 `--layout` 일 때만 사슬로 변환(`convert_layout(h, LAYOUT_B)` → `convert_b_to_c` → `convert_c_to_d` → `convert_d_to_e` → `convert_e_to_f` → `convert_f_to_g` → `convert_g_to_h` →
    `convert_h_to_i` → `convert_i_to_j` → `convert_j_to_k` → `convert_k_to_l`) 뒤 값을 바꾼다.
    `--layout` 없이 옛 판이면 `[FAIL] apply: ApplyError: 레이아웃 판 meta 없음 — --layout …` (옛 배치로 쓰지 않는다). 사슬 밖 meta 는 FAIL(판 변경은 설계 회차 몫).
  · config 대조(details 수 = `markers.details` — 판 G 추가 블록 안 접기는 빼고 셈(`strip_extra`, 2026-10-15) · 분기 표지 주석 `/* saero:mobile-branch 01|06 */` 수 = `markers.mobile_branch` · 판 F 잔액 카드 표지
    `data-balance="value"`·`"sub"` 각 `markers.balance_card` · .kpi-row 안 · 판 G 추가 블록 표지 각 1(합 `markers.extra_blocks`) · 04 블록은 04 본 표 뒤 · 05 블록은 05 안 ·
    판 H 07 "나머지 N행" summary 정확히 1 · 그 접기가 정식표 wrapper 바로 뒤 · 접힌 표가 "클릭 1건 검색어" 앞 · `top_rows_07` 1 이상 정수 ·
    판 I 구역 주석 1~`markers.sections` 순서대로 · 마지막 구역 = Action items · 번호 배지 = 그 구역 번호 · placementChart·`n:10-` 표지 0 · 캔버스 = `markers.canvases` ·
    ① 칸 머리 5 · 판 J 고정 글(`check_trim` — 뺀 고정 글 0 · 클릭 단위 건 · 네 표지 고정) · 판 K 요일 카드(`check_weekday` — 표지 data-weekday card·sub = `markers.weekday_card` ·
    01 차트 카드 뒤 · ① 박스 앞 · 차트 블록 = 분기 도우미 뒤 하나 · labels 월~일) · 판 L 하루예산 카드(`check_budget` — 표지 data-budget card·value·sub·fold·summary·list =
    `markers.budget_card` · 잔액 카드 바로 뒤 · .kpi-row 마지막 자식 · 접기는 카드 안))는 사슬 끝에 한 번 — 값만 경로도 같다. 캔버스 수는 판마다(`canvases_at` — 판 K·L 8 · I·J 7).
- 바꾸는 자리(매 회차 — 변환을 건너뛴 회차에도): masthead · og:description · KPI 4 + sub 3 · 차트 min-width 2(01·06) · 차트 배열·라벨(01·02·05·06·09 — 판 H 까지는 10 placementChart 도) ·
  05 mediaChart 라벨·색 = compute `05.top5` 순서(`media_labels` — 2026-10-14, 그 전엔 값 배열만 바꿔 순위가 바뀐 날 라벨·색이 옛 순서로 남았다) ·
  02 도넛 제목 총액 · 01 표 5행(최신 위 — 2026-10-15 · 판 I 는 날짜·노출·클릭·CTR·CPC 5칸, 판 H 까지는 검색·콘텐츠 포함 7칸)·순위 5칸(오름차순 그대로) · 03 두 표(위 = 합계 + 최근 `recent_days`일 최신 위 · 접힌 표 = 나머지 날짜 최신 위) ·
  04 표(앞 2칸 = 직전 행) · 06 매칭표 2행·카드 일차·큰 숫자 · 07 정식표(판 H — 위 표 = compute 정식표 앞 `top_rows_07` 행 · 접힌 표 = 나머지, 순서 그대로) ·
  07 클릭 1건·클릭 0 목록(동률은 직전 순서) ·
  (판 J — 값만 경로도 매 회차) 07 정식표 노출 칸 쉼표 · 노출 config `ctr_few_07.min_imps` 미만 행 클릭률 '적음'(강조 0) · KPI 클릭 단위 '건' · 06 카드 = compute 06.카드(밖이 된 그룹의 카드 블록은
  서술 표지째 지우고 · 있어야 할 카드가 없으면 FAIL) · 04 이름 칸 `(M/D 신규)` 는 compute 04.신규 그룹만(그 밖은 지움) · 04 변경 기록 끝 스킬 줄 0 · 05 성별·연령대 머리 `(네이버 추정)` ·
  알 수 없음 % 는 표에 그 줄이 없는 종류만 · (판 K) 01 요일 카드 막대 data · clicks · 보조 줄(compute "01.요일" — 없으면 `[FAIL] apply: … "01.요일" 없음`) ·
  (판 L) 하루예산 카드 값·보조 줄·summary·목록 줄(compute "예산" — 없으면 `[FAIL] apply: … "예산" 없음` · 예산 읽기 실패면 '확인 못 함' · 멈춤 셈을 못 하면 그 칸 '확인 못 함') ·
  07 경쟁사표(소재구·매칭 = 직전 행, 신규 변형 = config `competitor_defaults`) · 08 TOP 10 · 08 TOP 10 밖 목록(동률은 직전 순서)·개수 줄 · 10 표 4행(판 H 까지 — 판 I 는 구역 없음) ·
  **summary 의 개수·날짜 전부**(03 "이전 N일(M/D~M/D)" · 07 정식표 "나머지 N행(클릭 a~b건 · 합 M건 · X원)"(판 H — 나머지가 없으면 "나머지 0행") ·
  07 클릭 1건·클릭 0 "(N개 · 펼치기)" · 경쟁사표 "표 N행" · 08 "(N개 지역·클릭 M건)") — 막음 M2 ·
  분기 도우미의 M 줄(`var M = {maxPx: …, printMaxH: …, row: {…}, pad: {…}, recent: {…}};` = config `report_layout.mobile`, 판 D) ·
  판 F 광고비 잔액 카드의 값·보조 줄(compute.json "잔액" — 없으면 `[FAIL] apply: … "잔액" 없음`, 실패 기록이면 "확인 못 함" · "M/D(요일) HH:MM 조회 실패") ·
  판 G 블록 둘을 표지 사이 통째로(compute.json "변경기록"·"성별연령" — 없거나 상태 ≠ ok 면 '확인 못 함' · FAIL 아님: 옛 값이 남는 길 0, precheck 의 validate·compare 가
  work/extra 와 대조해 '있는데 확인 못 함'·'없는데 값'을 잡는다). 04 변경 기록은 맨 위 줄과 같은 날짜 줄만 펼친 표, 나머지는 접기(details.fold ·
  summary "이전 N건(M/D~M/D) 펼치기" — 이전 줄이 없으면 접기 없음, 2026-10-15). 원장·합본 글자는 HTML 이스케이프(`<ID>` 가림 표시 포함).
  01·06 모바일 펼치기 버튼 문구("이전 N일(M/D~M/D) 펼치기")는 HTML 에 없다 — 도우미가 화면에서 data.labels 로 만든다(apply 기계 자리 0).
- 서술(문장)은 바꾸지 않는다 — 그 회차의 n<날짜>.py(저장소 밖 스크래치)가 서술 표지 `<!-- n:<자리>:<매회차|고정> -->` 안을 바꾼다
  (references/report-structure.md "서술 표지"). 변환·값 교체 모두 표지 안쪽 바이트를 건드리지 않는다 — 하나의 예외는 판 I 변환이 고정 표지 12-basis 의
  "KPI·01~07·10번에서 제외" 한 곳을 고치는 것(10 = 없어진 지면 구역 · 사용자 결정 2026-10-23)과 판 J 변환이 고정 표지(04-foot·07-src·07-legend·12-desc·12-basis) 안 글과
  네 표지(03-desc·08-note·09-desc·09-call)의 종류를 고치는 것(사용자 결정 2026-10-23 오후 — 그 뒤 운영 서술은 고정 표지 글을 다시 쓰지 않는다) · 판 J 값 교체가 카드 밖이 된 06 카드를
  표지째 지우는 것. summary·details 는 apply 몫.
- 앵커: `once()` 만 "정확히 하나"를 검사한다(못 찾거나 둘 이상이면 `[FAIL] apply: …` exit 1). 차트 배열의 `chart()`/`labels()` 는
  `getElementById('<id>')` 부터 다음 `new Chart` 앞까지에서 **첫 일치**를 바꾼다(없으면 FAIL, 둘이어도 FAIL 하지 않음 — 판 C 템플릿은 블록 안에 하나씩).
  파일은 끝에 한 번만 쓰므로 실패하면 작업본은 그대로다.
- 같은 compute.json 으로 두 번 돌려도 바이트가 같다(멱등 — tests/test_apply.py).
"""
import argparse
import json
import re
import sys
from html import escape as html_escape
from itertools import takewhile

from reportlib import load_config

for _s in (sys.stdout, sys.stderr):  # Windows 콘솔·Code 탭 파이프(cp949)에서 한글·기호(—) — 다른 스크립트와 같은 방식
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass


class ApplyError(Exception):
    pass


def c(n):
    return f"{n:,}"


def once(pat, rep, s, flags=0):
    new, n = re.subn(pat, rep, s, count=1, flags=flags)
    if n != 1 or len(re.findall(pat, s, flags)) != 1:
        raise ApplyError(f"앵커가 정확히 하나가 아님({len(re.findall(pat, s, flags))}개): {pat[:80]}")
    return new


def find1(s, needle, start=0):
    i = s.find(needle, start)
    if i == -1:
        raise ApplyError(f"앵커 없음: {needle[:80]}")
    return i


def tbody(s, after, rows_html, start=0, stop=None):
    """start 뒤 첫 앵커 → 그 뒤 첫 <tbody> 안을 통째로 바꾼다. (새 문자열, 옛 tbody 안) 를 돌려준다.
    stop 이 있으면 그 </tbody> 가 stop 앞이어야 한다(구역 밖 표를 덮지 않게 — 03 접힌 표)."""
    i = find1(s, after, start)
    a = find1(s, "<tbody>", i) + len("<tbody>")
    b = find1(s, "</tbody>", a)
    if stop is not None and b > stop:
        raise ApplyError(f"앵커 {after[:40]!r} 뒤 첫 <tbody> 가 구역 밖")
    return s[:a] + "\n" + rows_html + s[b:], s[a:b]


def bounds(s, n):
    """<!-- Section n: --> 부터 <!-- Section n+1: --> 앞까지 (시작, 끝)."""
    a = find1(s, f"<!-- Section {n}:")
    return a, find1(s, f"<!-- Section {n + 1}:", a)


def span_of(s, n):
    """bounds 와 같되 마지막 구역이면 끝 = 그 뒤 첫 <script>(reportlib.section 과 같은 규칙 — 판 I 의 11번 다음 액션)."""
    a = find1(s, f"<!-- Section {n}:")
    b = s.find(f"<!-- Section {n + 1}:", a)
    return a, (b if b != -1 else find1(s, "<script>", a))


def once_in(s, n, pat, rep, flags=0):
    """once 를 n 번 구역 안에서만."""
    a, b = bounds(s, n)
    return s[:a] + once(pat, rep, s[a:b], flags) + s[b:]


LAYOUT_META = re.compile(r'<meta name="report-layout" content="([^"]*)">')
DETAILS = re.compile(r"<details(?:\s[^>]*)?>")

FOLD_CSS = """  /* 접기(레이아웃 판 r2026-10-B 이후, 2026-10-06) — details.fold(태그 이름을 꺾쇠로 쓰지 말 것: validate 태그 짝이 셈): 03 이전 날짜 · 07 클릭 1건·클릭 0 목록 · 07 경쟁사표 · 08 TOP 10 밖.
     기본 닫힘. 펼치면 아래 스크립트가 가로 스크롤 안내를 다시 맞추고, 인쇄할 때는 전부 펼쳤다가 되돌린다(css-and-layout.md "접기 안내") */
  .fold > summary{cursor:pointer;}
  .fold-more{font-size:12px;font-weight:700;color:var(--mint-dark);}
  .fold[open] > .fold-more{margin-bottom:8px;}
"""
RESIZE = "  window.addEventListener('resize', function(){ clearTimeout(t); t = setTimeout(sync, 200); });\n"
FOLD_JS = """  // 접기(details — 레이아웃 판 r2026-10-B 이후): 펼칠 때 안쪽 표의 안내·페이드를 다시 맞추고, 인쇄할 때는 닫힌 것을 전부 펼쳤다가 원래대로
  document.querySelectorAll('details').forEach(function(d){ d.addEventListener('toggle', sync); });
  var folded = [];
  window.addEventListener('beforeprint', function(){
    folded = Array.prototype.filter.call(document.querySelectorAll('details'), function(d){ return !d.open; });
    folded.forEach(function(d){ d.open = true; });
  });
  window.addEventListener('afterprint', function(){ folded.forEach(function(d){ d.open = false; }); folded = []; });
"""
LIST = r'(\s*<div [^>]*line-height:1\.9;">.*?</div>)'  # 목록 div — validate·compare·listblock 이 "앵커 뒤 첫 line-height:1.9;\">" 로 읽는 자리


def convert_layout(h, lay):
    """옛 판(meta 없음 · details 0) → 레이아웃 판 뼈대. 값(행·목록·summary 개수)은 뒤의 apply 가 채운다.
    서술 표지 안쪽은 건드리지 않는다 — 머리글 div·표 wrapper·목록 div 를 details/summary 로 감싸고 meta·CSS·스크립트만 넣는다."""
    if DETAILS.search(h):
        raise ApplyError(f"레이아웃 판 meta 가 없는데 <details> 가 {len(DETAILS.findall(h))}개 — 손으로 고친 판으로 보임, 변환하지 않음")
    lid = lay["layout_id"]
    h = once(r'(<meta charset="UTF-8">\n)', lambda m: m.group(1) + f'<meta name="report-layout" content="{lid}">\n', h)
    h = once(r"(\n</style>)", lambda m: "\n" + FOLD_CSS.rstrip("\n") + m.group(1), h)
    h = once(re.escape(RESIZE), lambda m: RESIZE + FOLD_JS, h)

    # 03 — 표 아래에 접힌 표(같은 머리글, 빈 tbody — 행·summary 는 값 교체가 쓴다)
    a, b = bounds(h, 3)
    s = h[a:b]
    if s.count("<table>") != 1:
        raise ApplyError(f"03 구역 표가 1개가 아님({s.count('<table>')}개)")
    th = re.search(r"<thead>.*?</thead>", s, re.S)
    if not th:
        raise ApplyError("03 구역 <thead> 없음")

    def fold3(m):
        ind = m.group(2)
        return (m.group(0) + f'{ind}<details class="fold" style="margin-top:10px;">\n'
                f'{ind}  <summary class="fold-more">이전 0일 펼치기</summary>\n'
                f'{ind}  <div style="overflow-x:auto;" class="wide-table">\n{ind}  <table>\n{ind}    {th.group(0)}\n'
                f'{ind}    <tbody>\n{ind}    </tbody>\n{ind}  </table>\n{ind}  </div>\n{ind}</details>\n')
    h = h[:a] + once(r"(</table>\n)([ \t]*)</div>\n", fold3, s) + h[b:]

    # 07 — 클릭 1건·클릭 0 목록: 머리글 div → summary(앵커 문구 그대로 + 개수), 목록 div(line-height:1.9;) 는 details 안 그대로
    def fold_list(head):
        def r(m):
            ind = m.group(1)
            return f'\n{ind}<details class="fold">\n{ind}<summary {m.group(2)}>{head}</summary>{m.group(3)}\n{ind}</details>'
        return r
    h = once_in(h, 7, r'\n([ \t]*)<div (style="[^"]*")>클릭 1건 검색어</div>' + LIST,
                fold_list('클릭 1건 검색어 <span style="font-weight:400;">(0개 · 펼치기)</span>'), re.S)
    h = once_in(h, 7, r'\n([ \t]*)<div (style="[^"]*")>노출은 있으나 클릭 0건인 검색어 <span style="font-weight:400;">\(노출 5회 이상만\)</span></div>' + LIST,
                fold_list('노출은 있으나 클릭 0건인 검색어 <span style="font-weight:400;">(노출 5회 이상 0개 · 펼치기)</span>'), re.S)
    # 07 경쟁사표 — 머리글 div "경쟁사 브랜드명 검색어"(compute·apply·validate 앵커) 그대로, 표 wrapper 만 details 안으로
    h = once_in(h, 7, r'(경쟁사 브랜드명 검색어</div>\n)([ \t]*)(<div style="overflow-x:auto;" class="wide-table">.*?</table>\s*</div>)',
                lambda m: (f'{m.group(1)}{m.group(2)}<details class="fold">\n{m.group(2)}<summary class="fold-more">표 0행 · 펼치기</summary>\n'
                           f'{m.group(2)}{m.group(3)}\n{m.group(2)}</details>'), re.S)
    # 08 — TOP 10 밖: sub-head → summary("(N개 지역·클릭 M건)" 괄호 그대로, "· 펼치기" 는 괄호 밖), 목록 div 만 안으로(각주 note 는 밖)
    h = once_in(h, 8, r'\n([ \t]*)<div (class="sub-head"[^>]*)>(TOP 10 외[^<]*<span[^>]*>\(\d+개 지역·클릭 \d+건\)</span>)</div>' + LIST,
                lambda m: f'\n{m.group(1)}<details class="fold">\n{m.group(1)}<summary {m.group(2)}>{m.group(3)} · 펼치기</summary>{m.group(4)}\n{m.group(1)}</details>', re.S)
    n = len(DETAILS.findall(h))
    if n != int(lay["markers"]["details"]):
        raise ApplyError(f"변환 뒤 details {n}개 ≠ config report_layout.markers.details {lay['markers']['details']}")
    return h


# ── 판 C(r2026-10-C, 2026-10-06 — 01 일별 추이 모바일 차트 회차 1, 설계안 A): 01·06 모바일 가로 막대 ──
# 옛 판 → B 단계 값(config 를 C 로 올린 뒤에도 사슬 중간 단계는 이 값으로 돈다 — convert_layout 의 meta·details 대조)
LAYOUT_B = {"layout_id": "r2026-10-B", "markers": {"details": 5}}
LAYOUT_C = "r2026-10-C"
LAYOUT_D = "r2026-10-D"
LAYOUT_E = "r2026-10-E"
BRANCH = re.compile(r"/\* saero:mobile-branch (01|06) \*/")
M_LINE_C = re.compile(r'var M = \{maxPx: \d+, printMaxH: \d+, row: \{"01": \d+, "06": \d+\}, pad: \{"01": \d+, "06": \d+\}\};')   # 판 C 도우미의 M 줄(사슬 중간 단계)

# CSS·JS 주석에 태그 이름을 꺾쇠로 쓰지 말 것(validate 태그 짝·apply details 수가 셈) · 새 색 0(기존 ::after 와 같은 값)
MOBILE_CSS = """  /* 왼쪽 페이드(레이아웃 판 r2026-10-C, 2026-10-06) — PC 01·06 차트는 최신 쪽(오른쪽 끝)에서 시작하므로 왼쪽으로 이전 날짜가 이어짐을 알린다.
     맨 왼쪽(.at-start)이면 숨김 — 아래 안내 스크립트가 at-end 와 같이 맞춘다(css-and-layout.md "가로 스크롤 안내 자동화"). 모바일 가로 막대는 넘침이 없어 페이드가 없다 */
  .scroll-fade::before{
    content:"";position:absolute;top:0;left:0;width:38px;height:100%;
    background:linear-gradient(to left, rgba(255,255,255,0), var(--card) 85%);
    pointer-events:none;opacity:1;transition:opacity .15s ease;
  }
  .scroll-fade.at-start::before{opacity:0;}
"""

# 01·06 블록 — 한 스크립트 안 직렬 실행이라 이 시점엔 분기 도우미가 아직 없다: 제자리에서 PC 모양으로 만들고 큐에 넣기만 한다.
# apply chart()/labels() 앵커가 사는 순서: getElementById → labels: [ (블록 안 하나) → label: '…', data: [ → 그 뒤에야 첫 new Chart(
# PC 옵션 값 = 판 B 배포본 그대로(06 은 날짜축 autoSkip:false 를 명시). 배열은 data 하나 — 모바일은 같은 객체로 다시 그린다(숫자 1벌).
CHART01_C = """/* saero:mobile-branch 01 */
(function(){  // 판 C: PC 는 세로 콤보 그대로 · 화면 폭 ≤ M.maxPx 이면 차트 스크립트 끝 분기 도우미가 같은 data 로 가로 막대(날짜 세로축·최신 위)를 다시 만든다
  var canvas = document.getElementById('dailyChart');
  var data = {
    labels: [],
    datasets: [
      {
        type: 'bar',
        label: '노출수',
        data: [],
        backgroundColor: '#cdeee7',
        borderRadius: 6,
        order: 1
      },
      {
        type: 'line',
        label: '총비용(원)',
        data: [],
        borderColor: mintDark,
        backgroundColor: mintDark,
        tension: 0.35,
        pointBackgroundColor: mintDark,
        order: 0
      }
    ]
  };
  function axes(key, ids){ data.datasets.forEach(function(d, i){ delete d.xAxisID; delete d.yAxisID; d[key] = ids[i]; }); }
  function pc(){
    axes('yAxisID', ['y', 'y1']);
    data.datasets[0].datalabels = {display: true, anchor: 'start', align: 'top', offset: 4, color: ink, font: {size:11, weight:'700'}, formatter: (v) => v.toLocaleString()};
    data.datasets[1].borderWidth = 3;
    data.datasets[1].pointRadius = 5;
    data.datasets[1].datalabels = {display: true, align: 'top', anchor: 'end', offset: 8, clip: false, color: ink, font: {size:11, weight:'600'}, formatter: (v) => v.toLocaleString() + '원'};
    return {
      type: 'bar',
      data: data,
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: {mode:'index', intersect:false},
        layout: { padding: {top: 24} },
        plugins: {
          legend: {position:'bottom', labels:{usePointStyle:true, boxWidth:8}},
        },
        scales: {
          x: {grid:{display:false}, ticks:{font:{size:10.5}, maxRotation:0, autoSkip:false}},
          y: {position:'left', grid:{color:grid}, title:{display:true,text:'노출수',font:{size:11}}},
          y1:{position:'right', grid:{display:false}, title:{display:true,text:'비용(원)',font:{size:11}}}
        }
      }
    };
  }
  function costGap(ctx){  // 모바일 비용 라벨 간격 — 점이 같은 행의 노출 라벨(막대 시작 쪽) 안쪽이면 그 라벨 상자 오른쪽 끝 + 4px 뒤에서 시작(글자 겹침 0)
    var ch = ctx.chart, bs = ch.scales.x, cs = ch.scales.x1, i = ctx.dataIndex, c2 = ch.ctx;
    if (!bs || !cs) return 8;
    c2.save(); c2.font = '700 11px ' + Chart.defaults.font.family;
    var w = c2.measureText(Number(data.datasets[0].data[i]).toLocaleString()).width;
    c2.restore();
    return Math.max(8, bs.getPixelForValue(0) + 4 + w + 8 + 4 - cs.getPixelForValue(data.datasets[1].data[i]));
  }
  function mobile(){
    axes('xAxisID', ['x', 'x1']);
    data.datasets[0].datalabels = {display: true, anchor: 'start', align: 'right', offset: 4, color: ink, font: {size:11, weight:'700'}, formatter: (v) => v.toLocaleString()};
    data.datasets[1].borderWidth = 2;
    data.datasets[1].pointRadius = 4;
    data.datasets[1].datalabels = {display: true, anchor: 'center', align: 'right', offset: costGap, clip: false, color: ink, font: {size:11, weight:'600'}, formatter: (v) => v.toLocaleString() + '원'};
    return {
      type: 'bar',
      data: data,
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        interaction: {mode:'index', intersect:false},
        layout: { padding: {right: 64} },
        plugins: {
          legend: {position:'bottom', labels:{usePointStyle:true, boxWidth:8}},
        },
        scales: {
          y: {reverse:true, grid:{display:false}, ticks:{font:{size:10.5}, autoSkip:false}},
          x: {position:'top', grid:{color:grid}, title:{display:true,text:'노출수',font:{size:11}}},
          x1:{position:'bottom', grid:{display:false}, title:{display:true,text:'비용(원)',font:{size:11}}}
        }
      }
    };
  }
  var ch = null;
  try { ch = new Chart(canvas, pc()); } catch (e) {}
  (window.__saeroMobileQ = window.__saeroMobileQ || []).push({key: '01', canvas: canvas, data: data, pc: pc, mobile: mobile, chart: ch});
})();
"""

CHART06_C = """/* saero:mobile-branch 06 */
(function(){  // 판 C: PC 는 그대로 · 화면 폭 ≤ M.maxPx 이면 가로(날짜 세로축·최신 위, 순위축 1 이 오른쪽)에 순위 라벨 — 정의·전 기간 배열 그대로
  var canvas = document.getElementById('rankChart');
  var data = {
    labels: [],
    datasets: [{
      label: '평균노출순위',
      data: [],
      borderColor: mintDark,
      backgroundColor: 'rgba(69,206,179,0.12)',
      borderWidth: 3,
      tension: 0.35,
      pointBackgroundColor: mintDark,
      fill: true
    }]
  };
  function title(){ return {display:true, text:'파워링크(노원역필라테스) 일별 평균순위 · 낮을수록 상단', align:'start', font:{size:12,weight:'600'}, color: ink, padding:{bottom:14}}; }
  function pc(){
    delete data.datasets[0].datalabels;
    data.datasets[0].pointRadius = 5;
    return {
      type: 'line',
      data: data,
      options: {
        maintainAspectRatio:false,
        responsive:true,
        plugins:{
          legend:{display:false},
          title: title()
        },
        scales:{
          y:{reverse:true, min:1, grid:{color:grid}, title:{display:true,text:'순위',font:{size:11}}, ticks:{stepSize:1}},
          x:{grid:{display:false}, ticks:{autoSkip:false}}
        }
      }
    };
  }
  function mobile(){
    data.datasets[0].pointRadius = 4;
    data.datasets[0].datalabels = {display: true, anchor: 'center', align: 'right', offset: 8, color: ink, font: {size:10.5, weight:'600'}, formatter: (v) => v.toFixed(2)};
    return {
      type: 'line',
      data: data,
      options: {
        indexAxis: 'y',
        maintainAspectRatio:false,
        responsive:true,
        layout: { padding: {right: 40} },
        plugins:{
          legend:{display:false},
          title: title()
        },
        scales:{
          x:{reverse:true, min:1, position:'top', grid:{color:grid}, title:{display:true,text:'순위',font:{size:11}}, ticks:{stepSize:1}},
          y:{reverse:true, offset:true, grid:{display:false}, ticks:{font:{size:10.5}, autoSkip:false}}
        }
      }
    };
  }
  var ch = null;
  try { ch = new Chart(canvas, pc()); } catch (e) {}
  (window.__saeroMobileQ = window.__saeroMobileQ || []).push({key: '06', canvas: canvas, data: data, pc: pc, mobile: mobile, chart: ch});
})();
"""

# 판 C 분기 도우미(차트 스크립트 끝, 한 번) — @@M@@ 자리에 판 C M 줄(m_line_c). 사슬 중간 단계(B → C)와 C → D 변환의 대조 기준으로만 쓴다(판 D 는 아래 MOBILE_JS).
# getElementById('dailyChart'|'rankChart') 리터럴을 쓰지 않는다(apply·compare 의 첫 일치 앵커).
MOBILE_JS_C = """
/* saero:mobile-helper — 판 C(r2026-10-C, 2026-10-06) 01·06 분기 도우미(차트 스크립트 끝, 한 번).
   위 01·06 블록은 제자리에서 PC 모양으로 만들고 큐(window.__saeroMobileQ)에 넣기만 한다 — 한 스크립트 안 직렬 실행이라 이 도우미는 그 뒤에 정의된다.
   화면 폭 ≤ M.maxPx(= 배포본 CSS 모바일 경계)이면 같은 data 로 가로 막대를 다시 만들고(컨테이너 높이 = 날짜 수 × M.row + M.pad, 원래 min-width·height 는 보관했다가 PC 복귀 때 복원),
   회전·창 크기(matchMedia change)에 다시 판정한다(상태 비교 · 동기 · 안내 sync 직접 · PC 면 최신 쪽 스크롤). 인쇄 중에는 판정을 잠그고,
   모바일이면 01·06 높이를 M.printMaxH 이하로 줄여 한 쪽 안에 찍은 뒤(afterprint) 되돌린다. M 줄은 apply 가 매 회차 config report_layout.mobile 로 다시 쓴다(기계 자리). */
(function(){
  @@M@@
  var mqOk = ('matchMedia' in window);
  var mq = mqOk ? window.matchMedia('(max-width: ' + M.maxPx + 'px)') : null;
  var items = [], state = {mobile: false, printing: false};
  function restore(b){ if (b.dataset.minwidth !== undefined) { b.style.minWidth = b.dataset.minwidth; b.style.height = b.dataset.height; } }
  function build(it, toMobile){
    var b = it.canvas.parentElement;
    try {
      if (it.chart) { it.chart.destroy(); it.chart = null; }
      if (toMobile) {
        if (b.dataset.minwidth === undefined) { b.dataset.minwidth = b.style.minWidth; b.dataset.height = b.style.height; }
        b.style.minWidth = '0';
        b.style.height = (it.data.labels.length * M.row[it.key] + M.pad[it.key]) + 'px';
        it.chart = new Chart(it.canvas, it.mobile());
      } else {
        restore(b);
        it.chart = new Chart(it.canvas, it.pc());
      }
    } catch (e) {
      it.chart = null;
      try { var s = Chart.getChart(it.canvas); if (s) s.destroy(); restore(b); it.chart = new Chart(it.canvas, it.pc()); } catch (e2) {}
    }
  }
  function scrollEnd(){
    if (state.mobile) return;
    items.forEach(function(it){
      var s = it.canvas.closest ? it.canvas.closest('.scroll-x') : null;
      if (!s) return;
      s.scrollLeft = s.scrollWidth;
      try { s.dispatchEvent(new Event('scroll')); } catch (e) {}
    });
  }
  function judge(){
    var m = !!(mqOk && mq.matches);
    if (state.printing || m === state.mobile) return;
    state.mobile = m;
    items.forEach(function(it){ build(it, m); });
    try { if (window.__saeroSync) window.__saeroSync(); } catch (e) {}
    if (!m) scrollEnd();
  }
  window.addEventListener('beforeprint', function(){
    state.printing = true;
    if (!state.mobile) return;
    items.forEach(function(it){
      try {
        var b = it.canvas.parentElement;
        it.printH = b.style.height;
        b.style.height = Math.min(parseFloat(b.style.height) || b.clientHeight, M.printMaxH) + 'px';
        if (it.chart) { it.chart.resize(); it.chart.update('none'); }
      } catch (e) {}
    });
  });
  window.addEventListener('afterprint', function(){
    if (state.mobile) items.forEach(function(it){
      try {
        if (it.printH !== undefined) { it.canvas.parentElement.style.height = it.printH; delete it.printH; }
        if (it.chart) { it.chart.resize(); it.chart.update('none'); }
      } catch (e) {}
    });
    state.printing = false;
  });
  window.__saeroMobile = {M: M, items: items, state: state, build: build, judge: judge, scrollEnd: scrollEnd};
  (window.__saeroMobileQ || []).forEach(function(it){ items.push(it); if (mqOk && mq.matches) build(it, true); }); window.__saeroMobileQ = []; state.mobile = !!(mqOk && mq.matches);
  if (mqOk) { if (mq.addEventListener) mq.addEventListener('change', judge); else if (mq.addListener) mq.addListener(judge); }
})();
"""

# ── 판 D(r2026-10-D, 2026-10-07 — 01 모바일 기간 접기): 모바일 01·06 처음 최근 mobile.recent_days 일 + 펼치기 버튼(01·06 따로) ──
# 배열·min-width·details·태그는 그대로(HTML 1벌) — 접는 것은 화면만. 버튼은 도우미가 모바일에서 카드 아래에 만든다(HTML 텍스트에 태그 0).
MOBILE_CSS_D = """  /* 01·06 모바일 펼치기 버튼(레이아웃 판 r2026-10-D, 2026-10-07) — 차트 스크립트 끝 분기 도우미가 모바일에서만 차트 카드 아래에 만든다(HTML 에는 없음).
     글꼴·색은 03 접기 summary 와 같은 .fold-more 를 같이 달고, 여기서는 버튼 기본 모양(테두리·배경·안쪽 여백·글꼴 묶음)만 지운다 — 새 색 0 */
  .chart-fold{display:block;width:100%;margin:2px 0 0;padding:6px 0;border:0;background:none;font-family:inherit;line-height:1.5;text-align:left;cursor:pointer;-webkit-appearance:none;appearance:none;}
"""

# 01 비용 라벨 간격(costGap) — 판 D 는 그리는 범위(최근 날짜만)를 잘라 그리므로 ctx.dataIndex 는 그 범위 안 번호다: 블록 data 대신 차트가 그리는 data 를 읽는다
COSTGAP_C_TO_D = (("Number(data.datasets[0].data[i])", "Number(ch.data.datasets[0].data[i])"),
                  ("cs.getPixelForValue(data.datasets[1].data[i])", "cs.getPixelForValue(ch.data.datasets[1].data[i])"))

# 판 D 분기 도우미(차트 스크립트 끝, 한 번) — @@M@@ 자리에 config M 줄(m_line). getElementById('dailyChart'|'rankChart') 리터럴을 쓰지 않는다(apply·compare 의 첫 일치 앵커).
MOBILE_JS = """
/* saero:mobile-helper — 판 D(r2026-10-D, 2026-10-07) 01·06 분기 도우미(차트 스크립트 끝, 한 번 — 판 C 도우미 + 모바일 기간 접기).
   위 01·06 블록은 제자리에서 PC 모양으로 만들고 큐(window.__saeroMobileQ)에 넣기만 한다 — 한 스크립트 안 직렬 실행이라 이 도우미는 그 뒤에 정의된다.
   화면 폭 ≤ M.maxPx(= 배포본 CSS 모바일 경계)이면 같은 data 로 가로 막대를 다시 만든다 — 처음에는 최근 M.recent 일만(최신 위 · 배열은 1벌 그대로, 그리는 범위만 자른다).
   날짜가 그보다 많으면 차트 카드 아래 펼치기 버튼(03 접기 summary 와 같은 .fold-more · 문구 "이전 N일(M/D~M/D) 펼치기" 는 data.labels 에서 만든다)이
   전 기간 ↔ 최근을 오간다(01·06 따로 · 문구는 그대로 · 접을 때는 버튼이 그 자리에 남는다). 컨테이너 높이 = 그리는 날짜 수 × M.row + M.pad
   (원래 min-width·height 는 보관했다가 PC 복귀 때 복원). 회전·창 크기(matchMedia change)에 다시 판정한다(상태 비교 · 동기 · 안내 sync 직접 ·
   PC 면 버튼을 걷고 최신 쪽 스크롤 · 모바일로 들어오면 접힘부터). 인쇄 중에는 판정을 잠그고, 모바일이면 접힌 차트를 전 기간으로 다시 그려(애니메이션 없이)
   01·06 높이를 M.printMaxH 이하로 줄여 한 쪽 안에 찍은 뒤(afterprint) 원래 접힘·높이로 되돌린다 — 종이에 날짜 누락 0(03 접기를 인쇄 때 펼치는 것과 같은 원칙).
   M 줄은 apply 가 매 회차 config report_layout.mobile 로 다시 쓴다(기계 자리). 버튼은 화면에만 있다(HTML 텍스트에 없음 — 태그 짝·details 수 그대로). */
(function(){
  @@M@@
  var mqOk = ('matchMedia' in window);
  var mq = mqOk ? window.matchMedia('(max-width: ' + M.maxPx + 'px)') : null;
  var items = [], state = {mobile: false, printing: false};
  function restore(b){ if (b.dataset.minwidth !== undefined) { b.style.minWidth = b.dataset.minwidth; b.style.height = b.dataset.height; } }
  function hidden(it){ var n = it.data.labels.length, k = M.recent[it.key]; return (k > 0 && n > k) ? n - k : 0; }   // 접는 앞쪽 날짜 수(0 = 접지 않음 · 버튼 없음)
  function draw(it, full, quiet){   // 모바일 모양 — full 이면 전 기간, 아니면 최근 M.recent 일(앞쪽 날짜는 그리지 않는다 · 데이터셋 설정은 얕은 복사로 같이)
    var d = it.data, from = full ? 0 : hidden(it);
    if (it.chart) { it.chart.destroy(); it.chart = null; }
    it.canvas.parentElement.style.height = ((d.labels.length - from) * M.row[it.key] + M.pad[it.key]) + 'px';
    var cfg = it.mobile();
    if (from) cfg.data = {labels: d.labels.slice(from), datasets: d.datasets.map(function(s){ var o = {}, k; for (k in s) o[k] = s[k]; o.data = s.data.slice(from); return o; })};
    if (quiet) cfg.options.animation = false;
    it.chart = new Chart(it.canvas, cfg);
  }
  function button(it, on){   // 차트 카드 아래 펼치기 버튼 — 모바일이고 접을 날짜가 있을 때만(없으면 걷는다)
    var n = on ? hidden(it) : 0, L = it.data.labels;
    if (!n) { if (it.btn && it.btn.parentNode) it.btn.parentNode.removeChild(it.btn); it.btn = null; return; }
    if (!it.btn) {
      var card = it.canvas.closest ? it.canvas.closest('.card') : null;
      if (!card) return;
      it.btn = document.createElement('button');
      it.btn.type = 'button';
      it.btn.className = 'fold-more chart-fold';
      it.btn.addEventListener('click', function(){ toggle(it); });
      card.appendChild(it.btn);
    }
    it.btn.textContent = '이전 ' + n + '일(' + String(L[0]).split('(')[0] + '~' + String(L[n - 1]).split('(')[0] + ') 펼치기';
    it.btn.setAttribute('aria-expanded', it.open ? 'true' : 'false');
  }
  function build(it, toMobile){
    var b = it.canvas.parentElement;
    try {
      if (it.chart) { it.chart.destroy(); it.chart = null; }
      if (toMobile) {
        if (b.dataset.minwidth === undefined) { b.dataset.minwidth = b.style.minWidth; b.dataset.height = b.style.height; }
        b.style.minWidth = '0';
        button(it, true);
        draw(it, it.open || !it.btn, false);   // 버튼이 없으면(접을 날짜 없음·카드 못 찾음) 전 기간 — 펼칠 길 없는 접힘 0
      } else {
        button(it, false);
        restore(b);
        it.chart = new Chart(it.canvas, it.pc());
      }
    } catch (e) {
      it.chart = null;
      try { button(it, false); var s = Chart.getChart(it.canvas); if (s) s.destroy(); restore(b); it.chart = new Chart(it.canvas, it.pc()); } catch (e2) {}
    }
  }
  function toggle(it){   // 펼치기 버튼 — 펼치면 전 기간, 다시 누르면 최근만(문구 그대로). 접을 때는 위 차트가 줄어든 만큼 올려 버튼을 그 자리에 둔다
    if (state.printing || !state.mobile || !it.btn) return;
    var bt = it.btn, top = bt.getBoundingClientRect().top;
    it.open = !it.open;
    build(it, true);
    if (!it.open && it.btn === bt) { var dy = bt.getBoundingClientRect().top - top; if (dy) window.scrollBy(0, dy); }
  }
  function scrollEnd(){
    if (state.mobile) return;
    items.forEach(function(it){
      var s = it.canvas.closest ? it.canvas.closest('.scroll-x') : null;
      if (!s) return;
      s.scrollLeft = s.scrollWidth;
      try { s.dispatchEvent(new Event('scroll')); } catch (e) {}
    });
  }
  function judge(){
    var m = !!(mqOk && mq.matches);
    if (state.printing || m === state.mobile) return;
    state.mobile = m;
    items.forEach(function(it){ it.open = false; build(it, m); });
    try { if (window.__saeroSync) window.__saeroSync(); } catch (e) {}
    if (!m) scrollEnd();
  }
  window.addEventListener('beforeprint', function(){
    state.printing = true;
    if (!state.mobile) return;
    items.forEach(function(it){
      try {
        var b = it.canvas.parentElement;
        it.printH = b.style.height;
        if (it.btn && !it.open) { it.printFold = true; draw(it, true, true); }   // 접힌 차트는 전 기간으로(종이에 날짜 누락 0)
        b.style.height = Math.min(parseFloat(b.style.height) || b.clientHeight, M.printMaxH) + 'px';
        if (it.chart) { it.chart.resize(); it.chart.update('none'); }
      } catch (e) {}
    });
  });
  window.addEventListener('afterprint', function(){
    if (state.mobile) items.forEach(function(it){
      try {
        if (it.printFold) { delete it.printFold; draw(it, false, true); }   // 원래 접힘(높이는 draw 가 다시)
        else if (it.printH !== undefined) it.canvas.parentElement.style.height = it.printH;
        delete it.printH;
        if (it.chart) { it.chart.resize(); it.chart.update('none'); }
      } catch (e) {}
    });
    state.printing = false;
  });
  window.__saeroMobile = {M: M, items: items, state: state, build: build, judge: judge, scrollEnd: scrollEnd};
  (window.__saeroMobileQ || []).forEach(function(it){ it.open = false; items.push(it); if (mqOk && mq.matches) build(it, true); }); window.__saeroMobileQ = []; state.mobile = !!(mqOk && mq.matches);
  if (mqOk) { if (mq.addEventListener) mq.addEventListener('change', judge); else if (mq.addListener) mq.addListener(judge); }
})();
"""

# 가로 안내 스크립트(별도 script) — S(스크롤 시작 최신 쪽)·회전 규약 네 줄. (c)(d) 는 FOLD_JS 마지막 줄 뒤.
AFTERPRINT = "  window.addEventListener('afterprint', function(){ folded.forEach(function(d){ d.open = false; }); folded = []; });\n"
SYNC_JS = ("  window.__saeroSync = sync; // 판 C: 01·06 분기 도우미(차트 스크립트 끝)가 회전 뒤 안내·페이드를 바로 다시 맞춘다\n"
           "  window.addEventListener('load', function(){ setTimeout(function(){ if (window.__saeroMobile) window.__saeroMobile.scrollEnd(); }, 0); }); "
           "// 판 C: PC 01·06 은 최신 쪽(오른쪽 끝)에서 시작 — load 의 sync(래퍼 감싸기) 뒤\n")


M_LINE = re.compile(r'var M = \{maxPx: \d+, printMaxH: \d+, row: \{"01": \d+, "06": \d+\}, pad: \{"01": \d+, "06": \d+\}, recent: \{"01": \d+, "06": \d+\}\};')

# ── 판 E(r2026-10-E, 2026-10-08 — 01 모바일 터치 날짜): 01 모바일 모양(가로 막대 · indexAxis 'y')의 interaction 에 axis:'y' ──
# Chart.js 4 의 index 모드는 axis 를 안 주면 x(가로 거리)로 가장 가까운 요소를 고른다 — 날짜가 세로로 쌓인 모바일 01 에서는 터치한 줄과 무관하게
# 가로 위치가 비슷한 막대 끝·비용 점의 날짜 팝업이 떴다(배포본 10-08 재현: 10/7 줄 왼쪽 → 9/25). 앵커 = 01 mobile() 의 interaction 줄 + 바로 다음 padding 줄
# (PC 모양 padding top:24 · 09 hourlyChart 들여쓰기 4칸과 갈린다 — 정확히 하나). 판 C·D 템플릿(CHART01_C)은 사슬 중간 단계라 그대로 둔다.
TOUCH_D_TO_E = ("        interaction: {mode:'index', intersect:false},\n        layout: { padding: {right: 64} },",
                "        interaction: {mode:'index', intersect:false, axis:'y'},\n        layout: { padding: {right: 64} },")

# ── 판 F(r2026-10-F, 2026-10-09 — 광고비 잔액 카드): KPI 카드 넷 아래 한 줄 전체 카드 하나(.kpi-row 다섯째 자식 · 데스크톱·모바일 같은 모양) ──
# 카드 넷 마크업은 그대로 두고 넷째 카드(총 광고비 — "클릭당 평균 N원" sub) 바로 뒤, .kpi-row 닫힘 앞에 넣는다. 값·보조 줄은 data-balance 표지 안 — 매 회차 apply 가
# compute.json "잔액"(← balance.py 가 읽은 비즈머니 · compute.py --balance)으로 둘 다 다시 쓴다(실패 기록이면 "확인 못 함" — 옛 값이 새 시각과 같이 남는 길 0).
# data-balance 속성 덕분에 기존 KPI 앵커(validate parse_kpi_tiles · apply 총 광고비 once · compare _kpi 의 sub 순번)에 잡히지 않는다. 새 색 0(accent = 넷째 카드 값).
LAYOUT_F = "r2026-10-F"
CARD_LAYOUTS = ("r2026-10-F", "r2026-10-G", "r2026-10-H", "r2026-10-I", "r2026-10-J", "r2026-10-K", "r2026-10-L")   # 잔액 카드가 있는 판(apply 가 값을 쓰고 표지 수를 대조하는 판 — 판 G·H·I·J·K·L 도 잔액 카드 그대로)
BALANCE_CSS = """  /* 광고비 잔액 카드(레이아웃 판 r2026-10-F, 2026-10-09) — KPI 카드 넷 아래 한 줄 전체(데스크톱 4칸·모바일 2칸 모두 grid-column 1 / -1). 모양·색은 .kpi 그대로 — 새 색 0.
     값·보조 줄(data-balance)은 scripts/apply.py 가 매 회차 compute.json 의 잔액(scripts/balance.py 가 읽은 비즈머니)으로 쓴다(기계 자리) */
  .kpi-wide{grid-column:1 / -1;}
"""
BALANCE_CARD = """    <div class="kpi kpi-wide" style="--accent:#1c2b2a;">
      <div class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 7V5.5A1.5 1.5 0 0 0 17.5 4H5a2 2 0 0 0 0 4h14a1 1 0 0 1 1 1v3"/><path d="M3 6v12a2 2 0 0 0 2 2h14a1 1 0 0 0 1-1v-3"/><path d="M21 12h-4a2 2 0 0 0 0 4h4z"/></svg></div>
      <div class="label">광고비 잔액</div>
      <div class="value" data-balance="value">확인 못 함</div>
      <div class="sub" data-balance="sub">—</div>
    </div>
"""
KPI_END = r'(<div class="sub">클릭당 평균 [\d,]+원</div>\n    </div>\n)(  </div>\n)'   # 넷째 카드 끝 + .kpi-row 닫힘(정확히 하나)
BAL_VALUE = r'(<div class="value" data-balance="value">)[^\n]*?(</div>)'
BAL_SUB = r'(<div class="sub" data-balance="sub">)[^<\n]*(</div>)'
BAL_STAMP = re.compile(r"\d{1,2}/\d{1,2}\([월화수목금토일]\) \d{2}:\d{2}")


def m_line_c(lay):
    """판 C 도우미의 M 줄(사슬 중간 단계 B → C 전용 — 판 D 변환이 도우미째 바꾼다)."""
    m = lay["mobile"]
    row, pad = m["row_px"], m["pad_px"]
    return (f'var M = {{maxPx: {int(m["max_px"])}, printMaxH: {int(m["print_max_height_px"])}, '
            f'row: {{"01": {int(row["01"])}, "06": {int(row["06"])}}}, pad: {{"01": {int(pad["01"])}, "06": {int(pad["06"])}}}}};')


def m_line(lay):
    """config report_layout.mobile → 판 D 분기 도우미의 M 줄(한 줄 리터럴 — 매 회차 기계 자리). recent = 모바일 처음 그리는 최근 일수(01·06)."""
    rec = lay["mobile"]["recent_days"]
    return m_line_c(lay)[:-2] + f', recent: {{"01": {int(rec["01"])}, "06": {int(rec["06"])}}}}};'


def chart_block(h, cid, tpl):
    """`new Chart(document.getElementById('<cid>'), {` 부터 그 뒤 첫 `\\n});\\n` 까지(끝 포함)를 tpl 로. 시작이 정확히 하나·블록 안 new Chart 하나여야."""
    start = f"new Chart(document.getElementById('{cid}'), {{"
    if h.count(start) != 1:
        raise ApplyError(f"차트 블록 시작 {start!r} 가 정확히 하나가 아님({h.count(start)}개)")
    i = h.index(start)
    j = h.find("\n});\n", i)
    if j == -1:
        raise ApplyError(f"차트 블록 {cid} 끝(첫 줄머리 '}});') 없음")
    j += len("\n});\n")
    if h.count("new Chart(", i, j) != 1:
        raise ApplyError(f"차트 블록 {cid} 안에 new Chart 가 {h.count('new Chart(', i, j)}개 — 블록 끝을 잘못 찾음")
    return h[:i] + tpl + h[j:]


MEDIA_LAB = re.compile(r"(labels:\s*\[)((?:\s*\[[^\[\]]*\]\s*,?)*)(\s*\])")
MEDIA_COL = re.compile(r"(backgroundColor:\s*\[)([^\]]*)(\])")
MEDIA_COLOR = {"플레이스": "mint", "파워링크": "ink", "혼합": "ink"}   # validate check_media_top5 와 같은 규칙 — 캠페인이 전부 플레이스면 mint, 아니면 ink


def media_labels(h, top5):
    """05 mediaChart 의 labels·backgroundColor = compute `05.top5` 순서(2026-10-14 — 값 배열만 바꾸던 때 4·5위가 뒤바뀌자 라벨·색이 옛 순서로 남아
    validate check_media_top5 FAIL). 라벨 = 매체이름을 '-'(앞뒤 공백 포함)로 나눈 줄 배열(`['네이버 플레이스','모바일']`) — 직전 블록에 같은 매체
    (줄을 띄어쓰기로 이은 글이 같은 것)가 있으면 그 줄 나눔 그대로. 색 = 유형(플레이스 mint · 파워링크·혼합 ink).
    블록 안 labels·backgroundColor 가 정확히 하나가 아니거나, 이름에 따옴표·역슬래시·줄바꿈·빈 조각이 있거나, 유형이 낯설면 FAIL."""
    i = find1(h, "getElementById('mediaChart')")
    j = h.find("new Chart", i + 10)
    j = len(h) if j == -1 else j
    blk = h[i:j]
    nl, nc = len(MEDIA_LAB.findall(blk)), len(MEDIA_COL.findall(blk))
    if nl != 1 or nc != 1:
        raise ApplyError(f"차트 mediaChart labels {nl}개 · backgroundColor {nc}개 — 각각 하나여야 함")
    old = [re.findall(r"'([^']*)'", x) for x in re.findall(r"\[[^\[\]]*\]", MEDIA_LAB.search(blk).group(2))]
    keep = {" ".join(p): p for p in old}
    labs, cols = [], []
    for t in top5:
        name, kind = t["매체"], t.get("유형")
        if re.search(r"['\\\r\n]", name):
            raise ApplyError(f"매체 이름 {name!r} 에 따옴표·역슬래시·줄바꿈 — 차트 라벨로 쓸 수 없음")
        parts = re.split(r"\s*-\s*", name.strip())
        if not all(parts):
            raise ApplyError(f"매체 이름 {name!r} 을 줄로 나누면 빈 조각이 생김")
        if kind not in MEDIA_COLOR:
            raise ApplyError(f"매체 {name!r} 의 유형 {kind!r} — 플레이스·파워링크·혼합 밖")
        labs.append(keep.get(" ".join(parts), parts))
        cols.append(MEDIA_COLOR[kind])
    lab_s = ",".join("[" + ",".join(f"'{x}'" for x in p) + "]" for p in labs)
    blk = MEDIA_LAB.sub(lambda m: m.group(1) + lab_s + m.group(3), blk, count=1)
    blk = MEDIA_COL.sub(lambda m: m.group(1) + ", ".join(cols) + m.group(3), blk, count=1)
    return h[:i] + blk + h[j:]


def check_branches(h, lay, why):
    n = {k: len([x for x in BRANCH.findall(h) if x == k]) for k in ("01", "06")}
    want = int(lay["markers"]["mobile_branch"])
    if n["01"] != 1 or n["06"] != 1 or n["01"] + n["06"] != want:
        raise ApplyError(f"{why} 분기 표지 {n['01'] + n['06']}개(01 {n['01']} · 06 {n['06']}) ≠ config {want} — 손으로 바꾼 판으로 보임")


def convert_b_to_c(h, lay):
    """레이아웃 판 r2026-10-B → r2026-10-C(01·06 모바일 가로 막대). 앵커는 전부 once(정확히 하나) — 서술 표지 블록·섹션 HTML·min-width 텍스트는 건드리지 않는다.
    값(01·06 배열·M 줄)은 뒤의 apply 가 채운다(템플릿의 빈 [] · M 줄)."""
    h = once(r'<meta name="report-layout" content="r2026-10-B">', f'<meta name="report-layout" content="{LAYOUT_C}">', h)   # ①
    h = once(r"(\n</style>)", lambda m: "\n" + MOBILE_CSS.rstrip("\n") + m.group(1), h)                                    # ② 왼쪽 페이드
    h = chart_block(h, "dailyChart", CHART01_C)                                                                              # ③
    h = chart_block(h, "rankChart", CHART06_C)                                                                               # ④
    h = once(r"\n\}\);\n</script>\n", lambda m: "\n});\n\n" + MOBILE_JS_C.lstrip("\n").replace("@@M@@", m_line_c(lay)) + "</script>\n", h)   # ⑤ 차트 스크립트 끝
    # ⑥ 안내 스크립트 S·sync 규약 네 줄
    h = once(r"([ \t]*)(wrapper\.classList\.toggle\('at-end', atEnd\);)",
             lambda m: f"{m.group(1)}{m.group(2)}\n{m.group(1)}wrapper.classList.toggle('at-start', box.scrollLeft <= 2);", h)                  # (a)
    h = once(re.escape("box.parentNode.classList.add('at-end'); // 페이드 숨김"),
             lambda m: "box.parentNode.classList.add('at-end', 'at-start'); // 페이드 둘 다 숨김", h)                                       # (b)
    h = once(re.escape(AFTERPRINT), lambda m: AFTERPRINT + SYNC_JS, h)                                                                         # (c)(d)
    check_branches(h, lay, "변환 뒤")                                                                                                          # ⑦
    return h


def convert_c_to_d(h, lay):
    """레이아웃 판 r2026-10-C → r2026-10-D(모바일 01·06 기간 접기). 앵커는 전부 정확히 하나 — 섹션 HTML·서술 표지·min-width 텍스트·배열·
    01·06 블록의 나머지·가로 안내 스크립트는 건드리지 않는다. 판 C 분기 도우미는 템플릿(M 줄 빼고)과 바이트가 같을 때만 판 D 도우미로 바꾼다."""
    h = once(rf'<meta name="report-layout" content="{LAYOUT_C}">', f'<meta name="report-layout" content="{LAYOUT_D}">', h)        # ①
    h = once(r"(\n</style>)", lambda m: "\n" + MOBILE_CSS_D.rstrip("\n") + m.group(1), h)                                        # ② 펼치기 버튼 CSS
    for old, new in COSTGAP_C_TO_D:                                                                                                # ③ 01 비용 라벨 간격
        h = once(re.escape(old), lambda m, new=new: new, h)
    i = find1(h, "/* saero:mobile-helper")                                                                                         # ④ 분기 도우미
    if h.count("/* saero:mobile-helper") != 1:
        raise ApplyError(f"분기 도우미 시작 표지가 {h.count('/* saero:mobile-helper')}개 — 손으로 바꾼 판으로 보임")
    j = find1(h, "\n})();\n", i) + len("\n})();\n")
    if re.sub(r"var M = \{[^\n]*\};", "@@M@@", h[i:j], count=1) != MOBILE_JS_C.lstrip("\n"):
        raise ApplyError("판 C 분기 도우미가 템플릿(M 줄 빼고)과 다름 — 손으로 바꾼 판으로 보임, 변환하지 않음")
    h = h[:i] + MOBILE_JS.lstrip("\n").replace("@@M@@", m_line(lay)) + h[j:]
    check_branches(h, lay, "변환 뒤")                                                                                              # ⑤
    return h


def convert_d_to_e(h, lay):
    """레이아웃 판 r2026-10-D → r2026-10-E(01 모바일 터치 날짜). 바뀌는 곳은 meta 와 01 모바일 interaction 한 줄뿐 — 앵커 둘 다 정확히 하나.
    01 블록을 손으로 바꿔 그 줄이 없거나 둘이면 FAIL(변환 안 함)."""
    h = once(rf'<meta name="report-layout" content="{LAYOUT_D}">', f'<meta name="report-layout" content="{LAYOUT_E}">', h)        # ①
    h = once(re.escape(TOUCH_D_TO_E[0]), lambda m: TOUCH_D_TO_E[1], h)                                                            # ② 01 모바일 터치 축
    check_branches(h, lay, "변환 뒤")                                                                                              # ③
    return h


def check_balance(h, lay, why):
    """판 F 잔액 카드 표지 — 값·보조 줄 각 config markers.balance_card(1) · .kpi-row 안 넷째 카드("클릭당 평균") 뒤 · 01 섹션 앞."""
    want = int(lay["markers"].get("balance_card", 1))
    nv, ns = h.count('data-balance="value"'), h.count('data-balance="sub"')
    if nv != want or ns != want:
        raise ApplyError(f"{why} 잔액 카드 표지 값 {nv} · 보조 줄 {ns} ≠ config {want} — 손으로 바꾼 판으로 보임")
    kr, iv, s1 = h.find('<div class="kpi-row">'), h.find('data-balance="value"'), h.find("<!-- Section 1:")
    if not (-1 < kr < h.rfind("클릭당 평균", 0, iv) < iv < s1):
        raise ApplyError(f"{why} 잔액 카드가 .kpi-row 안 넷째 카드 뒤(01 섹션 앞)가 아님 — 손으로 옮긴 판으로 보임")


def convert_e_to_f(h, lay):
    """레이아웃 판 r2026-10-E → r2026-10-F(광고비 잔액 카드). 바뀌는 곳 = meta · `</style>` 앞 CSS(.kpi-wide) · .kpi-row 끝(넷째 카드 뒤)에 카드 하나 —
    앵커 셋 다 정확히 하나. 카드 넷·섹션 HTML·서술 표지·스크립트는 건드리지 않는다. 카드 값·보조 줄은 뒤의 apply 가 compute.json "잔액"으로 쓴다(템플릿은 자리만)."""
    if "data-balance=" in h:
        raise ApplyError("판 E 인데 잔액 카드 표지(data-balance)가 이미 있음 — 손으로 넣은 판으로 보임, 변환하지 않음")
    h = once(rf'<meta name="report-layout" content="{LAYOUT_E}">', f'<meta name="report-layout" content="{LAYOUT_F}">', h)        # ①
    h = once(r"(\n</style>)", lambda m: "\n" + BALANCE_CSS.rstrip("\n") + m.group(1), h)                                         # ② 한 줄 전체 CSS
    h = once(KPI_END, lambda m: m.group(1) + BALANCE_CARD + m.group(2), h)                                                         # ③ 카드(넷째 카드 뒤)
    check_balance(h, lay, "변환 뒤")                                                                                               # ④
    return h


def balance_values(h, R):
    """판 F 카드 값·보조 줄(매 회차 — 변환을 건너뛴 회차에도). compute.json "잔액" 이 없으면 FAIL(카드를 옛 값으로 두지 않는다).
    ok → `217,817<span class="unit">원</span>` · `10/9(금) 14:34 기준 · 약 24일분`(일분 None 이면 ` · 약 …` 없음) / fail → `확인 못 함` · `10/9(금) 14:34 조회 실패`."""
    b = R.get("잔액")
    if not isinstance(b, dict):
        raise ApplyError('compute.json 에 "잔액" 없음 — 5단계는 balance.py → compute.py … --balance work/balance.json → apply.py 순서(카드를 옛 값으로 두지 않음)')
    stamp = b.get("기준")
    if not isinstance(stamp, str) or not BAL_STAMP.fullmatch(stamp):
        raise ApplyError(f'compute.json "잔액" 기준 {stamp!r} 꼴이 다름(M/D(요일) HH:MM)')
    if b.get("상태") == "ok":
        won, days = b.get("원"), b.get("일분")
        if isinstance(won, bool) or not isinstance(won, int) or won < 0 or not (days is None or (isinstance(days, int) and not isinstance(days, bool) and days >= 0)):
            raise ApplyError(f'compute.json "잔액" 원 {won!r} · 일분 {days!r} 꼴이 다름')
        val, sub = f'{c(won)}<span class="unit">원</span>', f"{stamp} 기준" + ("" if days is None else f" · 약 {c(days)}일분")
    elif b.get("상태") == "fail":
        val, sub = "확인 못 함", f"{stamp} 조회 실패"
    else:
        raise ApplyError(f'compute.json "잔액" 상태 {b.get("상태")!r} — ok|fail 이어야')
    h = once(BAL_VALUE, lambda m: m.group(1) + val + m.group(2), h)
    return once(BAL_SUB, lambda m: m.group(1) + sub + m.group(2), h)


# ── 판 G(r2026-10-G, 2026-10-12 — 보고서 더 받기 A + B): 05 아래 성별·연령대 카드 · 04 아래 계정 변경 기록 표(본 표·note 뒤) ──
# 새 구역 0(13번 없음 — reportlib 12번 자르기·validate 구역 1~12 그대로) · 새 CSS 0(.card·.sub-head·.wide-table·.note·.name-cell·.num 그대로 — 간격만 인라인) ·
# 블록은 표지 주석 사이 통째로 매 회차 apply 가 compute.json "성별연령"·"변경기록" 으로 다시 쓴다(없거나 상태 없음이면 '확인 못 함' — 옛 값이 남는 길 0).
# 앵커: 구역 n 의 마지막 `\n  </div>\n`(구역 div 닫힘) 앞 — 그 뒤엔 공백과 `<!-- Section n+1:` 뿐이어야(정확히 하나). 04 의 표는 블록이 본 표 뒤에 오므로
# apply 의 04 tbody 앵커(구역 첫 tbody)·compare _s04(구역 첫 <table>)·validate parse_04_rows(숫자 칸 7개 행)와 겹치지 않는다.
LAYOUT_G = "r2026-10-G"
EXTRA_LAYOUTS = (LAYOUT_G, "r2026-10-H", "r2026-10-I", "r2026-10-J", "r2026-10-K", "r2026-10-L")  # 추가 카드·표가 있는 판(판 H·I·J·K·L 도 그대로)
GA_OPEN, GA_CLOSE = "<!-- saero:extra gender-age -->", "<!-- /saero:extra gender-age -->"
HI_OPEN, HI_CLOSE = "<!-- saero:extra history -->", "<!-- /saero:extra history -->"
MUTED = 'style="font-weight:400;color:var(--ink-soft);"'
# 04 계정 변경 기록 표의 유형·대상·내용 칸만 줄바꿈(2026-10-12 사용자 결정) — .wide-table 의 nowrap(상속)을 칸에서 풀고, 본문 overflow-wrap:anywhere 로
# 낱말 가운데서 끊기지 않게 낱말 단위(keep-all · normal). 일시 칸은 nowrap 그대로. 새 CSS 규칙 0(인라인 — css-and-layout.md 판 G 줄)
HI_WRAP = 'style="white-space:normal;word-break:keep-all;overflow-wrap:normal;"'


def esc(s):
    """원장·합본에서 온 글자(캠페인·그룹·유형·값) — 태그 꺾쇠·& 를 글자로(`<ID>` 가림 표시 포함 — validate 태그 짝)."""
    return html_escape(str(s), quote=False)


GA_HEAD_I, GA_HEAD_J = "(캠페인 전체(제외 그룹 포함) · 네이버 추정)", "(네이버 추정)"   # 05 카드 머리 괄호 — 판 J(결정 8) 부터 '(네이버 추정)'(제외 그룹 노출 10월 0 · ※ 각주가 캠페인 단위를 밝힘)


def ga_block(R, trim=True):
    """05 아래 성별·연령대 카드(표지 줄 포함 · 끝 줄바꿈). R 에 "성별연령" 이 없거나 상태 ≠ ok 면 '확인 못 함'.
    trim(판 J — 결정 8) = 머리 `(네이버 추정)` · sub-head 의 `알 수 없음 N%` 는 표에 그 줄이 없는 종류만(compute 알수없음줄 — 성별은 줄이 있어 괄호 = 기간만). trim=False = 판 I 까지의 글(사슬 중간 판)."""
    g = (R or {}).get("성별연령") or {"상태": "없음", "사유": "compute.json 에 \"성별연령\" 없음(5단계 compute 에 --extra work/extra)"}
    L = [f"    {GA_OPEN}", '    <div class="card" data-extra="gender-age" style="margin-top:16px;">',
         f'      <div class="sub-head" style="margin-top:0;">성별 · 연령대 <span {MUTED}>{GA_HEAD_J if trim else GA_HEAD_I}</span></div>']
    if g.get("상태") != "ok":
        L.append(f'      <div class="note">확인 못 함 — {esc(g.get("사유", "추가 합본 없음"))}</div>')
    else:
        for t in g["표"]:
            if t.get("상태") != "ok":
                L.append(f'      <div class="sub-head">{esc(t.get("종류", ""))} <span {MUTED}>(확인 못 함 — {esc(t.get("사유", ""))})</span></div>')
                continue
            unk = "" if t.get("알수없음%") is None or (trim and t.get("알수없음줄")) else f" · 알 수 없음 {t['알수없음%']:.1f}%"
            L.append(f'      <div class="sub-head">{esc(t["종류"])} <span {MUTED}>({esc(t["기간"])}{unk})</span></div>')
            L += ['      <div style="overflow-x:auto;" class="wide-table">', "      <table>", "        <thead>", "          <tr>",
                  "            <th>구분</th>", '            <th class="num">노출수</th>', '            <th class="num">비중</th>',
                  '            <th class="num">클릭수</th>', '            <th class="num">클릭률</th>', '            <th class="num">총비용</th>',
                  "          </tr>", "        </thead>", "        <tbody>"]
            for r in t["rows"]:
                L += ["          <tr>", f'            <td class="name-cell">{esc(r["구분"])}</td>', f'            <td class="num">{c(r["노출"])}</td>',
                      f'            <td class="num">{r["비중"]:.1f}%</td>', f'            <td class="num">{c(r["클릭"])}</td>',
                      f'            <td class="num">{"적음" if r["적음"] else format(r["CTR"], ".2f") + "%"}</td>',
                      f'            <td class="num">{c(r["비용"])}원</td>', "          </tr>"]
            L += ["        </tbody>", "      </table>", "      </div>"]
        mi = g.get("min_imps")
        L.append(f'      <div class="note" style="margin-top:8px;">※ 노출 {c(mi)}회 미만 줄은 클릭률 대신 \'적음\' · 네이버가 로그인 이용자 정보로 추정한 값'
                 "(알 수 없음 = 추정 못 한 노출) · 캠페인 단위라 04 표와 합이 다를 수 있음</div>")
    L += ["    </div>", f"    {GA_CLOSE}"]
    return "\n".join(L) + "\n"


def hi_day(r):
    """변경 기록 줄의 날짜(일시 'M/D HH:MM' 의 앞 칸)."""
    return r["일시"].split(" ")[0]


def hi_table(rows, ind):
    """변경 기록 표 하나(wrapper div ~ 닫힘) 줄 목록 — ind = wrapper 들여쓰기."""
    L = [f'{ind}<div style="overflow-x:auto;" class="wide-table">', f"{ind}<table>", f"{ind}  <thead>", f"{ind}    <tr>",
         f"{ind}      <th>일시</th>", f"{ind}      <th>유형</th>", f"{ind}      <th>대상</th>", f"{ind}      <th>내용</th>",
         f"{ind}    </tr>", f"{ind}  </thead>", f"{ind}  <tbody>"]
    for r in rows:   # 유형·대상·내용 칸만 줄바꿈(2026-10-12 사용자 결정 "줄바꿈" — 같은 분 묶음으로 길어진 칸을 PC 에서 밀지 않게 · 낱말 단위) · 일시는 한 줄
        L += [f"{ind}    <tr>", f"{ind}      <td>{esc(r['일시'])}</td>", f"{ind}      <td {HI_WRAP}>{esc(r['유형'])}</td>",
              f'{ind}      <td class="name-cell" {HI_WRAP}>{esc(r["대상"])}</td>', f"{ind}      <td {HI_WRAP}>{esc(r['내용']) or '—'}</td>", f"{ind}    </tr>"]
    return L + [f"{ind}  </tbody>", f"{ind}</table>", f"{ind}</div>"]


def strip_extra(h):
    """판 G 추가 블록(표지 사이)을 뺀 글 — 접기 details 수(config markers.details)는 블록 밖만 센다(04 변경 기록 접기는 이전 줄이 있을 때만 생긴다 — 2026-10-15)."""
    return re.sub(r"<!-- saero:extra (\S+) -->.*?<!-- /saero:extra \1 -->", "", h, flags=re.S)


def hi_block(R, trim=True):
    """04 아래 계정 변경 기록 표(표지 줄 포함 · 끝 줄바꿈). R 에 "변경기록" 이 없거나 상태 ≠ ok 면 '확인 못 함'. 목록 원문·아이디 0(개수·주체 낱말만).
    trim(판 J — 결정 7) = 끝 note '스킬 제외 검색어 등록 n회(실행 수) · 삭제 k건 — …' 0(제외 검색어 현황은 07 ② · compute "스킬" 키는 남는다 — show_system 이면 SYSTEM 줄만 note 로).
    trim=False = 판 I 까지의 글(사슬 중간 판)."""
    h = (R or {}).get("변경기록") or {"상태": "없음", "사유": "compute.json 에 \"변경기록\" 없음(5단계 compute 에 --extra work/extra)"}
    who = "·".join(h.get("보일주체") or ["사람"])
    L = [f"    {HI_OPEN}", '    <div class="card" data-extra="history" style="margin-top:14px;">']
    if h.get("상태") != "ok":
        L += [f'      <div class="sub-head" style="margin-top:0;">계정 변경 기록({esc(who)}) <span {MUTED}>(확인 못 함)</span></div>',
              f'      <div class="note">확인 못 함 — {esc(h.get("사유", "원장 없음"))}</div>']
    else:
        more = f" · 최근 {h['표시']}건 / {h['건수']}건" if h["건수"] > h["표시"] else ""
        L.append(f'      <div class="sub-head" style="margin-top:0;">계정 변경 기록({esc(who)}) <span {MUTED}>({esc(h["기간"])} 기록{more})</span></div>')
        if h["rows"]:
            # 맨 위 줄과 같은 날짜 줄만 펼쳐 두고 나머지는 03 과 같은 접기(details.fold · "이전 N건(M/D~M/D) 펼치기")에 — 2026-10-15 사용자 결정. 줄 순서(최신 위)는 그대로
            top = list(takewhile(lambda r: hi_day(r) == hi_day(h["rows"][0]), h["rows"]))
            older = h["rows"][len(top):]
            L += hi_table(top, "      ")
            if older:
                a, b = hi_day(older[-1]), hi_day(older[0])
                L += ['      <details class="fold" style="margin-top:10px;">',
                      f'        <summary class="fold-more">이전 {len(older)}건({a if a == b else f"{a}~{b}"}) 펼치기</summary>']
                L += hi_table(older, "        ") + ["      </details>"]
        else:
            L.append(f'      <div class="note">이 기간 {esc(who)} 변경 기록 없음</div>')
        sk = h["스킬"]
        tail = f" · SYSTEM 하루예산 중단 {h['시스템']['하루예산중단']}회" if "시스템" in h else ""
        if not trim:
            L.append(f'      <div class="note" style="margin-top:8px;">스킬 제외 검색어 등록 {sk["등록회"]}회(실행 수) · 삭제 {sk["삭제건"]}건 — 등록 내역은 07번{tail} · '
                     "광고주센터 변경 이력 관리 기준(목록 원문 없이 개수만)</div>")
        elif tail:
            L.append(f'      <div class="note" style="margin-top:8px;">{tail[3:]}</div>')
    L += ["    </div>", f"    {HI_CLOSE}"]
    return "\n".join(L) + "\n"


def insert_at_section_end(h, n, block):
    """구역 n 의 div 닫힘(`\\n  </div>\\n` — 그 뒤엔 공백과 `<!-- Section n+1:` 뿐) 바로 앞에 block. 못 찾으면 FAIL."""
    a, b = bounds(h, n)
    j = h.rfind("\n  </div>\n", a, b)
    if j == -1 or h[j:b].strip() != "</div>":
        raise ApplyError(f"{n:02d} 구역 끝(구역 div 닫힘 뒤 바로 다음 구역) 앵커가 없음 — 손으로 바꾼 판으로 보임")
    return h[:j + 1] + block + h[j + 1:]


def check_extra_blocks(h, lay, why):
    """판 G 표지 — 04 변경 기록·05 성별·연령대 블록 각 하나(여는·닫는 표지 짝) · 합 = config markers.extra_blocks · 04 블록은 04 구역 안 본 표 뒤 · 05 블록은 05 구역 안."""
    want = int(lay["markers"].get("extra_blocks", 2))
    n = {k: h.count(k) for k in (GA_OPEN, GA_CLOSE, HI_OPEN, HI_CLOSE)}
    if any(v != 1 for v in n.values()) or 2 != want:
        raise ApplyError(f"{why} 추가 블록 표지 {n} ≠ 각 1(config extra_blocks {want}) — 손으로 바꾼 판으로 보임")
    a4, b4 = bounds(h, 4)
    a5, b5 = bounds(h, 5)
    hi, hc, gi, gc = h.find(HI_OPEN), h.find(HI_CLOSE), h.find(GA_OPEN), h.find(GA_CLOSE)
    if not (a4 < h.find("</table>", a4) < hi < hc < b4):
        raise ApplyError(f"{why} 변경 기록 블록이 04 구역 안 본 표 뒤가 아님 — 손으로 옮긴 판으로 보임")
    if not (a5 < gi < gc < b5):
        raise ApplyError(f"{why} 성별·연령대 블록이 05 구역 안이 아님 — 손으로 옮긴 판으로 보임")


def convert_f_to_g(h, lay):
    """레이아웃 판 r2026-10-F → r2026-10-G(보고서 더 받기 A + B). 바뀌는 곳 = meta · 04 구역 끝(본 표·note 뒤) 블록 하나 · 05 구역 끝 블록 하나 —
    앵커 셋 다 정확히 하나. 카드 넷·잔액 카드·다른 구역·서술 표지·스크립트·CSS 는 건드리지 않는다. 블록 안은 뒤의 apply 가 compute.json 으로 쓴다(템플릿 = '확인 못 함')."""
    if "saero:extra" in h or "data-extra=" in h:
        raise ApplyError("판 F 인데 추가 블록 표지(saero:extra · data-extra)가 이미 있음 — 손으로 넣은 판으로 보임, 변환하지 않음")
    h = once(rf'<meta name="report-layout" content="{LAYOUT_F}">', f'<meta name="report-layout" content="{LAYOUT_G}">', h)        # ①
    h = insert_at_section_end(h, 4, hi_block(None))                                                                                 # ② 04 본 표·note 뒤
    h = insert_at_section_end(h, 5, ga_block(None))                                                                                 # ③ 05 차트 카드 아래
    check_extra_blocks(h, lay, "변환 뒤")                                                                                           # ④
    return h


def extra_values(h, R, trim=True):
    """판 G 블록 두 개를 매 회차 compute.json 으로 통째로 다시 쓴다(변환을 건너뛴 회차에도). 표지 사이 = 블록 하나. trim = 판 J 글(hi_block·ga_block)."""
    for op, cl, blk in ((HI_OPEN, HI_CLOSE, hi_block(R, trim)), (GA_OPEN, GA_CLOSE, ga_block(R, trim))):
        i = find1(h, op)
        i = h.rindex("\n", 0, i) + 1
        j = find1(h, cl, i) + len(cl) + 1   # 닫는 표지 줄 끝 줄바꿈까지
        if h[j - 1] != "\n":
            raise ApplyError(f"추가 블록 닫는 표지 {cl} 뒤 줄바꿈 없음 — 손으로 바꾼 판으로 보임")
        h = h[:i] + blk + h[j:]
    return h


# ── 판 H(r2026-10-H, 2026-10-17 — 07 정식표 접기, 사용자 결정 "추천안대로 진행하자" 안 1): 07 정식표 = 위 표(compute 정식표 앞 top_rows_07 행) + 바로 아래 접힌 표(나머지) ──
# 03 일별 표와 같은 접기(details.fold · summary.fold-more · margin-top:10px — 새 CSS·JS 0: 펼칠 때 가로 안내 다시 맞춤·인쇄 때 전부 펼침은 기존 접기 스크립트(모든 details)).
# 접힌 표는 정식표 wrapper 바로 뒤 — 범례·클릭 1건 목록·각주 ①②③·서술 표지는 접기 밖 그대로. apply 07 정식표 앵커(`<!-- Section 7` 뒤 첫 tbody = 위 표) ·
# compare `_s07`("클릭 1건 검색어" 앞을 이어 읽음 — 위 표 + 접힌 표 = 정식표 전 행) · validate 2·4(07 구역 전체 행)와 그대로 맞는다.
# summary 는 "나머지 N행(클릭 a~b건 · 합 M건 · X원) 펼치기" — 경쟁사 summary 꼴("표 N행 · 펼치기")·07 앵커 문구(클릭 1건 검색어 · 노출은 있으나 클릭 0건인 ·
# line-height:1.9;"> · 클릭의 N% 차지)를 쓰지 않는다(apply·compare 의 07 첫 일치·once_in 보호). 행이 top_rows_07 이하면 "나머지 0행 펼치기" + 빈 tbody(details 수 고정 — 03 "이전 0일" 선례).
LAYOUT_H = "r2026-10-H"
FOLD07_LAYOUTS = (LAYOUT_H, "r2026-10-I", "r2026-10-J", "r2026-10-K", "r2026-10-L")  # 07 정식표 접기가 있는 판(판 I·J·K·L 도 그대로)
SUM07 = r"(<summary[^>]*>)나머지 \d+행(?:\([^)<]*\))? 펼치기(</summary>)"   # apply·시험이 다시 쓰는 summary(07 구역 안 정확히 하나)
SUM07_HEAD = re.compile(r"<summary[^>]*>나머지 ")
WRAP_END = re.compile(r"</table>\n([ \t]*)</div>\n")


def top_rows_07(lay):
    """config report_layout.top_rows_07 — 판 H 07 정식표 위 표 행 수(1 이상 정수, 아니면 FAIL)."""
    k = lay.get("top_rows_07")
    if isinstance(k, bool) or not isinstance(k, int) or k < 1:
        raise ApplyError(f"config report_layout.top_rows_07 {k!r} — 1 이상 정수여야 함(판 H 07 정식표 위 표 행 수)")
    return k


def main07(h):
    """07 정식표 자리 → (wrapper 닫는 div 줄 끝, wrapper 들여쓰기, thead 원문). 정식표 = 07 구역 첫 <table>(구역 첫 <tbody> 를 품는다) ·
    `</table>` 바로 다음 줄이 wrapper 닫는 div · "클릭 1건 검색어" 앞. 어긋나면 FAIL(손으로 바꾼 판)."""
    a, b = bounds(h, 7)
    t0, tb = h.find("<table>", a, b), h.find("<tbody>", a, b)
    t1 = h.find("</table>", max(t0, 0), b)
    k1 = h.find("클릭 1건 검색어", a, b)
    if not (-1 < t0 < tb < t1 < k1):
        raise ApplyError("07 정식표(구역 첫 <table> — 구역 첫 <tbody> 를 품고 '클릭 1건 검색어' 앞)를 못 찾음 — 손으로 바꾼 판으로 보임")
    m = WRAP_END.match(h, t1)
    if not m:
        raise ApplyError("07 정식표 </table> 바로 다음 줄이 wrapper 닫는 div 가 아님 — 손으로 바꾼 판으로 보임")
    th = re.search(r"[ \t]*<thead>.*?</thead>", h[t0:t1], re.S)
    if not th:
        raise ApplyError("07 정식표 <thead> 없음 — 접힌 표 머리를 만들 수 없음")
    return m.end(), m.group(1), th.group(0)


def indent2(block):
    return "\n".join("  " + ln for ln in block.split("\n"))


def fold07_block(ind, thead):
    """판 H 접힌 표 뼈대(빈 tbody · summary "나머지 0행 펼치기") — wrapper 들여쓰기 ind, 안쪽은 정식표와 같은 꼴을 2칸 더."""
    return (f'{ind}<details class="fold" style="margin-top:10px;">\n'
            f'{ind}  <summary class="fold-more">나머지 0행 펼치기</summary>\n'
            f'{ind}  <div style="overflow-x:auto;" class="wide-table">\n'
            f'{ind}  <table>\n{indent2(thead)}\n'
            f'{ind}    <tbody>\n{ind}    </tbody>\n'
            f'{ind}  </table>\n{ind}  </div>\n{ind}</details>\n')


def check_fold07(h, why):
    """판 H 표지 — "나머지 N행" summary 가 문서 전체에 정확히 하나(07 구역 안) · 그 접기가 정식표 wrapper 바로 뒤에서 시작 ·
    접힌 표(그 뒤 첫 tbody)와 접기 끝이 "클릭 1건 검색어" 앞."""
    a, b = bounds(h, 7)
    n_all, n7 = len(SUM07_HEAD.findall(h)), len(SUM07_HEAD.findall(h, a, b))
    if n_all != 1 or n7 != 1:
        raise ApplyError(f'{why} 07 정식표 접기 summary("나머지 N행") 문서 {n_all}개 · 07 안 {n7}개 ≠ 1 — 손으로 바꾼 판으로 보임')
    j, ind, _ = main07(h)
    if not h.startswith(f'{ind}<details class="fold" style="margin-top:10px;">\n{ind}  <summary class="fold-more">나머지 ', j):
        raise ApplyError(f"{why} 07 정식표 접기가 정식표 wrapper 바로 뒤가 아님 — 손으로 옮긴 판으로 보임")
    tb = h.find("</tbody>", h.find("<tbody>", j))
    de, k1 = h.find("</details>", j), h.find("클릭 1건 검색어", j)
    if not (j < tb < de < k1):
        raise ApplyError(f"{why} 07 접힌 표·접기 끝이 '클릭 1건 검색어' 앞이 아님 — 손으로 바꾼 판으로 보임")


def sum07(rest):
    """판 H summary 글 — 접힌 행(compute 정식표[K:])의 행 수 · 클릭 범위(같으면 한 값) · 클릭 합 · 총비용 합. 없으면 "나머지 0행 펼치기"."""
    if not rest:
        return "나머지 0행 펼치기"
    cl = [r["클릭"] for r in rest]
    lo, hi = min(cl), max(cl)
    rng = c(lo) if lo == hi else f"{c(lo)}~{c(hi)}"
    return f"나머지 {len(rest)}행(클릭 {rng}건 · 합 {c(sum(cl))}건 · {c(sum(r['총비용'] for r in rest))}원) 펼치기"


def convert_g_to_h(h, lay):
    """레이아웃 판 r2026-10-G → r2026-10-H(07 정식표 접기). 바뀌는 곳 = meta · 07 정식표 wrapper 바로 뒤 접힌 표 뼈대 하나(같은 thead · 빈 tbody) —
    앵커 둘 다 정확히 하나. 위 표 행·다른 구역·서술 표지·범례·스크립트·CSS 는 건드리지 않는다. 행·summary 는 뒤의 apply 가 compute.json 으로 쓴다."""
    if SUM07_HEAD.search(h):
        raise ApplyError('판 G 인데 07 정식표 접기 summary("나머지 N행")가 이미 있음 — 손으로 넣은 판으로 보임, 변환하지 않음')
    h = once(rf'<meta name="report-layout" content="{LAYOUT_G}">', f'<meta name="report-layout" content="{LAYOUT_H}">', h)        # ①
    j, ind, thead = main07(h)
    h = h[:j] + fold07_block(ind, thead) + h[j:]                                                                                    # ② 정식표 wrapper 바로 뒤
    check_fold07(h, "변환 뒤")                                                                                                      # ③
    return h


# ── 판 I(r2026-10-I, 2026-10-23 — 콘텐츠 지면 빼기, 사용자 결정 1~6): 콘텐츠 지면 노출이 9/6 이후 0 이라 ① 검색 칸 = 노출 칸 · 콘텐츠 칸 = 0 ──
# 01 ① 검색·콘텐츠 두 칸(행은 apply 가 5칸으로 쓴다) · 10번 "검색 지면 vs 콘텐츠 지면" 구역 통째(placementChart 캔버스·"매체 변경" 표·민트 줄·note) ·
# placementChart 스크립트 블록을 빼고 11 핵심 요약 → 10 · 12 다음 액션 → 11(구역 주석·번호 배지 — 빈 번호 0). 구역 12 → 11 · 캔버스 8 → 7 · 새 CSS·JS·색 0.
# 서술 표지는 건드리지 않는다 — 고정 표지 12-basis 의 "KPI·01~07·10번에서 제외"(10 = 없어진 지면 구역) 한 곳만 고친다(사용자 결정 기본값 — 매회차 표지 글은 운영 서술 몫).
# 표지·config·compute 키·함수 이름의 11·12(11-list·12-1 · items_in_12 · "12번")는 내부 이름이라 그대로(화면 번호 10·11 — report-structure.md "서술 표지").
LAYOUT_I = "r2026-10-I"
NOPLACE_LAYOUTS = (LAYOUT_I, "r2026-10-J", "r2026-10-K", "r2026-10-L")   # 지면 구역·placementChart 가 없고 구역이 markers.sections 개인 판(01 ① 5칸 — 판 J·K·L 도 그대로)
H1_OLD, H1_NEW = "① 일별 지표 — 노출·CTR·지면 변화", "① 일별 지표 — 노출·CTR 변화"
TH_SC = r'\n[ \t]*<th class="num">검색</th>\n[ \t]*<th class="num">콘텐츠</th>'   # ① 칸 머리 둘(정확히 하나)
BASIS_OLD, BASIS_NEW = "KPI·01~07·10번에서 제외", "KPI·01~07번에서 제외"
BASIS = re.compile(r"(<!-- n:12-basis:고정 -->)(.*?)(<!-- /n -->)", re.S)
PLACE_START = "new Chart(document.getElementById('placementChart'), {"
PLACE_NOTE = re.compile(r"\n(// [^\n]*[Pp]lacement[^\n]*\n)$")   # 블록 바로 앞 주석 줄(배포본 "// 7. Search vs content placement") — 앞 빈 줄과 같이 뺀다
SEC_COMMENT = re.compile(r"<!-- Section (\d+):")
BADGE = re.compile(r'<span class="section-num">(\d+)</span>')


def check_noplace(h, lay, why, lid):
    """판 I 표지 — 구역 주석 1~markers.sections 순서대로(그 밖 번호 0) · 마지막 구역 = Action items · 구역마다 번호 배지(있으면) = 그 번호 ·
    placementChart 0 · 서술 표지 10-* 0 · 캔버스 = 판 lid 의 수(canvases_at — 판 K 부터 요일 캔버스 +1) · ① 머리글 새 글 하나 · ① 칸 머리 5(있으면)."""
    n_sec, n_cv = int(lay["markers"]["sections"]), canvases_at(lay, lid)
    secs = [int(x) for x in SEC_COMMENT.findall(h)]
    if secs != list(range(1, n_sec + 1)):
        raise ApplyError(f"{why} 구역 주석 {secs} ≠ 1~{n_sec} — 손으로 바꾼 판으로 보임")
    act = re.findall(r"<!-- Section (\d+): Action items -->", h)
    if act != [str(n_sec)]:
        raise ApplyError(f"{why} 다음 액션(Action items) 주석 {act} — 마지막 구역 {n_sec} 이어야 함")
    for n in range(1, n_sec + 1):
        a, b = span_of(h, n)
        got = BADGE.findall(h, a, b)
        if got and got != [f"{n:02d}"]:
            raise ApplyError(f"{why} {n:02d} 구역 번호 배지 {got} ≠ {n:02d} — 손으로 바꾼 판으로 보임")
    if "placementChart" in h or "<!-- n:10-" in h:
        raise ApplyError(f"{why} 지면 구역 흔적(placementChart {h.count('placementChart')} · 10-* 표지 {h.count('<!-- n:10-')}) — 손으로 바꾼 판으로 보임")
    cv = re.findall(r'<canvas id="([^"]+)"', h)
    if len(cv) != n_cv:
        raise ApplyError(f"{why} 캔버스 {len(cv)}개({cv}) ≠ 판 {lid} {n_cv}(config markers.canvases {lay['markers']['canvases']})")
    a, b = span_of(h, 1)
    s1 = h[a:b]
    if s1.count(H1_NEW) != 1 or H1_OLD in h:
        raise ApplyError(f"{why} 01 ① 머리글 {H1_NEW!r} {s1.count(H1_NEW)}개 · 옛 글 {h.count(H1_OLD)}개 — 손으로 바꾼 판으로 보임")
    th = re.search(r"<thead>(.*?)</thead>", s1[s1.find(H1_NEW):], re.S)
    if th and th.group(1).count("<th") != 5:
        raise ApplyError(f"{why} 01 ① 칸 머리 {th.group(1).count('<th')}개 ≠ 5(날짜·노출·클릭·CTR·CPC)")


def convert_h_to_i(h, lay):
    """레이아웃 판 r2026-10-H → r2026-10-I(콘텐츠 지면 빼기). 바뀌는 곳 = meta · 01 ① 머리글 글 · ① 칸 머리 검색·콘텐츠 둘 · 10번 구역 통째(주석 줄 머리 ~ 11번 주석 줄 머리 앞) ·
    placementChart 스크립트 블록(앞 주석 줄·빈 줄 포함) · 11·12 구역 주석·번호 배지 → 10·11 · 고정 표지 12-basis 의 'KPI·01~07·10번' 한 곳. 앵커는 전부 정확히 하나 —
    지울 10 구역에 캔버스 placementChart 밖의 것(다른 캔버스·접기·추가 블록·10-* 밖 서술 표지)이 있으면 FAIL(손으로 바꾼 판, 변환 안 함). ① 행(5칸)은 뒤의 apply 가 쓴다."""
    if SEC_COMMENT.findall(h)[-1:] != ["12"] or "<!-- Section 12: Action items -->" not in h:
        raise ApplyError(f"판 H 인데 마지막 구역이 12번 다음 액션(Action items)이 아님(구역 주석 {SEC_COMMENT.findall(h)}) — 손으로 바꾼 판으로 보임, 변환하지 않음")
    a, b = bounds(h, 10)
    if "<!-- n:10-" in h[:a] + h[b:]:
        raise ApplyError("판 H 인데 10 구역 밖에 서술 표지 10-* 가 있음 — 손으로 옮긴 판으로 보임, 변환하지 않음")
    h = once(rf'<meta name="report-layout" content="{LAYOUT_H}">', f'<meta name="report-layout" content="{LAYOUT_I}">', h)        # ①
    a, b = bounds(h, 1)                                                                                                             # ② 01 ① 머리글·칸 머리
    h = h[:a] + once(TH_SC, "", once(re.escape(H1_OLD), H1_NEW, h[a:b])) + h[b:]
    a, b = bounds(h, 10)                                                                                                            # ③ 10 구역 통째
    a, b = h.rindex("\n", 0, a) + 1, h.rindex("\n", 0, b) + 1
    seg = h[a:b]
    bad = [x for x in re.findall(r'<canvas id="([^"]+)"', seg) if x != "placementChart"]
    marks = [x for x in re.findall(r"<!-- n:([^\s:]+):", seg) if not x.startswith("10-")]
    if seg.count('<canvas id="placementChart"') != 1 or bad or marks or "<details" in seg or "saero:extra" in seg or "<script" in seg:
        raise ApplyError(f"10 구역에 지면 구역 밖의 것(placementChart {seg.count('placementChart')} · 다른 캔버스 {bad} · 다른 표지 {marks} · "
                         f"접기 {seg.count('<details')}) — 손으로 바꾼 판으로 보임, 변환하지 않음")
    h = h[:a] + h[b:]
    if h.count(PLACE_START) != 1:                                                                                                    # ④ placementChart 스크립트
        raise ApplyError(f"placementChart 차트 블록 시작이 {h.count(PLACE_START)}개 — 정확히 하나여야 함")
    i = h.index(PLACE_START)
    j = h.find("\n});\n", i)
    if j == -1 or h.count("new Chart(", i, j) != 1:
        raise ApplyError("placementChart 차트 블록 끝(첫 줄머리 '});')을 못 찾음 — 손으로 바꾼 판으로 보임")
    m = PLACE_NOTE.search(h, 0, i)
    k = (m.start() if h[m.start() - 1] == "\n" else m.start() + 1) if m else i   # 앞 빈 줄이 있으면 그 줄까지(블록 앞뒤 빈 줄 하나 그대로)
    h = h[:k] + h[j + len("\n});\n"):]
    if "placementChart" in h:
        raise ApplyError(f"placementChart 가 블록 밖에 {h.count('placementChart')}번 남음 — 손으로 바꾼 판으로 보임")
    h = once(r"<!-- Section 11:", "<!-- Section 10:", h)                                                                            # ⑤ 11·12 → 10·11
    h = once(r"<!-- Section 12:", "<!-- Section 11:", h)
    for n, old in ((10, "11"), (11, "12")):
        a, b = span_of(h, n)
        got = BADGE.findall(h, a, b)
        if got and got != [old]:
            raise ApplyError(f"옛 {old} 구역 번호 배지 {got} ≠ [{old!r}] — 손으로 바꾼 판으로 보임")
        if got:
            h = h[:a] + once(f'<span class="section-num">{old}</span>', f'<span class="section-num">{n}</span>', h[a:b]) + h[b:]
    if len(BASIS.findall(h)) > 1:                                                                                                    # ⑥ 고정 표지 12-basis
        raise ApplyError(f"고정 표지 12-basis 가 {len(BASIS.findall(h))}개 — 손으로 바꾼 판으로 보임")
    m = BASIS.search(h)
    if m:
        body = m.group(2)
        if body.count(BASIS_OLD) == 1:
            body = body.replace(BASIS_OLD, BASIS_NEW)
        elif re.search(r"(?<!\d)10번", body):
            raise ApplyError(f"고정 표지 12-basis 에 {BASIS_OLD!r} 꼴이 아닌 10번 — 손으로 바꾼 판으로 보임, 변환하지 않음")
        h = h[:m.start(2)] + body + h[m.end(2):]
    check_noplace(h, lay, "변환 뒤", LAYOUT_I)                                                                                       # ⑦
    return h


# ── 판 J(r2026-10-J, 2026-10-23 오후 — 불필요 항목 빼기, 사용자 결정 "추천대로" 1·5·7·8·10~15·19~25·27~38): 화면 글·고정 글만 — 구역·캔버스·접기·CSS·JS·색 그대로 ──
# 변환(한 번) = 고정 글: masthead 제목 · KPI 평균 클릭률 보조 줄 · KPI 클릭 단위 · 02 groupChart 이름 · 고정 표지 04-foot·07-src·07-legend·12-desc·12-basis · 네 표지 종류(매회차 → 고정).
# 값(매 회차 — apply 의 trim 갈래) = 07 노출 쉼표·'적음' · 06 카드 집합 · 04 '(M/D 신규)' 기한 · 04 스킬 줄 0 · 05 머리·알 수 없음 %. 서술(매회차 표지 글)은 운영 서술 스크립트 몫.
# 표지가 없는 판(시험 fixture — 옛 판에서 사슬로 온 판)은 그 표지 단계를 건너뛴다 · 표지가 있는데 글이 옛 글도 새 글도 아니면 FAIL(손으로 바꾼 판).
LAYOUT_J = "r2026-10-J"
TRIM_LAYOUTS = (LAYOUT_J, "r2026-10-K", "r2026-10-L")   # 판 J 값 갈래(07 '적음'·쉼표 · 06 카드 집합 · 04 신규 기한 · KPI 클릭 '건' · 판 G 블록 글 — 판 K·L 도 그대로)
TITLE_OLD, TITLE_NEW = '<div class="title">네이버 검색광고 주간 리포트</div>', '<div class="title">네이버 검색광고 리포트</div>'
KPI_SUB_CTR = r'(<div class="label">평균 클릭률</div>\s*<div class="value">[^\n]*</div>)\n[ \t]*<div class="sub">업종 평균 수준</div>'
KPI_CLK_UNIT = r'(<div class="label">총 클릭수</div>\s*<div class="value">[^<]*<span class="unit">)회(</span></div>\s*<div class="sub">일 평균 [\d.]+)회(</div>)'
KPI_CLK_J = re.compile(r'<div class="label">총 클릭수</div>\s*<div class="value">[^<]*<span class="unit">건</span></div>\s*<div class="sub">일 평균 [\d.]+건</div>')
GROUP_OLD, GROUP_NEW = "['파워링크 광고','(4개 키워드 합산)']", "['파워링크 광고','(4개 그룹 · 자동매칭 포함)']"
FOOT04 = ('※ 평균순위는 파워링크 전용 지표(플레이스는 —) · 파워링크 첫 광고그룹 "노원필라테스"는 OFF 상태(키워드 10개 등록, 집행만 멈춤)라 이 표와 KPI 집계에서 제외.',
          "※ 평균순위 칸은 파워링크 그룹만 — 플레이스 순위는 01번 ②")
SRC07 = ("네이버 검색어 보고서는 광고 유형을 구분하지 않습니다. CPC 400원대는 파워링크, 900~1,300원대는 플레이스로 대략 구분됩니다.",
         '네이버 검색어 보고서는 광고 유형을 구분하지 않습니다. 매칭이 "확장"인 행은 파워링크 자동매칭(CPC 대개 600원 이하), "일치" 행은 대부분 플레이스(CPC 1,000원 이상)입니다.')
DESC12 = ("지난 회차 항목 이월 판정 + 다음 조치 · 비용 영향 큰 순", "다음 조치 · 비용 영향 큰 순")
BASIS_PERIOD = ("· <b>집계 기간</b>: 개업일(2026.08.26)부터 누적 — 네이버가 보고서를 최근 30일까지만 내려줘 2026.09.26부터 월별 원본을 따로 보관해 합산",
                "· <b>집계 기간</b>: 개업일(2026.08.26)부터 누적")
BASIS_TARGET = re.compile(r"· <b>타겟 지역</b>: [^<\n]*<br>\n[ \t]*")   # 줄째(다음 줄 머리 들여쓰기까지)
TO_FIXED = ("03-desc", "08-note", "09-desc", "09-call")   # 판 J 에서 숫자·날짜를 빼도 compare 가 숫자를 전부 읽는 표지(G1 — 매회차 → 고정)
TRIM_GONE = ("주간 리포트", "업종 평균 수준", "(4개 키워드 합산)", "평균순위는 파워링크 전용 지표", "900~1,300원대는 플레이스", "지난 회차 항목 이월 판정 +",
             "최근 30일까지만 내려줘", "<b>타겟 지역</b>", "4% 이상인 행만 진한 민트색")   # 판 J 가 뺀 고정 글(어디에도 0 — 운영 서술이 옛 고정 글을 다시 쓰면 apply·validate FAIL)


def legend07_tail(cfg_or_lay):
    """07-legend 끝에 붙는 한 구(판 J 결정 35) — 숫자 = config ctr_few_07.min_imps."""
    return f" · 노출 {int(cfg_or_lay['ctr_few_07']['min_imps'])}회 미만은 '적음'"


def basis_ctr(cfg):
    """12-basis 클릭률 강조 줄(판 J 결정 33) — 4% = config ctr_high_threshold · 20 = ctr_few_07.min_imps."""
    return (f"· <b>클릭률 강조</b>: 01·07번 표의 클릭률 {float(cfg['ctr_high_threshold']):g}% 이상 칸은 진한 민트색"
            f"(07번 노출 {int(cfg['ctr_few_07']['min_imps'])}회 미만 행은 '적음')")


def marker(h, name):
    """고정 표지 하나의 (여는 표지 끝, 닫는 표지 시작) — 없으면 None · 둘 이상이면 FAIL."""
    pat = re.compile(r"<!-- n:" + re.escape(name) + r":(?:매회차|고정) -->(.*?)<!-- /n -->", re.S)
    ms = list(pat.finditer(h))
    if len(ms) > 1:
        raise ApplyError(f"서술 표지 {name} 가 {len(ms)}개 — 손으로 바꾼 판으로 보임")
    return (ms[0].start(1), ms[0].end(1)) if ms else None


def swap_body(h, name, old, new):
    """고정 표지 안 글 old → new(정확히 같은 글일 때만 — 옛 글도 새 글도 아니면 FAIL). 표지가 없으면 그대로."""
    se = marker(h, name)
    if se is None:
        return h
    body = h[se[0]:se[1]]
    if body == new:
        return h
    if body != old:
        raise ApplyError(f"고정 표지 {name} 글이 판 I 글이 아님({body[:40]!r}…) — 손으로 바꾼 판으로 보임, 변환하지 않음")
    return h[:se[0]] + new + h[se[1]:]


def check_trim(h, cfg, why):
    """판 J 표지 — 뺀 고정 글(TRIM_GONE) 0 · KPI 총 클릭수 단위 '건'(값·보조 줄) 하나 · 네 표지(TO_FIXED)가 있으면 고정 · 07-legend·12-basis 가 있으면 새 글(config 숫자)."""
    gone = [w for w in TRIM_GONE if w in h]
    if gone:
        raise ApplyError(f"{why} 판 J 가 뺀 고정 글이 남음 {gone} — 운영 서술이 옛 고정 글을 다시 썼거나 손으로 바꾼 판")
    if len(KPI_CLK_J.findall(h)) != 1:
        raise ApplyError(f"{why} KPI 총 클릭수 단위 '건'(값 · 일 평균) {len(KPI_CLK_J.findall(h))}곳 ≠ 1 — 손으로 바꾼 판으로 보임")
    stale = [n for n in TO_FIXED if f"<!-- n:{n}:매회차 -->" in h]
    if stale:
        raise ApplyError(f"{why} 표지 {stale} 가 매회차 — 판 J 는 고정(compare 가 숫자를 전부 읽음)")
    se = marker(h, "07-legend")
    if se and not h[se[0]:se[1]].endswith(legend07_tail(cfg)):
        raise ApplyError(f"{why} 07-legend 끝이 {legend07_tail(cfg)!r} 가 아님(config ctr_few_07.min_imps)")
    se = marker(h, "12-basis")
    if se and basis_ctr(cfg) not in h[se[0]:se[1]]:
        raise ApplyError(f"{why} 12-basis 클릭률 강조 줄이 {basis_ctr(cfg)!r} 가 아님(config ctr_high_threshold · ctr_few_07)")


def convert_i_to_j(h, lay, cfg=None):
    """레이아웃 판 r2026-10-I → r2026-10-J(불필요 항목 빼기 — 고정 글만). 바뀌는 곳 = meta · masthead 제목(있으면) · KPI 평균 클릭률 보조 줄 · KPI 클릭 단위 둘 ·
    02 groupChart 이름 · 고정 표지 04-foot·07-src·12-desc 글 · 12-basis 세 줄 · 07-legend 끝 한 구 · 네 표지 종류. 앵커는 전부 정확히 하나(표지는 없으면 건너뜀) —
    옛 글이 아닌 고정 표지는 FAIL(손으로 바꾼 판, 변환 안 함). 구역·캔버스·접기·CSS·JS·다른 서술 표지 안쪽 바이트 그대로."""
    from reportlib import load_config
    cfg = cfg or load_config()
    h = once(rf'<meta name="report-layout" content="{LAYOUT_I}">', f'<meta name="report-layout" content="{LAYOUT_J}">', h)        # ①
    if h.count(TITLE_OLD) > 1:                                                                                                     # ② 제목
        raise ApplyError(f"masthead 제목 {TITLE_OLD!r} 가 {h.count(TITLE_OLD)}개")
    h = h.replace(TITLE_OLD, TITLE_NEW)
    h = once(KPI_SUB_CTR, lambda m: m.group(1), h)                                                                                 # ③ 평균 클릭률 보조 줄
    h = once(KPI_CLK_UNIT, lambda m: f"{m.group(1)}건{m.group(2)}건{m.group(3)}", h)                                              # ④ 클릭 단위
    h = once(re.escape(GROUP_OLD), lambda m: GROUP_NEW, h)                                                                         # ⑤ 02 groupChart 이름
    for name, (old, new) in (("04-foot", FOOT04), ("07-src", SRC07), ("12-desc", DESC12)):                                         # ⑥ 고정 표지 글
        h = swap_body(h, name, old, new)
    se = marker(h, "07-legend")                                                                                                    # ⑦ 07 범례 끝 한 구
    if se:
        body = h[se[0]:se[1]]
        if legend07_tail(cfg) in body or "회 미만은" in body:
            raise ApplyError("07-legend 에 '노출 N회 미만은' 이 이미 있음 — 손으로 바꾼 판으로 보임, 변환하지 않음")
        h = h[:se[1]] + legend07_tail(cfg) + h[se[1]:]
    se = marker(h, "12-basis")                                                                                                     # ⑧ 집계 기준 세 줄
    if se:
        body = h[se[0]:se[1]]
        old_ctr = f"· <b>클릭률 강조</b>: 01·07번 표에서 클릭률 {float(cfg['ctr_high_threshold']):g}% 이상인 행만 진한 민트색"
        if body.count(BASIS_PERIOD[0]) != 1 or len(BASIS_TARGET.findall(body)) != 1 or body.count(old_ctr) != 1:
            raise ApplyError("고정 표지 12-basis 가 판 I 글(집계 기간 · 타겟 지역 · 클릭률 강조 줄 각 하나)이 아님 — 손으로 바꾼 판으로 보임, 변환하지 않음")
        body = BASIS_TARGET.sub("", body.replace(BASIS_PERIOD[0], BASIS_PERIOD[1]).replace(old_ctr, basis_ctr(cfg)))
        h = h[:se[0]] + body + h[se[1]:]
    for name in TO_FIXED:                                                                                                          # ⑨ 네 표지 종류
        n = h.count(f"<!-- n:{name}:매회차 -->")
        if n > 1:
            raise ApplyError(f"서술 표지 {name} 가 {n}개 — 손으로 바꾼 판으로 보임")
        h = h.replace(f"<!-- n:{name}:매회차 -->", f"<!-- n:{name}:고정 -->")
    check_trim(h, cfg, "변환 뒤")                                                                                                  # ⑩
    return h


CARD_HEAD = re.compile(r'<div style="font-size:12px;font-weight:600;color:var\(--ink-soft\);">(\S+) <span style="color:var\(--mint-dark\);font-weight:700;">\([\d/]+ 등록, \d+일차\)</span></div>')
CARD_OPEN, CARD_CLOSE = '\n    <div class="card" style="margin-top:12px;">\n', "\n    </div>\n"


def card_groups(h):
    """06 구역 요약 카드의 그룹 이름(문서 순) — compare·validate 카드 정규식과 같은 머리."""
    a, b = bounds(h, 6)
    return CARD_HEAD.findall(h, a, b)


def drop_cards(h, keep):
    """판 J(결정 5) — 06 카드 중 keep(compute 06.카드) 밖 그룹의 카드 블록(`    <div class="card" style="margin-top:12px;">` 줄 ~ 그 카드 닫는 `    </div>` 줄 — 서술 표지
    06-card-<그룹> 째)을 지운다. 블록에 카드 머리가 하나가 아니거나 그 그룹 표지 밖의 것(다른 표지·캔버스·접기·표)이 있으면 FAIL(손으로 바꾼 판). (새 HTML, 지운 그룹 목록)."""
    gone = []
    for g in card_groups(h):
        if g in keep:
            continue
        a, b = bounds(h, 6)
        i = h.index(f'">{g} <span style="color:var(--mint-dark);font-weight:700;">(', a)
        s = h.rfind(CARD_OPEN, a, i)
        e = h.find(CARD_CLOSE, i)
        if s == -1 or e == -1 or e > b:
            raise ApplyError(f"06 카드 {g!r} 블록(카드 div 여닫이)을 못 찾음 — 손으로 바꾼 판으로 보임")
        blk = h[s + 1:e + len(CARD_CLOSE)]
        marks = re.findall(r"<!-- n:([^\s:]+):", blk)
        if len(CARD_HEAD.findall(blk)) != 1 or [m for m in marks if m != f"06-card-{g}"] or re.search(r"<canvas|<details|<table", blk):
            raise ApplyError(f"06 카드 {g!r} 블록에 카드 밖의 것(카드 머리 {len(CARD_HEAD.findall(blk))} · 표지 {marks}) — 손으로 바꾼 판으로 보임")
        h = h[:s + 1] + h[e + len(CARD_CLOSE):]
        gone.append(g)
    return h, gone


NEW_TAG = re.compile(r'\s*<span[^>]*>\(\d+/\d+ 신규\)</span>')   # 04 이름 칸 '(M/D 신규)' 메모(판 J 결정 30 — compute 04.신규 밖 그룹은 지운다)


# ── 판 K(r2026-10-K, 2026-10-26 — 01 요일 카드, 사용자 결정 "추천대로 진행해줘"): 01 차트 카드 뒤 · ① 박스 앞 카드 하나 + 차트 스크립트 끝(분기 도우미 뒤) 블록 하나 ──
# 새 구역 0(구역 11 그대로) · 새 CSS·색 0(.card·.sub-head·.note · 막대 #cdeee7 = 01 막대 · 라벨 ink) · PC·모바일 같은 HTML(7칸 — 모바일 가로 막대 분기·접기 없음) · 캔버스 7 → 8.
# 값(매 회차 — apply 판 K 갈래) = 막대 data(compute 01.요일.노출) · clicks(01.요일.클릭 — null 은 라벨 빈칸) · 보조 줄(검색 지면 · 첫날~끝날 · 요일마다 N일 / N~M일).
# 블록에 getElementById('dailyChart'|'rankChart') 리터럴 · 'M/D(요)' 꼴 labels · min-width · 5칸 td · .note-mint 를 쓰지 않는다(apply·compare·validate 01 첫 일치 앵커 보호).
LAYOUT_K = "r2026-10-K"
WEEKDAY_LAYOUTS = (LAYOUT_K, "r2026-10-L")   # 01 요일 카드가 있는 판(판 L 도 그대로)
WEEK_LABELS = "['월','화','수','목','금','토','일']"
WEEK_CARD = """    <div class="card" data-weekday="card" style="margin-top:12px;">
      <div class="sub-head" style="margin-top:0;">요일별 하루 평균</div>
      <div class="note" data-weekday="sub">검색 지면</div>
      <div style="height:200px;margin-top:8px;">
        <canvas id="weekdayChart"></canvas>
      </div>
    </div>
"""
WEEK_JS = """
// 8. Weekday average(판 K — 01 요일별 하루 평균 · 검색 지면): 막대 = 하루 평균 노출(라벨 막대 하단) · 막대 위 = 하루 평균 클릭(clicks — null 이면 빈칸).
//    PC·모바일 같은 모양(7칸) · 강조색·범례 없음 · 스크립트 맨 끝(이 블록의 예외가 위 차트 7개·분기 도우미를 막지 않게 — try 로 한 번 더 감쌈)
(function(){
  try {
    new Chart(document.getElementById('weekdayChart'), {
      type: 'bar',
      data: {
        labels: ['월','화','수','목','금','토','일'],
        datasets: [{
          label: '하루 평균 노출',
          data: [0, 0, 0, 0, 0, 0, 0],
          clicks: [null, null, null, null, null, null, null],
          backgroundColor: '#cdeee7',
          borderRadius: 6,
          maxBarThickness: 56,
          datalabels: {labels: {
            imp: {display: true, anchor: 'start', align: 'top', offset: 4, color: ink, font: {size:11, weight:'700'}, formatter: (v) => v.toLocaleString()},
            clk: {display: (ctx) => ctx.dataset.clicks[ctx.dataIndex] !== null, anchor: 'end', align: 'top', offset: 2, clip: false, color: ink, font: {size:11, weight:'700'},
                  formatter: (v, ctx) => Number(ctx.dataset.clicks[ctx.dataIndex]).toFixed(1) + '건'}
          }}
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        layout: { padding: {top: 22} },
        plugins: { legend: {display: false} },
        scales: {
          x: {grid:{display:false}, ticks:{font:{size:11}}},
          y: {beginAtZero: true, grid:{color:grid}, ticks:{font:{size:10}}}
        }
      }
    });
  } catch (e) {}
})();
"""
WEEK_SUB = r'(<div class="note" data-weekday="sub">)[^<\n]*(</div>)'
WEEK_CLICKS = r"(clicks:\s*\[)[^\]]*(\])"


def week_sub(W):
    """판 K 보조 줄 — `검색 지면 · M/D~M/D · 요일마다 N일`(일수가 다 같으면) / `… 요일마다 N~M일`(0일 요일이 있으면 범위에 0 포함). 글자는 사용자 승인 꼴."""
    lo, hi = min(W["일수"]), max(W["일수"])
    return f"검색 지면 · {W['첫날']}~{W['끝날']} · 요일마다 {lo}일" if lo == hi else f"검색 지면 · {W['첫날']}~{W['끝날']} · 요일마다 {lo}~{hi}일"


def canvases_at(lay, lid):
    """판 lid 의 캔버스 수 — config markers.canvases 는 config 판 기준(판 K·L 8)이라, 사슬 중간 판(I·J — 요일 카드 없음)을 검사할 때는 요일 캔버스 하나를 뺀다."""
    n = int(lay["markers"]["canvases"])
    return n - 1 if lay["layout_id"] in WEEKDAY_LAYOUTS and lid not in WEEKDAY_LAYOUTS else n


def check_weekday(h, lay, why):
    """판 K 표지 — 요일 카드 data-weekday card·sub 각 config markers.weekday_card(1) · 캔버스 weekdayChart 하나 · 01 구역 안 dailyChart 카드 뒤 · ① 박스 앞 ·
    차트 블록(getElementById('weekdayChart')) 하나 = 분기 도우미 뒤(스크립트 끝) · labels 월~일 · clicks 배열 하나."""
    want = int(lay["markers"].get("weekday_card", 1))
    nc, ns, nv = h.count('data-weekday="card"'), h.count('data-weekday="sub"'), h.count('<canvas id="weekdayChart">')
    if nc != want or ns != want or nv != want:
        raise ApplyError(f"{why} 요일 카드 표지 card {nc} · sub {ns} · 캔버스 {nv} ≠ config weekday_card {want} — 손으로 바꾼 판으로 보임")
    a, b = span_of(h, 1)
    d, w, t = h.find('<canvas id="dailyChart">', a, b), h.find('data-weekday="card"', a, b), h.find("① 일별 지표", a, b)
    if not (-1 < d < w < t):
        raise ApplyError(f"{why} 요일 카드가 01 구역 안 차트 카드 뒤 · ① 박스 앞이 아님 — 손으로 옮긴 판으로 보임")
    js = h.count("getElementById('weekdayChart')")
    hp = h.find("/* saero:mobile-helper")
    if js != 1 or not -1 < hp < h.find("getElementById('weekdayChart')"):
        raise ApplyError(f"{why} 요일 차트 블록 {js}개(분기 도우미 뒤 하나여야) — 손으로 바꾼 판으로 보임")
    blk = h[h.index("getElementById('weekdayChart')"):]
    blk = blk[:blk.find("</script>")]
    if WEEK_LABELS not in blk or len(re.findall(WEEK_CLICKS, blk)) != 1:
        raise ApplyError(f"{why} 요일 차트 블록의 labels(월~일)·clicks 배열이 아님 — 손으로 바꾼 판으로 보임")


def convert_j_to_k(h, lay):
    """레이아웃 판 r2026-10-J → r2026-10-K(01 요일 카드). 바뀌는 곳 = meta · 01 차트 카드(dailyChart) 바로 뒤 · ① 박스 카드 앞에 카드 하나 · 차트 스크립트의 분기 도우미 뒤
    (스크립트 끝)에 차트 블록 하나. 앵커는 전부 정확히 하나 — 차트 카드와 ① 박스 사이에 닫는 div 밖의 것이 있거나, 분기 도우미가 스크립트 끝이 아니거나, 요일 표지가
    이미 있으면 FAIL(손으로 바꾼 판, 변환 안 함). 다른 구역·01 차트·① ② ③·서술 표지·CSS 바이트 그대로. 값(막대·clicks·보조 줄)은 뒤의 apply 가 쓴다."""
    if "weekdayChart" in h or "data-weekday=" in h:
        raise ApplyError("판 J 인데 요일 카드 표지(weekdayChart · data-weekday)가 이미 있음 — 손으로 넣은 판으로 보임, 변환하지 않음")
    h = once(rf'<meta name="report-layout" content="{LAYOUT_J}">', f'<meta name="report-layout" content="{LAYOUT_K}">', h)        # ①
    a, b = span_of(h, 1)                                                                                                           # ② 카드 — 차트 카드 뒤 · ① 박스 앞
    cv = '<canvas id="dailyChart"></canvas>'
    if h.count(cv, a, b) != 1 or h.count("① 일별 지표", a, b) != 1:
        raise ApplyError(f"01 구역에 dailyChart 캔버스 {h.count(cv, a, b)}개 · ① 머리글 {h.count('① 일별 지표', a, b)}개 — 각각 하나여야 함")
    i = h.index(cv, a) + len(cv)
    t = h.index("① 일별 지표", a)
    k = h.rfind('<div class="card"', i, t)
    ls = h.rindex("\n", 0, k) + 1 if k != -1 else -1
    if k == -1 or not re.fullmatch(r"(\s*</div>){3}\s*", h[i:ls]):
        raise ApplyError("01 차트 카드와 ① 박스 사이에 닫는 div 셋 밖의 것이 있음 — 손으로 바꾼 판으로 보임, 변환하지 않음")
    h = h[:ls] + WEEK_CARD + h[ls:]
    if h.count("/* saero:mobile-helper") != 1:                                                                                     # ③ 차트 블록 — 분기 도우미 뒤
        raise ApplyError(f"분기 도우미 시작 표지가 {h.count('/* saero:mobile-helper')}개 — 손으로 바꾼 판으로 보임")
    j = find1(h, "\n})();\n", h.index("/* saero:mobile-helper")) + len("\n})();\n")
    if not h.startswith("</script>", j):
        raise ApplyError("분기 도우미가 차트 스크립트 끝이 아님 — 손으로 바꾼 판으로 보임, 변환하지 않음")
    h = h[:j] + WEEK_JS.lstrip("\n") + h[j:]
    check_weekday(h, lay, "변환 뒤")                                                                                               # ④
    return h


def weekday_values(h, R):
    """판 K 값(매 회차) — 요일 차트 막대 data = compute 01.요일.노출 · clicks = 01.요일.클릭(null 그대로 — 소수 1자리) · 보조 줄 = week_sub. compute 에 "요일" 이 없거나
    꼴이 다르면 FAIL(옛 값을 남기지 않는다)."""
    W = (R.get("01") or {}).get("요일")
    if not (isinstance(W, dict) and all(isinstance(W.get(x), list) and len(W[x]) == 7 for x in ("일수", "노출", "클릭")) and W.get("첫날") and W.get("끝날")):
        raise ApplyError('compute.json "01.요일" 없음 또는 꼴이 다름(첫날·끝날 · 일수·노출·클릭 7칸) — compute.py 를 판 K 로 다시')
    i = find1(h, "getElementById('weekdayChart')")
    j = h.find("</script>", i)
    blk, n1 = re.subn(r"(label:\s*'하루 평균 노출'\s*,\s*data:\s*\[)[^\]]*", lambda m: m.group(1) + ", ".join(str(int(x)) for x in W["노출"]), h[i:j], count=1)
    blk, n2 = re.subn(WEEK_CLICKS, lambda m: m.group(1) + ", ".join("null" if x is None else f"{float(x):.1f}" for x in W["클릭"]) + m.group(2), blk, count=1)
    if n1 != 1 or n2 != 1:
        raise ApplyError(f"요일 차트 블록 data {n1} · clicks {n2} — 각각 하나여야 함")
    h = h[:i] + blk + h[j:]
    return once(WEEK_SUB, lambda m: m.group(1) + week_sub(W) + m.group(2), h)


# ── 판 L(r2026-10-L, 2026-10-27 — 하루예산 카드, 사용자 결정 "추천대로 7건만 보여주고 진행해줘"): 광고비 잔액 카드 바로 뒤 한 줄 전체 카드 하나(.kpi-row 마지막 자식) ──
# 새 구역 0(구역 01~11 번호 그대로) · 강조색 ink(잔액 카드와 같은 값 — 새 색·새 뜻 0) · 접기 = 기존 .fold·.fold-more(인쇄 때 펼침은 기존 접기 스크립트 — 모든 details) ·
# 새 CSS 두 줄(카드 안 접기 자리 · 목록 줄 — 팔레트 변수만) · PC·모바일 같은 HTML. 값(매 회차 — apply 판 L 갈래 budget_values) = compute "예산".
# 카드 글에 `data-balance` · `광고비 잔액` · `일 평균` · `클릭당 평균` · `<td>`·`<tbody>` · `getElementById(` · 'M/D(요)' 꼴 labels · 07/03/04 summary 꼴(`이전 N` · `나머지 N행` · `표 N행`)을
# 쓰지 않는다(validate parse_kpi_tiles · compare _kpi sub · apply KPI once · 03/04/07 접기 앵커 보호 — 목록 날짜 `M/D(요)` 는 HTML 글이라 날짜축 labels 셈 밖).
LAYOUT_L = "r2026-10-L"
BUDGET_LAYOUTS = (LAYOUT_L,)   # 하루예산 카드가 있는 판
BUDGET_CSS = """  /* 하루예산 카드(레이아웃 판 r2026-10-L, 2026-10-27) — 잔액 카드 아래 한 줄 전체(.kpi-wide) · 접기는 03 과 같은 .fold·.fold-more(인쇄 때 펼침 = 접기 스크립트).
     카드 안 접기를 장식 원(.kpi::after) 위로 · 목록 줄 = 시각 왼쪽 · 설정 값 오른쪽(좁으면 줄바꿈). 값·보조 줄·summary·목록은 scripts/apply.py 가 매 회차 compute.json 의 예산으로 쓴다 */
  .kpi .budget-fold{margin-top:8px;position:relative;}
  .budget-stops > div{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 12px;padding:4px 0;border-top:1px solid var(--line);font-size:12px;color:var(--ink);}
"""
BUDGET_CARD = """    <div class="kpi kpi-wide" data-budget="card" style="--accent:#1c2b2a;">
      <div class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3.5 17a8.5 8.5 0 0 1 17 0"/><path d="M12 17l4.5-5.5"/><circle cx="12" cy="17" r="1.2"/></svg></div>
      <div class="label">하루예산 · 예산 도달 멈춤</div>
      <div class="value" data-budget="value">확인 못 함</div>
      <div class="sub" data-budget="sub">—</div>
      <details class="fold budget-fold" data-budget="fold">
        <summary class="fold-more" data-budget="summary">멈춤 기록 확인 못 함</summary>
        <div class="budget-stops" data-budget="list">
        </div>
      </details>
    </div>
"""
BAL_END = r'(<div class="sub" data-balance="sub">[^<\n]*</div>\n    </div>\n)(  </div>\n)'   # 잔액 카드 끝 + .kpi-row 닫힘(정확히 하나)
BUD_VALUE = r'(<div class="value" data-budget="value">)[^\n]*?(</div>)'
BUD_SUB = r'(<div class="sub" data-budget="sub">)[^<\n]*(</div>)'
BUD_SUM = r'(<summary class="fold-more" data-budget="summary">)[^<\n]*(</summary>)'
BUD_LIST = r'(<div class="budget-stops" data-budget="list">\n)(?:[ \t]*<div><span>[^\n]*\n)*([ \t]*</div>)'
BUD_KEYS = ("card", "value", "sub", "fold", "summary", "list")


def check_budget(h, lay, why):
    """판 L 표지 — data-budget card·value·sub·fold·summary·list 각 config markers.budget_card(1) · .kpi-row 안 잔액 카드 바로 뒤(01 섹션 앞) · .kpi-row 마지막 자식 · 접기는 카드 안."""
    want = int(lay["markers"].get("budget_card", 1))
    n = [h.count(f'data-budget="{k}"') for k in BUD_KEYS]
    if n != [want] * len(BUD_KEYS):
        raise ApplyError(f"{why} 하루예산 카드 표지 {dict(zip(BUD_KEYS, n))} ≠ 각 config budget_card {want} — 손으로 바꾼 판으로 보임")
    kr, bv, bc, s1 = h.find('<div class="kpi-row">'), h.find('data-balance="value"'), h.find('data-budget="card"'), h.find("<!-- Section 1:")
    if not (-1 < kr < bv < bc < s1):
        raise ApplyError(f"{why} 하루예산 카드가 .kpi-row 안 잔액 카드 뒤(01 섹션 앞)가 아님 — 손으로 옮긴 판으로 보임")
    a = h.rindex("\n", 0, bc) + 1
    e = h.find("\n    </div>\n", bc)
    if not h.startswith('    <div class="kpi kpi-wide" data-budget="card"', a) or e == -1 or not h.startswith("\n    </div>\n  </div>\n", e) or h[e + len("\n    </div>\n  </div>\n"):s1].strip():
        raise ApplyError(f"{why} 하루예산 카드가 .kpi-row 마지막 자식(한 줄 전체 · 바로 뒤 01 섹션)이 아님 — 손으로 바꾼 판으로 보임")
    if not a < h.find('data-budget="fold"') < h.find('data-budget="list"') < e or h.count("<details", a, e) != 1:
        raise ApplyError(f"{why} 하루예산 카드 접기·목록이 카드 안 하나가 아님 — 손으로 바꾼 판으로 보임")
    if not re.search(r'<div class="sub" data-balance="sub">[^<\n]*</div>\n    </div>\n\Z', h[max(0, a - 400):a]):
        raise ApplyError(f"{why} 하루예산 카드 바로 앞이 잔액 카드가 아님 — 손으로 옮긴 판으로 보임")


def convert_k_to_l(h, lay):
    """레이아웃 판 r2026-10-K → r2026-10-L(하루예산 카드). 바뀌는 곳 = meta · `</style>` 앞 CSS 두 줄 · 잔액 카드 바로 뒤(.kpi-row 닫힘 앞) 카드 하나 — 앵커 셋 다 정확히 하나.
    카드 넷·잔액 카드·섹션 HTML·서술 표지·스크립트는 건드리지 않는다. 카드 값·보조 줄·summary·목록은 뒤의 apply 가 compute.json "예산"으로 쓴다(템플릿은 자리만 — '확인 못 함')."""
    if "data-budget=" in h or "budget-stops" in h:
        raise ApplyError("판 K 인데 하루예산 카드 표지(data-budget · budget-stops)가 이미 있음 — 손으로 넣은 판으로 보임, 변환하지 않음")
    h = once(rf'<meta name="report-layout" content="{LAYOUT_K}">', f'<meta name="report-layout" content="{LAYOUT_L}">', h)        # ①
    h = once(r"(\n</style>)", lambda m: "\n" + BUDGET_CSS.rstrip("\n") + m.group(1), h)                                          # ② CSS 두 줄
    h = once(BAL_END, lambda m: m.group(1) + BUDGET_CARD + m.group(2), h)                                                          # ③ 카드(잔액 카드 뒤)
    check_budget(h, lay, "변환 뒤")                                                                                                # ④
    return h


def _won_txt(v):
    return "제한 없음" if v is None else f"{c(v)}원"


def budget_groups(gs):
    """켜진 그룹 한도 목록 → 괄호 글 — 다 같으면 '그룹마다 N원' · 다르면 '그룹 a~b원' · 전부 한도 없음 '그룹 제한 없음' · 섞이면 '그룹 a원~제한 없음' · 0개 '켜진 그룹 없음'."""
    if not gs:
        return "켜진 그룹 없음"
    nums = sorted(x for x in gs if x is not None)
    if not nums:
        return "그룹 제한 없음"
    if len(nums) < len(gs):
        return f"그룹 {c(nums[0])}원~제한 없음"
    return f"그룹마다 {c(nums[0])}원" if nums[0] == nums[-1] else f"그룹 {c(nums[0])}~{c(nums[-1])}원"


def budget_texts(B):
    """compute "예산" → (값 HTML, 보조 줄, summary, 목록 [(시각, 설정 값 글)]). 글자는 사용자 승인 꼴(2026-10-27 목업 2벌째):
    값 `플레이스 20,000원` + 작은 글 ` · 최근 7일 N번 멈춤` · 보조 줄 `파워링크 30,000원(그룹마다 15,000원) · 멈춤 N번` ·
    summary `M/D 뒤 N일 중 N번 멈춤(M/D~M/D) 펼치기`(0번이면 `M/D 뒤 N일 중 멈춤 0번 펼치기` · 변경이 기록 구간 밖이면 앞에 `기록 시작 `) · 목록 줄 `M/D(요) HH:MM`(00:00~00:09 줄은 compute 가 전날 몫 `M/D(요) 밤 · 기록 M/D HH:MM` — 2026-10-27) · `하루예산 N원`.
    예산 읽기 실패 = 값 `확인 못 함` · 보조 줄 `M/D(요) HH:MM 조회 실패` · summary `멈춤 기록 확인 못 함 — 하루예산 조회 실패` · 빈 목록(잔액 카드와 같은 꼴) /
    멈춤 셈 못 함 = 작은 글 ` · 최근 7일 멈춤 확인 못 함` · ` · 멈춤 확인 못 함` · summary `멈춤 기록 확인 못 함 — <사유>` · 빈 목록.
    (2026-12-11 개선 U1 — 목업 승인 "승인, 권장대로") 멈춤 "빈날" 이 있으면(기록 구간 끝이 집계 끝날보다 하루 이름 — compute 가 끝 := 기록 구간 끝으로 셈) 아는 데까지:
    작은 글 ` · M/D까지 최근 7일 N번 멈춤` · 보조 줄 `… · M/D까지 멈춤 N번` · summary `M/D 뒤 N일 중 N번 멈춤(M/D까지) · M/D 멈춤은 확인 못 함 펼치기`(범위 괄호 자리에 '(M/D까지)' ·
    0번이면 `… 중 멈춤 0번(M/D까지) · …`) · 목록 그대로(M/D = "끝" · 빈 날 = "빈날"). "빈날" 이 없으면(수집 된 날) 글 그대로."""
    if B.get("상태") == "fail":
        return "확인 못 함", f"{B['기준']} 조회 실패", "멈춤 기록 확인 못 함 — 하루예산 조회 실패", []
    S = B["멈춤"]
    sp, sw = (S.get("플레이스"), S.get("파워링크")) if S.get("상태") == "ok" else (None, None)
    gap = S.get("빈날") if S.get("상태") == "ok" else None
    upto = f"{S['끝']}까지 " if gap else ""
    P, W = B["플레이스"], B["파워링크"]
    if P["상태"] != "ok":
        amt, unit = P["상태"], ""
    elif len(P["그룹"]) == 1:
        amt, unit = ("제한 없음", "") if P["한도"] is None else (c(P["한도"]), "원")
    elif not P["그룹"]:
        amt, unit = "켜진 그룹 없음", ""
    else:   # 켜진 그룹 둘 이상 — 캠페인 값(그룹 괄호) — 파워링크 줄과 같은 꼴
        amt, unit = ("제한 없음", "") if P["캠페인"] is None else (c(P["캠페인"]), "원")
        unit += f"({budget_groups(P['그룹'])})"
    recent = f" · {upto}최근 7일 {sp['최근7일']}번 멈춤" if sp else " · 최근 7일 멈춤 확인 못 함"
    val = f'플레이스 {amt}<span class="unit">{unit}{recent}</span>'
    pw = W["상태"] if W["상태"] != "ok" else f"{_won_txt(W['캠페인'])}({budget_groups(W['그룹'])})"
    sub = f"파워링크 {pw} · " + (f"{upto}멈춤 {sw['횟수']}번" if sw else "멈춤 확인 못 함")
    if not sp:
        why = S.get("사유") if S.get("상태") != "ok" else "플레이스 캠페인을 못 가름"
        return val, sub, f"멈춤 기록 확인 못 함 — {why}", []
    head = ("" if sp["시작종류"] == "변경" else "기록 시작 ") + f"{sp['시작']} 뒤 {sp['일수']}일 중 "
    if gap:
        summ = head + (f"{sp['횟수']}번 멈춤" if sp["횟수"] else "멈춤 0번") + f"({S['끝']}까지) · {gap} 멈춤은 확인 못 함 펼치기"
    elif sp["횟수"]:
        a, b = sp["범위"]
        summ = head + f"{sp['횟수']}번 멈춤({a if a == b else f'{a}~{b}'}) 펼치기"
    else:
        summ = head + "멈춤 0번 펼치기"
    rows = [(r["일시"], "하루예산 —" if r["하루예산"] is None else f"하루예산 {c(r['하루예산'])}원") for r in sp["줄"]]
    return val, sub, summ, rows


def budget_values(h, R):
    """판 L 값(매 회차 — 변환을 건너뛴 회차에도). compute.json "예산" 이 없거나 꼴이 다르면 FAIL(카드를 옛 값으로 두지 않는다 — 5단계는 balance.py → compute … --balance · --extra)."""
    B = R.get("예산")
    if not isinstance(B, dict) or B.get("상태") not in ("ok", "fail") or not isinstance(B.get("기준"), str) or not BAL_STAMP.fullmatch(B["기준"]):
        raise ApplyError('compute.json "예산" 없음 또는 꼴이 다름(상태 ok|fail · 기준 M/D(요일) HH:MM) — 5단계는 balance.py → compute.py … --balance work/balance.json --extra work/extra → apply.py 순서')
    try:
        val, sub, summ, rows = budget_texts(B)
    except (KeyError, TypeError, ValueError, IndexError) as e:
        raise ApplyError(f'compute.json "예산" 꼴이 다름({type(e).__name__}: {e}) — compute.py 를 판 L 로 다시')
    h = once(BUD_VALUE, lambda m: m.group(1) + val + m.group(2), h)
    h = once(BUD_SUB, lambda m: m.group(1) + esc(sub) + m.group(2), h)
    h = once(BUD_SUM, lambda m: m.group(1) + esc(summ) + m.group(2), h)
    body = "".join(f"          <div><span>{esc(a)}</span><span>{esc(b)}</span></div>\n" for a, b in rows)
    return once(BUD_LIST, lambda m: m.group(1) + body + m.group(2), h)


# 판 사슬 — (옛 판, 새 판, 변환). meta 가 사슬 위에 있으면 config 판까지 차례로(--layout 일 때만)
STEPS = (("r2026-10-B", LAYOUT_C, convert_b_to_c), (LAYOUT_C, LAYOUT_D, convert_c_to_d), (LAYOUT_D, LAYOUT_E, convert_d_to_e),
         (LAYOUT_E, LAYOUT_F, convert_e_to_f), (LAYOUT_F, LAYOUT_G, convert_f_to_g), (LAYOUT_G, LAYOUT_H, convert_g_to_h),
         (LAYOUT_H, LAYOUT_I, convert_h_to_i), (LAYOUT_I, LAYOUT_J, convert_i_to_j), (LAYOUT_J, LAYOUT_K, convert_j_to_k),
         (LAYOUT_K, LAYOUT_L, convert_k_to_l))


def chain(frm, to):
    """frm 판에서 to 판까지의 변환 목록(사슬 순서) — 닿지 못하면 None."""
    path = []
    for a, b, f in STEPS:
        if frm == to:
            break
        if frm == a:
            path.append(f)
            frm = b
    return path if frm == to else None


def trs(block):
    return re.findall(r"<tr[^>]*>.*?</tr>", block, re.S)


def td(v, cls="num"):
    return f'            <td class="{cls}">{v}</td>'


def tr(cells, style=""):
    return "          <tr" + style + ">\n" + "\n".join(cells) + "\n          </tr>"


def apply(h, R, cfg, layout=False):
    """layout = --layout(옛 판·사슬 위 옛 판이면 config 판까지 변환). meta = config layout_id 면 변환 없이 값만(멱등).
    판 사슬: meta 없음 → convert_layout(LAYOUT_B) → convert_b_to_c → convert_c_to_d → convert_d_to_e → convert_e_to_f → convert_f_to_g → convert_g_to_h → convert_h_to_i ·
    meta r2026-10-B → C → D → E → F → G → H → I · meta r2026-10-C·D·E·F·G·H → … → I · meta = config → 값만 · 사슬 밖 FAIL.
    config 대조(details 수 · 분기 표지 수 · 판 F 잔액 카드 표지 · 판 G 추가 블록 표지 · 판 H 07 정식표 접기 자리 · 판 I 구역 11·캔버스 7·지면 흔적 0)는 사슬 끝에 한 번(값만 경로 포함).
    판 F·G·H·I 는 compute.json "잔액" 이 없으면 FAIL(balance_values) · 판 G·H·I 블록은 "변경기록"·"성별연령" 이 없으면 '확인 못 함'(extra_values — FAIL 아님).
    판 I 는 01 ① 5칸(날짜·노출·클릭·CTR·CPC)이고 placementChart·10 표를 쓰지 않는다(판 H 까지는 7칸 + placementChart + 10 표 4행).
    판 J(TRIM_LAYOUTS)는 값 갈래가 더 있다 — KPI 클릭 '건' · 07 노출 쉼표·'적음' · 06 카드 집합(drop_cards) · 04 '(M/D 신규)' 기한(compute 04.신규) · 판 G 블록 글(trim).
    판 K(WEEKDAY_LAYOUTS)는 사슬 끝에 check_weekday(요일 카드 표지·자리 · 차트 블록 = 분기 도우미 뒤) · 값 갈래 weekday_values(compute "01.요일" — 없으면 FAIL) ·
    캔버스 수는 판마다(canvases_at — config markers.canvases 8 은 판 K 기준 · 사슬 중간 I·J 검사는 7).
    판 L(BUDGET_LAYOUTS)는 사슬 끝에 check_budget(하루예산 카드 표지·자리 · .kpi-row 마지막 자식) · 값 갈래 budget_values(compute "예산" — 없으면 FAIL)."""
    lay = cfg["report_layout"]
    lid, k = lay["layout_id"], int(lay["recent_days"])
    trim = lid in TRIM_LAYOUTS
    if k < 1:
        raise ApplyError(f"config report_layout.recent_days {k} — 1 이상이어야 함")
    k7 = top_rows_07(lay) if lid in FOLD07_LAYOUTS else None   # 판 H 07 정식표 위 표 행 수(쓰기 전에 FAIL)
    metas = LAYOUT_META.findall(h)
    if len(metas) > 1:
        raise ApplyError(f'<meta name="report-layout"> 가 {len(metas)}개')
    bid = LAYOUT_B["layout_id"]
    if not metas:
        if not layout:
            raise ApplyError(f"레이아웃 판 meta 없음 — --layout 을 붙여 다시(옛 모양 → {lid} 변환 + 값 교체)")
        path = chain(bid, lid)
        if path is None:
            raise ApplyError(f"config 레이아웃 판 {lid!r} 은 판 사슬 밖 — 옛 모양에서 바꾸는 변환이 없음")
        h = convert_layout(h, LAYOUT_B)
    else:
        path = chain(metas[0], lid)
        if path is None:
            raise ApplyError(f"레이아웃 판 meta {metas[0]!r} ≠ config {lid!r} — 이 판에서 바꾸는 변환은 없음(판 변경은 설계 회차·사용자 결정)")
        if path and not layout:
            raise ApplyError(f"레이아웃 판 meta {metas[0]} ≠ config {lid} — --layout 을 붙여 {metas[0]} → {lid}")
    for f in path:
        h = f(h, lay, cfg) if f is convert_i_to_j else f(h, lay)
    if LAYOUT_META.findall(h) != [lid]:
        raise ApplyError(f"변환 뒤 레이아웃 판 meta {LAYOUT_META.findall(h)} ≠ config {lid!r}")
    if len(DETAILS.findall(strip_extra(h))) != int(lay["markers"]["details"]):   # 판 G 추가 블록 안 접기는 빼고 센다(strip_extra)
        raise ApplyError(f"레이아웃 판 {lid} 인데 details {len(DETAILS.findall(strip_extra(h)))}개 ≠ config {lay['markers']['details']} — 접기를 손으로 바꾼 판으로 보임")
    check_branches(h, lay, f"레이아웃 판 {lid} 인데")
    if lid in CARD_LAYOUTS:
        check_balance(h, lay, f"레이아웃 판 {lid} 인데")
    if lid in EXTRA_LAYOUTS:
        check_extra_blocks(h, lay, f"레이아웃 판 {lid} 인데")
    if lid in FOLD07_LAYOUTS:
        check_fold07(h, f"레이아웃 판 {lid} 인데")
    if lid in NOPLACE_LAYOUTS:
        check_noplace(h, lay, f"레이아웃 판 {lid} 인데", lid)
    if trim:
        check_trim(h, cfg, f"레이아웃 판 {lid} 인데")
    if lid in WEEKDAY_LAYOUTS:
        check_weekday(h, lay, f"레이아웃 판 {lid} 인데")
    if lid in BUDGET_LAYOUTS:
        check_budget(h, lay, f"레이아웃 판 {lid} 인데")
    h = once(M_LINE.pattern, lambda m: m_line(lay), h)   # 분기 도우미 M 줄 = config report_layout.mobile(매 회차 — 변환을 건너뛴 회차에도)
    if lid in CARD_LAYOUTS:
        h = balance_values(h, R)                          # 판 F 잔액 카드 값·보조 줄(매 회차 — compute.json "잔액")
    if lid in EXTRA_LAYOUTS:
        h = extra_values(h, R, trim)                      # 판 G 04·05 추가 블록(매 회차 — compute.json "성별연령"·"변경기록", 없으면 '확인 못 함' · 판 J 글)
    if lid in WEEKDAY_LAYOUTS:
        h = weekday_values(h, R)                          # 판 K 01 요일 카드 막대·clicks·보조 줄(매 회차 — compute.json "01.요일", 없으면 FAIL)
    if lid in BUDGET_LAYOUTS:
        h = budget_values(h, R)                           # 판 L 하루예산 카드 값·보조 줄·summary·목록(매 회차 — compute.json "예산", 없으면 FAIL)
    K = R["KPI"]
    # masthead·og·KPI
    h = once(r"(집계 기간<b>)[^<]+(</b>)", rf'\g<1>{R["masthead"]}\g<2>', h)
    h = once(r'(og:description" content=")[^"]+', rf'\g<1>{R["og"]}', h)
    for label, val in [("총 노출수", c(K["노출"])), ("총 클릭수", c(K["클릭"])), ("평균 클릭률", f"{K['CTR']:g}"), ("총 광고비", c(K["광고비"]))]:
        h = once(rf'(<div class="label">{label}</div>\s*<div class="value">)[^<]+', rf"\g<1>{val}", h)
    h = once(r'일 평균 [\d.]+회(</div>\s*</div>\s*<div class="kpi" style="--accent:#2ea88f;">)', rf'일 평균 {K["일평균노출"]}회\g<1>', h)
    u = "건" if trim else "회"   # 판 J(결정 37) — 클릭 단위 '건'(노출은 '회' 그대로)
    h = once(rf'(총 클릭수</div>\s*<div class="value">[^<]+<span class="unit">{u}</span></div>\s*<div class="sub">)일 평균 [\d.]+{u}', rf'\g<1>일 평균 {K["일평균클릭"]}{u}', h)
    h = once(r"클릭당 평균 [\d,]+원", f'클릭당 평균 {c(K["클릭당"])}원', h)
    h = re.sub(r'min-width:\s*\d+px;">(\s*<canvas id="(?:dailyChart|rankChart)")', rf'min-width:{R["minwidth"]}px;">\g<1>', h)
    h = re.sub(r'(height:280px; )min-width:\d+px;(">\s*<canvas id="dailyChart")', rf'\g<1>min-width:{R["minwidth"]}px;\g<2>', h)
    # 01·06 두 컨테이너만 센다(옛 판은 문서 전체 개수 — 기간 8일 이하면 바닥값 650px 이 09번 고정 650px 과 겹쳐 3이 됨)
    n_mw = len(re.findall(rf'min-width:{R["minwidth"]}px;">\s*<canvas id="(?:dailyChart|rankChart)"', h))
    if n_mw != 2:
        raise ApplyError(f'차트 min-width:{R["minwidth"]}px 가 2곳(dailyChart·rankChart)이 아니라 {n_mw}곳')

    # 차트 배열·라벨 — getElementById('<id>') 부터 다음 new Chart 까지 안에서 한 번
    def chart(h, cid, label, arr, fmt=str):
        i = find1(h, f"getElementById('{cid}')")
        j = h.find("new Chart", i + 10)
        j = len(h) if j == -1 else j
        pat = rf"(label:\s*'{label}'\s*,\s*data:\s*\[)[^\]]*" if label else r"(data:\s*\[)[^\]]*"
        blk, n = re.subn(pat, lambda m: m.group(1) + ", ".join(fmt(x) for x in arr), h[i:j], count=1)
        if n != 1:
            raise ApplyError(f"차트 {cid} {label or 'data'} 배열 없음")
        return h[:i] + blk + h[j:]

    def labels(h, cid, arr):
        i = find1(h, f"getElementById('{cid}')")
        j = h.find("new Chart", i + 10)
        j = len(h) if j == -1 else j
        blk, n = re.subn(r"labels:\s*\[[^\]]*\]", "labels: [" + ",".join(f"'{x}'" for x in arr) + "]", h[i:j], count=1)
        if n != 1:
            raise ApplyError(f"차트 {cid} labels 없음")
        return h[:i] + blk + h[j:]

    h = labels(h, "dailyChart", R["01"]["labels"]); h = labels(h, "rankChart", R["01"]["labels"])
    h = chart(h, "dailyChart", "노출수", R["01"]["노출"]); h = chart(h, "dailyChart", r"총비용\(원\)", R["01"]["총비용"])
    h = chart(h, "groupChart", "노출수", R["02"]["groupChart"]["노출"]); h = chart(h, "groupChart", "클릭수", R["02"]["groupChart"]["클릭"])
    h = chart(h, "costPie", None, R["02"]["costPie"])
    h = once(r"광고비 비중 \(총 [\d,]+원\)", f'광고비 비중 (총 {c(K["광고비"])}원)', h)
    h = chart(h, "mediaChart", "노출수", [t["노출"] for t in R["05"]["top5"]]); h = media_labels(h, R["05"]["top5"])
    h = chart(h, "deviceChart", None, R["05"]["device"])
    h = chart(h, "rankChart", "평균노출순위", R["06"]["rankChart"], lambda x: f"{x:.2f}")
    h = chart(h, "hourlyChart", "노출수", R["09"]["노출"]); h = chart(h, "hourlyChart", "클릭수", R["09"]["클릭"])
    if lid not in NOPLACE_LAYOUTS:   # 판 H 까지 — 10 지면 구역 placementChart(판 I 는 구역째 없음)
        h = chart(h, "placementChart", "노출수", R["10"]["placement"]["노출"]); h = chart(h, "placementChart", "클릭수", R["10"]["placement"]["클릭"])

    # 01 표·순위 5칸 — 표는 최신 위(compute 표5 오름차순 [::-1] — 2026-10-15 사용자 요청, 03 과 같은 방향) · 순위 5칸은 오름차순 그대로
    # 순위 5칸 끝 앵커는 서술 없이 grid 닫는 줄 + 다음 note 여는 태그(서술 표지 유무와 무관) · 판 I 는 5칸(검색·콘텐츠 칸 없음 — 사용자 결정 2026-10-23)
    def row1(r):
        sc = [] if lid in NOPLACE_LAYOUTS else [td(r["검색"]), td(r["콘텐츠"])]
        return tr([td(r["날짜"], "name-cell"), td(r["노출"])] + sc + [td(r["클릭"]), td(f"{r['CTR']:.2f}%", "num ctr-high" if r["hl"] else "num"), td(f"{c(r['CPC'])}원")])
    rows = [row1(r) for r in R["01"]["표5"][::-1]]
    h, _ = tbody(h, "① 일별 지표", "\n".join(rows) + "\n")
    cells = []
    for g in R["01"]["플레이스순위5"]:
        col = "color:var(--mint-dark);" if g["날짜"] == R["01"]["순위민트"] else ""
        cells.append(f'        <div>\n          <div style="font-size:11px;color:var(--ink-soft);margin-bottom:2px;">{g["날짜"]}</div>\n'
                     f'          <div style="font-size:15px;font-weight:800;{col}">{g["순위"]:.2f}위</div>\n        </div>')
    h = once(r'(<div style="display:grid;grid-template-columns:repeat\(5,1fr\);gap:6px;margin-bottom:6px;">\n).*?(\n      </div>\n      <div class="note">)',
             lambda m: m.group(1) + "\n".join(cells) + m.group(2), h, re.S)

    # 03 — 위 표 = 합계(굵게) + 최근 recent_days 일 최신 위 · 접힌 표 = 나머지 날짜 최신 위(DOM 전체 = 합계 + 날짜 역순) · summary "이전 N일(M/D~M/D)"
    def p3(v):
        return [td(f"{c(v[0])}원"), td(v[1]), td("–" if v[2] is None else f"{c(v[2])}원")]

    def row3(r):
        return tr([td(r["날짜"], "name-cell")] + p3(r["플레이스"]) + p3(r["파워링크"]) + [td(f"{c(r['합계'])}원")])
    rows3 = R["03"]["rows"]
    recent, older = rows3[-k:][::-1], rows3[:-k][::-1]
    T = R["03"]["합계"]
    top = [tr([td("합계", "name-cell")] + p3(T["플레이스"]) + p3(T["파워링크"]) + [td(f"{c(T['총'])}원")], ' style="font-weight:800;"')] + [row3(r) for r in recent]
    h, _ = tbody(h, "<!-- Section 3", "\n".join(top) + "\n        ")
    i3, i4 = bounds(h, 3)
    h, _ = tbody(h, "<summary", "".join(row3(r) + "\n" for r in older) + "        ", start=i3, stop=i4)   # 접힌 표 = 03 첫 summary 뒤 첫 tbody

    def md(r):
        return r["날짜"].split("(")[0]
    h = once_in(h, 3, r"(<summary[^>]*>)이전 \d+일(?:\([^)<]*\))? 펼치기(</summary>)",
                lambda m: m.group(1) + (f"이전 {len(older)}일({md(older[-1])}~{md(older[0])}) 펼치기" if older else "이전 0일 펼치기") + m.group(2))

    # 04 — 유형 태그·이름 칸 메모는 직전 행 그대로(새 그룹이면 멈춤)
    h, old = tbody(h, "<!-- Section 4", "@@04@@")
    prev = {}
    for t in trs(old):
        tds = re.findall(r"<td[^>]*>.*?</td>", t, re.S)
        prev[re.sub(r"<[^>]+>", "", tds[1]).split("(")[0].strip()] = tds[:2]
    rows = []
    for r in R["04"]["rows"]:
        if r["그룹"] not in prev:
            raise ApplyError(f"04 표에 없는 새 그룹 {r['그룹']!r} — 유형 태그·이름 칸을 사람이 한 행 넣은 뒤 다시")
        a, b = prev[r["그룹"]]
        if trim and r["그룹"] not in R["04"]["신규"]:   # 판 J(결정 30) — '(M/D 신규)' 는 일차 < group_cards.new_days 그룹만(compute 04.신규)
            b = NEW_TAG.sub("", b)
        rows.append(tr(["            " + a, "            " + b, td(c(r["노출"])), td(r["클릭"]), td(f"{r['CTR']:.2f}%"), td(f"{c(r['총비용'])}원"),
                        td(f"{c(r['CPC'])}원"), td(f"{r['비중']:.1f}%"), td("—" if r["순위"] is None else f"{r['순위']:.2f}위")]))
    h = h.replace("@@04@@", "\n" + "\n".join(rows) + "\n        ", 1)

    # 06 매칭표·카드 — 판 J: 카드 집합 = compute 06.카드(밖이 된 카드는 표지째 지움 · 있어야 할 카드가 없으면 FAIL — 사람이 카드를 넣는다)
    if trim:
        h, _ = drop_cards(h, set(R["06"]["카드"]))
        miss = [g for g in R["06"]["카드"] if g not in card_groups(h)]
        if miss:
            raise ApplyError(f"06 카드가 없는 그룹 {miss} — 카드(머리 · 큰 숫자 · 서술 표지 06-card-<그룹>)를 사람이 한 장 넣은 뒤 다시(config group_cards)")
    for name, key in [("직접 등록 키워드", "직접"), ("자동매칭( - )", "자동")]:
        v = R["06"][key]
        h = once(rf"({re.escape(name)}<br>.*?</td>\s*<td class=\"num\">)[\d,]+(</td>\s*<td class=\"num\">)\d+(</td>\s*<td class=\"num\">)[\d.]+(위</td>\s*<td class=\"num\">)[\d,]+원",
                 lambda m, v=v: f"{m.group(1)}{c(v['노출'])}{m.group(2)}{v['클릭']}{m.group(3)}{v['순위']:.1f}{m.group(4)}{c(v['총비용'])}원", h, re.S)
    for g, v in R["06"]["카드"].items():
        h = once(rf'({re.escape(g)} <span style="color:var\(--mint-dark\);font-weight:700;">\({v["등록일"]} 등록, )\d+(일차\).*?font-weight:800;color:var\(--mint-dark\);">)[\d.]+위',
                 lambda m, v=v: f"{m.group(1)}{v['일차']}{m.group(2)}{v['순위']:.2f}위", h, re.S)

    # 07 정식표 — <!-- Section 7 뒤 첫 tbody(정식표 앞에 다른 table 금지). 판 H: 그 tbody = 위 표(compute 정식표 앞 k7 행) ·
    # 접힌 표 = 07 의 "나머지 N행" summary 뒤 첫 tbody("클릭 1건 검색어" 앞이어야) = 나머지 행(순서 그대로 — 이어 읽으면 정식표) · summary 숫자 = 나머지 행
    def tag(m):
        return f'<span class="tag tag-mint">{m}</span>' if m.startswith("일치") else f'<span class="tag tag-ink">{m}</span>'

    def row7(r):
        if trim:   # 판 J(결정 34·35) — 노출 쉼표 · 노출 ctr_few_07 미만은 클릭률 '적음'(강조 0)
            ctr = td("적음") if r["적음"] else td(f"{r['CTR']:.2f}%", "num ctr-high" if r["hl"] else "num")
            return tr([td(r["검색어"], "name-cell"), f'            <td>{tag(r["매칭"].replace("*동률", ""))}</td>', td(c(r["노출"])), td(r["클릭"]),
                       ctr, td(f"{c(r['CPC'])}원"), td(f"{c(r['총비용'])}원")])
        return tr([td(r["검색어"], "name-cell"), f'            <td>{tag(r["매칭"].replace("*동률", ""))}</td>', td(r["노출"]), td(r["클릭"]),
                   td(f"{r['CTR']:.2f}%", "num ctr-high" if r["hl"] else "num"), td(f"{c(r['CPC'])}원"), td(f"{c(r['총비용'])}원")])
    rows7 = R["07"]["정식표"]
    top7, rest7 = (rows7[:k7], rows7[k7:]) if k7 else (rows7, None)
    h, _ = tbody(h, "<!-- Section 7", "\n".join(row7(r) for r in top7) + "\n          ")
    if rest7 is not None:
        i7 = find1(h, "<!-- Section 7:")
        h, _ = tbody(h, '<summary class="fold-more">나머지 ', "".join(indent2(row7(r)) + "\n" for r in rest7) + "            ",
                     start=i7, stop=find1(h, "클릭 1건 검색어", i7))
        h = once_in(h, 7, SUM07, lambda m: m.group(1) + sum07(rest7) + m.group(2))

    def keep_order(new, old_names, key):  # 정렬 키 동률은 직전 순서 유지, 새 이름은 뒤
        pos = {n: i for i, n in enumerate(old_names)}
        return sorted(new, key=lambda x: key(x) + (pos.get(x["검색어"] if "검색어" in x else x["지역"], 10**6),))

    def old_list(h, anchor):
        a = find1(h, "line-height:1.9;\">", find1(h, anchor)) + len("line-height:1.9;\">")
        return [x.split("(")[0].strip() for x in re.sub(r"\s+", " ", h[a:]).split("</div>")[0].split(" · ")]

    def listblock(h, anchor, text):  # 앵커 → 첫 line-height:1.9;"> → 첫 </div>
        a = find1(h, "line-height:1.9;\">", find1(h, anchor)) + len("line-height:1.9;\">")
        b = find1(h, "</div>", a)
        return h[:a] + "\n            " + text + "\n          " + h[b:]

    L1 = keep_order(R["07"]["클릭1"], old_list(h, "클릭 1건 검색어"), lambda x: (-x["노출"],))
    h = listblock(h, "클릭 1건 검색어", " · ".join(f"{x['검색어']}({x['노출']}회/{c(x['총비용'])}원)" for x in L1))
    L0 = keep_order(R["07"]["클릭0목록"], old_list(h, "노출은 있으나 클릭 0건인"), lambda x: (-x["노출"],))
    h = listblock(h, "노출은 있으나 클릭 0건인", " · ".join(f"{x['검색어']}({x['노출']}회)" for x in L0))
    h = once_in(h, 7, r"(클릭 1건 검색어 <span[^>]*>\()\d+(개 · 펼치기\)</span>)", lambda m: f"{m.group(1)}{len(R['07']['클릭1'])}{m.group(2)}")
    h = once_in(h, 7, r"(노출은 있으나 클릭 0건인 검색어 <span[^>]*>\(노출 5회 이상 )\d+(개 · 펼치기\)</span>)", lambda m: f"{m.group(1)}{len(R['07']['클릭0목록'])}{m.group(2)}")

    # 07 경쟁사표 — 소재구·매칭 칸은 직전 행 그대로, 직전 표에 없는 신규 변형만 config competitor_defaults
    h, old = tbody(h, "경쟁사 브랜드명 검색어</div>", "@@07c@@")
    prev = {}
    for t in trs(old):
        tds = re.findall(r"<td[^>]*>.*?</td>", t, re.S)
        prev[re.sub(r"<[^>]+>", "", tds[0])] = tds[1:3]
    dflt = cfg["competitor_defaults"]
    newc = [f'<td>{dflt["district"]}</td>', f'<td>{tag(dflt["match"])}</td>']
    rows = []
    for r in R["07"]["경쟁사표"]:
        cells = prev.get(r["검색어"])
        if cells is None:
            if r["검색어"] not in R["07"]["신규변형후보"]:
                raise ApplyError(f"07 경쟁사표에 직전 행도 신규 변형 후보도 아닌 이름 {r['검색어']!r}")
            cells = newc
        rows.append(tr([td(r["검색어"], "name-cell"), "            " + cells[0], "            " + cells[1], td(r["노출"]), td(r["클릭"]), td(f"{c(r['총비용'])}원")]))
    h = h.replace("@@07c@@", "\n" + "\n".join(rows) + "\n        ", 1)
    h = once_in(h, 7, r"(<summary[^>]*>표 )\d+(행 · 펼치기</summary>)", lambda m: f"{m.group(1)}{len(R['07']['경쟁사표'])}{m.group(2)}")

    # 08
    rows = [tr([td(r["지역"], "name-cell"), td(c(r["노출"])), td(r["클릭"]), td(f"{c(r['총비용'])}원")]) for r in R["08"]["top10"]]
    h, _ = tbody(h, "<!-- Section 8", "\n".join(rows) + "\n        ")

    def short(f):  # compare.py short() 와 같은 표(report-structure.md 08번)
        return (f.replace("서울특별시 ", "").replace("경기도 ", "").replace("인천광역시 ", "인천 ").replace("광주광역시 ", "광주 ")
                .replace("전남광주통합특별시 ", "광주 ").replace("부산광역시 ", "부산 ").replace("경상북도 ", "").replace("세종특별자치시", "세종시"))
    L8 = keep_order([dict(x, 지역=short(x["지역"])) for x in R["08"]["컴팩트"]], old_list(h, "TOP 10 외"), lambda x: (-x["클릭"], -x["노출"]))
    h = listblock(h, "TOP 10 외", " · ".join(f"{x['지역']}(노출{x['노출']}·클릭{x['클릭']})" for x in L8))
    h = once(r"\(\d+개 지역·클릭 \d+건\)", f"({R['08']['컴팩트수']}개 지역·클릭 {R['08']['컴팩트클릭']}건)", h)

    if lid in NOPLACE_LAYOUTS:   # 판 I — 10 지면 구역 없음(compute "10" 은 서술 재료로만 남는다)
        return h
    # 10 표 4행 — A·B·C·D 순서(판 H 까지)
    i10 = find1(h, "<!-- Section 10")
    a = find1(h, "<tbody>", i10)
    b = find1(h, "</tbody>", a)
    it = iter([R["10"][k] for k in "ABCD"])
    blk, n = re.subn(r'(</td>\s*<td>[^<]*</td>\s*<td class="num">)[\d,]+(</td>\s*<td class="num">)[\d,]+(</td>\s*<td class="num">)[\d,]+원',
                     lambda m: (lambda v: f"{m.group(1)}{c(v[0])}{m.group(2)}{c(v[1])}{m.group(3)}{c(v[2])}원")(next(it)), h[a:b])
    if n != 4:
        raise ApplyError(f"10 표 행이 4개가 아님({n}개)")
    return h[:a] + blk + h[b:]


def main():
    ap = argparse.ArgumentParser(description="compute.json → 작업본 기계 자리 교체(5단계) + 레이아웃 판 변환(--layout)")
    ap.add_argument("--layout", action="store_true", help="옛 판(meta 없음)·사슬 위 옛 판(r2026-10-B·C·D·E·F·G·H·I·J·K)이면 레이아웃 판(config report_layout)까지 사슬 변환한 뒤 값 교체 — 이미 그 판이면 건너뜀(멱등). 5단계는 매 회차 붙인다")
    ap.add_argument("--html", default="work/index.html")
    ap.add_argument("--compute", default="work/compute.json")
    a = ap.parse_args()
    with open(a.html, encoding="utf-8", newline="") as f:
        h = f.read()
    with open(a.compute, encoding="utf-8") as f:
        R = json.load(f)
    cfg = load_config()
    try:
        new = apply(h, R, cfg, layout=a.layout)
    except (ApplyError, KeyError, StopIteration) as e:
        print(f"[FAIL] apply: {type(e).__name__}: {e} — 작업본은 바꾸지 않음({a.html})")
        return 1
    with open(a.html, "w", encoding="utf-8", newline="") as f:
        f.write(new)
    lid = LAYOUT_META.search(new).group(1)
    old = LAYOUT_META.search(h)
    nbr = len(BRANCH.findall(new))

    def steps(frm):  # 사슬로 지난 판 이름(frm 부터 lid 까지)
        out = [frm]
        for a, b, _ in STEPS:
            if out[-1] == a and out[-1] != lid:
                out.append(b)
        return " → ".join(out)
    if not old:
        conv = f" · 레이아웃 판 변환(meta 없음 → {steps(LAYOUT_B['layout_id'])}, details {len(DETAILS.findall(strip_extra(new)))} · 분기 {nbr})"
    elif old.group(1) != lid:
        conv = f" · 레이아웃 판 변환({steps(old.group(1))}, 분기 {nbr})"
    else:
        conv = f" · 레이아웃 판 {lid}(변환 건너뜀)"
    mv, ms = re.search(BAL_VALUE, new), re.search(BAL_SUB, new)
    card = (f" · 잔액 카드 {re.sub(r'<[^>]+>', '', mv.group(0))} · {re.sub(r'<[^>]+>', '', ms.group(0))}" if mv and ms else "")   # 판 F — 운영 세션이 출력에서 카드 글을 본다
    m7 = re.search(SUM07, new)
    fold7 = (f" · 07 정식표 위 {min(top_rows_07(cfg['report_layout']), len(R['07']['정식표']))}행 · "
             f"{re.sub(r'<[^>]+>', '', m7.group(0))}" if lid in FOLD07_LAYOUTS and m7 else "")   # 판 H — 운영 세션이 출력에서 접힌 행·summary 를 본다
    nopl = (f" · 구역 {len(SEC_COMMENT.findall(new))} · 캔버스 {len(re.findall(r'<canvas id=', new))}(지면 구역 없음)" if lid in NOPLACE_LAYOUTS else "")   # 판 I
    if lid in TRIM_LAYOUTS:   # 판 J — 운영 세션이 출력에서 06 카드 집합(뺀 카드)·04 신규 메모를 본다
        now = card_groups(new)
        dropped = [g for g in card_groups(h) if g not in now]
        a4, b4 = bounds(new, 4)
        n_new = len(NEW_TAG.findall(new, a4, b4))
        nopl += f" · 06 카드 {now}" + (f"(뺌 {dropped})" if dropped else "") + f" · 04 신규 메모 {n_new}"
    if lid in WEEKDAY_LAYOUTS:   # 판 K — 운영 세션이 출력에서 요일 카드 보조 줄(기간·일수)을 본다
        mw = re.search(WEEK_SUB, new)
        nopl += f" · 요일 카드 {mw.group(0)[len(mw.group(1)):-len(mw.group(2))] if mw else '없음'}"
    if lid in BUDGET_LAYOUTS:   # 판 L — 운영 세션이 출력에서 하루예산 카드 글(값 · 보조 줄 · summary · 목록 줄 수)을 본다
        mv, ms, mm = re.search(BUD_VALUE, new), re.search(BUD_SUB, new), re.search(BUD_SUM, new)
        li = new.find('data-budget="list"')
        nrow = new.count("<div><span>", li, new.find("</details>", li))
        plain = lambda m: re.sub(r"<[^>]+>", "", m.group(0))
        nopl += (f" · 하루예산 카드 {plain(mv)} · {plain(ms)} · {plain(mm)} · 목록 {nrow}줄" if mv and ms and mm else " · 하루예산 카드 없음")
    print(f"[apply] {a.html} ← {a.compute}  {R['masthead']} · {len(h):,} → {len(new):,}자" + conv + card + fold7 + nopl + (" (변경 없음)" if new == h else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
