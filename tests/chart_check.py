#!/usr/bin/env python3
"""01·06 라이브 차트 확인 — 레이아웃 판 r2026-10-F 부터 지금 판(config report_layout.layout_id — 2026-12-11 r2026-10-L)까지
(01·06 모바일 가로 막대 + 처음 최근 mobile.recent_days 일 · 펼치기 버튼 + 01 모바일 터치 날짜 + 상단 광고비 잔액 카드 ·
판 G 04 변경 기록 · 05 성별·연령대 카드 · 판 K 01 요일 카드 · 판 L 하루예산 카드 — 판마다 아래 판정 줄)의
"보이는 숫자 누락 0" 과 "누른 줄의 팝업" 을 진짜 Chart.js 로 잰다.

사용법: "$PY" tests/chart_check.py <index.html> <compute.json> [--base <직전 배포본 html>] [--out <캡처 폴더>] [--widths 390,1280]

자리(사용자 결정 2026-10-06 — 8): **precheck 밖** — 구현·검증 회차 리허설 · 첫 적용 "보류" 회차(운영 세션) · 정기점검에서 돌린다.
playwright chromium 새 임시 프로필(수집 프로필 `~/saero-fetch` 아님) · 밖 요청은 cdnjs Chart.js·datalabels 2건만 보내고(allow-list)
그 밖은 막고 센다 — 막힌 요청이 1건이라도 있으면 URL 과 함께 FAIL(새 CDN·파일 0 원칙). file:// 는 그대로.
기다림: networkidle + 1.8초(Chart.js 애니메이션 1초 — 버튼 누른 뒤·회전 복귀 뒤도 같은 1.8초). 기준값(분기 경계·인쇄 높이 상한·행 높이·최근 일수 K)은 config report_layout.mobile 에서 읽는다.

판정(하나라도 어긋나면 exit 1 · Chart.js 가 안 읽히면 `[FAIL] chart_check: Chart.js CDN 미로드 — 라이브 차트 확인 불가` exit 2 = 통과 아님):
- 모바일 폭(≤ config mobile.max_px, 기본 390 — dpr 2·모바일 UA), 판 D 접기(K = mobile.recent_days, 날짜 n > K 일 때):
  처음(접힘) 01 indexAxis 'y' · 그리는 날짜 = 최근 K(tick K · 맨 위 = 최신 · 맨 아래 = n−K 번째) · 보이는 datalabels = 2K/2K · 캔버스 밖 0 · 글자 겹침 0(padding 을 뺀
  글자 상자 교차) · padding 상자 겹침 ≤ --base 를 같은 폭에서 같은 도구로 잰 값(--base 없으면 1) · 제목 띠 침범 0(라벨 상자 y < chartArea.top) ·
  컨테이너 높이 = K×row_px+pad_px · 스크롤 박스 scrollWidth = clientWidth(뱃지 없음) · 카드 아래 버튼 하나 문구 "이전 n−K일(M/D~M/D) 펼치기"
  (labels 앞 n−K 개의 처음~끝, 요일 괄호 뺌) · aria-expanded false · 글꼴 크기·굵기·색·글꼴 = 03 접기 summary / 06 같은 꼴(라벨 K/K · padding·글자 겹침 0) /
  01 버튼 누름 → 01 전 기간(tick n · 라벨 2n/2n · 높이 n×row+pad · 맨 아래 = 첫 날짜 · 문구 그대로 · aria-expanded true) · 06 은 그대로(접힘) /
  01 다시 누름 → 처음과 같음 · 버튼 화면 위치 그대로(±1px) / 06 누름 → 06 전 기간 · 01 그대로 / 둘 다 펼침 /
  짧은 사본(apply 로 01·06 배열을 최근 K일·K+1일로 자른 판): K일이면 버튼 0·전부 · K+1일이면 "이전 1일(…)" 버튼 /
  문서 scrollWidth = 폭 / 문서의 캔버스 전부(config markers.canvases — 판 K 부터 8 · 판 I·J 7 · 판 H 까지 8) Chart.getChart 있음 / pageerror 0. n ≤ K 면 처음부터 전 기간·버튼 없음을 기대한다.
- 01 요일 카드(판 K, 2026-10-26 — config markers.weekday_card 가 있으면, 폭마다 로드 상태): Chart.getChart('weekdayChart') · 세로 막대(PC·모바일 같음) · labels 월~일 ·
  data·clicks = compute 01.요일 · 보이는 라벨 = 7 + 클릭 null 아닌 수 · 캔버스 밖 0 · 글자 겹침 0 · 01 구역 안 · 앞 형제 = 차트 카드 · 뒤 형제 = ① 박스 ·
  머리 '요일별 하루 평균' · 보조 줄 = apply.week_sub · 카드 가로 넘침 0 / 인쇄(폭마다): 요일 캔버스 비트맵과 같은 크기 이미지가 PDF 에 한 번 · 보이는 비율 1(안 잘림) /
  `--base` 판 J · 작업본 판 K(판 K 전환)면 PC "섹션 1·6 높이" = 06 같음 · 01 = 기준 + 요일 카드 높이 + 위 여백(±1) · "PC PDF = 기준" 은 새 판의 요일 이미지 하나를 빼고 대조.
- PC 폭(기본 1280): 01·06 indexAxis 'x' · tick n · 보이는 datalabels(01 2n · 06 0) · chartArea·첫 화면 일수·섹션 1·6 높이·뱃지 = --base 측정값
  (섹션 1·6 높이 — 판 I 전환은 01 같거나 줄어듦 · 판 J 전환(--base 판 I · 작업본 판 J, 2026-10-23 오후)은 01·06 둘 다 같거나 줄어듦만 — 01 머리 줄·② 각주 줄임 · 06 카드 규칙 밖 카드 빠짐)
  (첫 화면은 새 판·기준 둘 다 01·06 박스를 맨 왼쪽으로 되돌려 잰다 — 판 C 이후 기준은 로드 때 최신 쪽이라) ·
  S(스크롤 시작 최신 쪽): 01·06 박스 scrollLeft = scrollWidth − clientWidth · 래퍼 .at-end 있음·.at-start 없음 · 첫 화면 끝 날짜 = 최신 · 펼치기 버튼 0.
- 회전(모바일 폭 → 01 펼침 → 가로 844 → 모바일): 844 에서 01 'x'·tick n·scrollWidth = compute minwidth·뱃지·scrollLeft 끝 · 06 'x'·tick n · 버튼 0 /
  복귀에서 처음(접힘)과 같음('y'·그리는 날짜 K·높이 K×row+pad·라벨 2K · 버튼 문구·aria-expanded false) · .scroll-fade 래퍼가 남아 있으면 at-start·at-end 둘 다(페이드 0) ·
  뱃지 0 · pageerror 0.
- 터치(판 E, 2026-10-08): 모바일 폭 새 컨텍스트에서 01 처음(접힘 — 줄 K)·펼침(줄 n) 각각, 그리는 날짜 줄마다 chartArea 왼쪽 8%·가운데·오른쪽 8% 를
  touchscreen.tap 으로 진짜 눌러 툴팁 제목 = 그 줄 날짜(맞음 3×줄 수 / 3×줄 수) · pageerror 0. 판 D 배포본은 여기서 FAIL(가로 위치로 날짜를 고름).
- 인쇄 = page.pdf 실물(A4 · 여백 0.4in): 모바일 컨텍스트(처음 = 접힘)에서 `__ev` 훅(add_init_script — DOMContentLoaded 에 걸어 페이지 리스너 뒤에 돈다)으로
  beforeprint 때 01·06 이 전 기간(날짜 n)·컨테이너 높이 = min(n×row+pad, print_max_height_px) · indexAxis 'y' 유지 · afterprint 뒤 접힘(날짜 K·높이 K×row+pad)·indexAxis 복구,
  pypdf 로 01·06 이 PDF 에 한 쪽 안·날짜 n 개 전부(누락 0) —
  둘 중 하나: **벡터**(beforeprint 에 다시 그린 캔버스는 그리기 명령 그대로 실려 글자가 PDF 텍스트 — layout 추출 한 줄이 '날짜 노출 비용원'·'날짜 순위' 인 행이
  한 쪽에만 n 개 전부, 위에서 아래로 최신 → 오래된) 또는 **비트맵**(beforeprint 때 캔버스 비트맵 크기와 같은 이미지가 정확히 한 번·쪽 안·클립 없이·그려진 픽셀 > 0) /
  PC 컨텍스트 PDF 는 --base 와 같은 이미지 구성(큰 이미지 크기·배치 수·보이는 비율 같음 — 폭 3,280 캔버스가 종이 폭에 잘린 일수 그대로. 어느 날짜 구간이 찍히는지는
  대조하지 않는다 — 판 C 는 화면 스크롤 자리(S, 최신 쪽)를 따른다).
- 상단(판 F, 2026-10-09): 폭마다 광고비 잔액 카드 하나가 .kpi-row 마지막 자식 · 좌우 = .kpi-row(한 줄 전체) · 카드 넷 아래 · 카드 넷은 PC 한 줄 / 모바일(≤ max_px) 2·2 ·
  값·보조 줄 글자 넘침 0 · 값 글자 크기 = 카드 넷 · 값·보조 줄 글자 = compute.json "잔액"(apply 와 같은 꼴).
  (판 L, 2026-10-27 — config markers.budget_card 가 있으면) `.kpi-wide` 둘 = 잔액 카드 다섯째 · 하루예산 카드 여섯째(.kpi-row 마지막 자식 · 잔액 카드 아래 · 한 줄 전체) /
  하루예산 카드(폭마다): 처음 닫힘 · 값·보조 줄·summary·목록 글 = apply.budget_texts(compute "예산") · summary 글꼴 = 03 접기 summary · 글자 넘침 0 → summary 를 진짜 눌러 펼침:
  목록 보임 · 줄 수 = compute · 줄마다 시각·설정 값 · 줄 넘침 0 · 두 칸 겹침 0(좁으면 줄바꿈) · 문서 가로 넘침 0 → 다시 눌러 닫힘(처음과 같음) /
  인쇄(폭마다): beforeprint 때 하루예산 접기 열림 · afterprint 뒤 닫힘 · PDF 한 쪽에 카드 머리·summary·목록 줄 시각 전부(안 잘림 — pypdf 쪽별 글자).
  (2026-12-11 개선 U1 "아는 데까지") compute 멈춤 "빈날" 이 있으면 화면 값 `M/D까지 최근 7일` · 보조 줄 `M/D까지 멈춤` · summary `(M/D까지) · M/D 멈춤은 확인 못 함` 이 끝 · 빈날 그대로인지 따로 본다.
- --out 이 있으면 모바일·PC 폭의 섹션 1·6 PNG(로드 상태 — 모바일은 접힘 `<폭>_sec1.png` + 둘 다 펼침 `<폭>_open_sec1.png`)와 PDF 를 저장하고,
  --base 도 있으면 기준 캡처 `base_<폭>_sec1.png` 와 전후 비교 페이지 `<out>/compare.html`(옛 판 · 새 판 처음 · 새 판 펼침 나란히, 그림 내장 한 파일 ·
  높이 표 · 판 F 부터 맨 앞에 상단 카드 영역 `base_<폭>_top.png`·`<폭>_top.png` 옛/새 나란히 — 판 L 부터 마스트헤드 ~ 01 머리 · 새 판 하루예산 접기 펼침 `<폭>_open_top.png` 셋째)을 쓴다 — 첫 적용 보류 회차에 사용자에게 보이는 비교 페이지(2026-10-07 — 이전 회차 생성기 mk_compare.py 는 작업 clone 과 함께 지워짐).

검사로 못 지키는 것 — **사용자 시크릿 창(실기기) 몫**: 실기기 폰트 폭(iOS Safari·삼성 인터넷 — 라벨 겹침이 달라질 수 있음) · 회전 체감·첫 페인트 깜빡임 ·
iOS 공유→PDF·실제 인쇄 대화상자(beforeprint 가 오는지) · PWA 설치본의 service-worker 캐시(network-first — 온라인이면 첫 열기에 새 판).
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
from reportlib import load_config  # noqa: E402

for _s in (sys.stdout, sys.stderr):  # Windows 콘솔·Code 탭 파이프(cp949)에서 한글·기호(—) — 다른 시험과 같은 방식
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass

CDN_ALLOW = (  # 배포본 head 의 외부 스크립트 둘 — 이 밖의 밖 요청은 막고 센다
    "https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/chartjs-plugin-datalabels/2.2.0/chartjs-plugin-datalabels.min.js",
)
SETTLE = 1800
PDF_MARGIN = {"top": "0.4in", "right": "0.4in", "bottom": "0.4in", "left": "0.4in"}

# 차트 하나 — tick·datalabels(chartjs-plugin-datalabels 2.2.0 의 chart.$datalabels._labels: $layout._visible · _box._rect · _model.padding)·상자·스크롤 박스
INFO = """(id) => {
  const c = Chart.getChart(id); if (!c) return {err: 'Chart.getChart(' + id + ') 없음'};
  const canvas = c.canvas, cont = canvas.parentElement, box = canvas.closest('.scroll-x');
  const horiz = c.options.indexAxis === 'y';
  const cat = horiz ? c.scales.y : c.scales.x;
  const n = c.data.labels.length;
  const r1 = (v) => Math.round(v * 10) / 10;
  let topLabel = null, bottomLabel = null;
  if (horiz && cat.ticks.length) { let best = null, low = null; cat.ticks.forEach((t, i) => { const px = cat.getPixelForTick(i); if (best === null || px < best.px) best = {px, v: t.value};
    if (low === null || px > low.px) low = {px, v: t.value}; }); topLabel = c.data.labels[best.v]; bottomLabel = c.data.labels[low.v]; }
  const fs = (e) => { const s = getComputedStyle(e); return [s.fontSize, s.fontWeight, s.color, s.fontFamily]; };
  const card = canvas.closest('.card'), bts = card ? card.querySelectorAll('.chart-fold') : [];
  const btn = bts.length ? {count: bts.length, text: bts[0].textContent, expanded: bts[0].getAttribute('aria-expanded'), font: fs(bts[0]),
                            top: r1(bts[0].getBoundingClientRect().top), h: r1(bts[0].getBoundingClientRect().height)} : null;
  let first = null;
  if (!horiz && box) {
    const a = box.scrollLeft, b = a + box.clientWidth, idx = [];
    for (let i = 0; i < n; i++) { const p = cat.getPixelForValue(i); if (p >= a && p <= b) idx.push(i); }
    first = {days: idx.length, from: c.data.labels[idx[0]], to: c.data.labels[idx[idx.length - 1]]};
  }
  const L = (c.$datalabels && c.$datalabels._labels) || [];
  const V = L.filter(l => l.$layout && l.$layout._visible);
  const B = V.map(l => { const r = l.$layout._box._rect; const p = (l._model && l._model.padding) || {top: 0, right: 0, bottom: 0, left: 0}; const cx = l.$context;
    return {x: r.x, y: r.y, w: r.w, h: r.h, gx: r.x + p.left, gy: r.y + p.top, gw: r.w - p.left - p.right, gh: r.h - p.top - p.bottom,
            v: cx.dataset.data[cx.dataIndex], d: c.data.labels[cx.dataIndex], ds: cx.datasetIndex}; });
  const inter = (a, b, k) => { const ox = Math.min(a[k + 'x'] + a[k + 'w'], b[k + 'x'] + b[k + 'w']) - Math.max(a[k + 'x'], b[k + 'x']);
                               const oy = Math.min(a[k + 'y'] + a[k + 'h'], b[k + 'y'] + b[k + 'h']) - Math.max(a[k + 'y'], b[k + 'y']); return ox > 0 && oy > 0; };
  const pad = [], glyph = [];
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
    const a = B[i], b = B[j], tag = a.d + ' ' + a.v + ' × ' + b.d + ' ' + b.v;
    if (inter(a, b, '')) pad.push(tag); if (inter(a, b, 'g')) glyph.push(tag);
  }
  const ca = c.chartArea;
  const wrap = box && box.parentNode && box.parentNode.classList && box.parentNode.classList.contains('scroll-fade') ? box.parentNode : null;
  const prev = (wrap || box) ? (wrap || box).previousElementSibling : null;
  return {indexAxis: c.options.indexAxis || 'x', n, ticks: cat.ticks.length, topLabel, bottomLabel, lab0: c.data.labels[0], labN: c.data.labels[n - 1], btn, first,
          dl: V.length + '/' + L.length, dlVisible: V.length, padOverlap: pad.length, padPairs: pad.slice(0, 4), glyphOverlap: glyph.length, glyphPairs: glyph.slice(0, 4),
          outside: B.filter(b => b.x < 0 || b.y < 0 || b.x + b.w > c.width || b.y + b.h > c.height).length,
          titleInvade: B.filter(b => b.y < ca.top).length,
          chartArea: [r1(ca.left), r1(ca.top), r1(ca.right), r1(ca.bottom)], w: c.width, h: c.height, bitmap: [canvas.width, canvas.height],
          contH: r1(cont.getBoundingClientRect().height), contMinW: cont.style.minWidth,
          box: box ? {cw: box.clientWidth, sw: box.scrollWidth, sl: box.scrollLeft} : null,
          hint: !!(prev && prev.classList && prev.classList.contains('scroll-hint')), fade: !!wrap,
          atEnd: !!(wrap && wrap.classList.contains('at-end')), atStart: !!(wrap && wrap.classList.contains('at-start'))};
}"""

PAGE = """() => {
  const secs = {};
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT); let cm;
  while ((cm = tw.nextNode())) { const m = cm.nodeValue.trim().match(/^Section (\\d+):/); if (!m) continue;
    let e = cm.nextSibling; while (e && e.nodeType !== 1) e = e.nextSibling; if (!e) continue;
    const r = e.getBoundingClientRect(); secs[m[1]] = {x: r.left + window.scrollX, y: r.top + window.scrollY, w: r.width, h: Math.round(r.height)}; }
  const cv = [...document.querySelectorAll('canvas')];
  const s3 = document.querySelector('summary.fold-more:not([data-budget])'), st = s3 ? getComputedStyle(s3) : null;   // 하루예산 카드(판 L) 밖 첫 접기 summary = 03 "이전 N일" — 펼치기 버튼 글꼴 기준
  return {canvases: cv.length, charts: cv.filter(c => Chart.getChart(c)).length, missing: cv.filter(c => !Chart.getChart(c)).map(c => c.id),
          docSW: document.documentElement.scrollWidth, docSH: document.documentElement.scrollHeight, secs, scrollY: window.scrollY,
          foldBtns: document.querySelectorAll('.chart-fold').length, sum3: st ? [st.fontSize, st.fontWeight, st.color, st.fontFamily] : null,
          cvs: cv.map(c => [c.id, c.width, c.height])};   // 판 I 전환 판정(placementChart 유무·비트맵 크기) — 2026-10-23
}"""

# 인쇄 훅 — DOMContentLoaded 에 걸어 페이지의 beforeprint/afterprint 리스너(차트 스크립트 끝 분기 도우미 · 안내 스크립트)보다 뒤에 돈다
EV_HOOK = """window.__ev = {beforeprint: [], afterprint: [], mq: []};
document.addEventListener('DOMContentLoaded', function(){
  function snap(k){ var o = {k: k, docW: document.documentElement.clientWidth};
    ['dailyChart', 'rankChart'].forEach(function(id){ var cv = document.getElementById(id); var c = (window.Chart && cv) ? Chart.getChart(cv) : null; var b = cv ? cv.parentElement : null;
      o[id] = {idx: c ? (c.options.indexAxis || 'x') : null, h: b ? Math.round(b.getBoundingClientRect().height * 10) / 10 : null, styleH: b ? b.style.height : null,
               bitmap: cv ? [cv.width, cv.height] : null, n: c ? c.data.labels.length : null}; });
    var bd = document.querySelector('[data-budget="fold"]'); o.budgetOpen = bd ? bd.open : null;   // 판 L 하루예산 접기(인쇄 때 접기 스크립트가 연다)
    return o; }
  window.addEventListener('beforeprint', function(){ window.__ev.beforeprint.push(snap('beforeprint')); });
  window.addEventListener('afterprint', function(){ window.__ev.afterprint.push(snap('afterprint')); });
  if (window.matchMedia) { var mq = window.matchMedia('(max-width: @@MAX@@px)');
    var f = function(e){ var o = snap('mq'); o.matches = e.matches; window.__ev.mq.push(o); };
    if (mq.addEventListener) mq.addEventListener('change', f); else mq.addListener(f); }
});"""

# 판 E 터치 — 01 이 그리는 날짜 줄마다 세로 위치(카테고리 축 픽셀)와 가로 세 자리(chartArea 왼쪽 8% · 가운데 · 오른쪽 8%), 캔버스 문서 위치
TOUCH = """(id) => {
  const c = Chart.getChart(id); if (!c) return null;
  const ca = c.chartArea, s = c.options.indexAxis === 'y' ? c.scales.y : c.scales.x, r = c.canvas.getBoundingClientRect(), w = ca.right - ca.left;
  return {labels: c.data.labels.slice(), top: r.top + window.scrollY, left: r.left + window.scrollX,
          xs: [ca.left + w * 0.08, ca.left + w / 2, ca.right - w * 0.08], ys: c.data.labels.map((_, i) => s.getPixelForValue(i))};
}"""
TIP = "(id) => { const c = Chart.getChart(id), t = c && c.tooltip; return (t && t.getActiveElements().length) ? (t.title || []).join('') : null; }"

# 판 F 상단 카드 — .kpi-row 와 자식(카드 넷 · 잔액 카드 .kpi-wide)의 문서 좌표, 잔액 카드 글자·글자 넘침·값 글자 크기(카드 넷 값과 같은 모양인지)
# 글자 넘침 = 값·보조 줄의 scrollWidth − clientWidth(카드 자체 scrollWidth 는 .kpi::after 장식 원이 −20px 밖이라 카드 넷과 같이 +20 — overflow:hidden 으로 잘린다, 2026-10-09 실측)
TOPJS = """() => {
  const row = document.querySelector('.kpi-row'); if (!row) return {err: '.kpi-row 없음'};
  const R = (e) => { const b = e.getBoundingClientRect(); return {x: b.left + window.scrollX, y: b.top + window.scrollY, w: b.width, h: b.height, r: b.right + window.scrollX, b: b.bottom + window.scrollY}; };
  const bv0 = document.querySelector('[data-balance="value"]'), bd = document.querySelector('[data-budget="card"]');   // 판 L — .kpi-wide 둘(잔액 · 하루예산)
  const kids = [...row.children], wides = [...document.querySelectorAll('.kpi-wide')], w = bv0 ? bv0.closest('.kpi-wide') : null;
  const val = w ? w.querySelector('[data-balance="value"]') : null, sub = w ? w.querySelector('[data-balance="sub"]') : null;
  const v4 = row.querySelector('.kpi:not(.kpi-wide) .value');
  const s1 = (() => { const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT); let c;
    while ((c = tw.nextNode())) { if (c.nodeValue.trim().startsWith('Section 1:')) { let e = c.nextSibling; while (e && e.nodeType !== 1) e = e.nextSibling; return e; } } return null; })();
  const h1 = s1 ? s1.querySelector('.section-head') : null;
  return {row: R(row), n: kids.length, cards: kids.filter(e => !e.classList.contains('kpi-wide')).map(R), wideCount: wides.length, wide: w ? R(w) : null,
          wideLast: !!(w && kids[kids.length - 1] === w), widePos: w ? kids.indexOf(w) : -1, value: val ? val.textContent : null, sub: sub ? sub.textContent : null,
          bud: bd ? {r: R(bd), pos: kids.indexOf(bd), last: kids[kids.length - 1] === bd} : null, head1: h1 ? R(h1) : null,
          over: (val && sub) ? [val.scrollWidth - val.clientWidth, sub.scrollWidth - sub.clientWidth] : null,
          font: [val ? getComputedStyle(val).fontSize : null, v4 ? getComputedStyle(v4).fontSize : null]};
}"""


def top_want(R):
    """compute.json "잔액" → 카드에 보일 글자(값 textContent · 보조 줄) — apply.balance_values 와 같은 꼴(이 도구는 화면 대조)."""
    b = R.get("잔액")
    if not isinstance(b, dict):
        return None, None
    if b.get("상태") == "ok":
        return f"{b['원']:,}원", f"{b['기준']} 기준" + ("" if b.get("일분") is None else f" · 약 {b['일분']:,}일분")
    return "확인 못 함", f"{b['기준']} 조회 실패"


def top_ok(t, w, maxpx, R, nbud=0):
    """판 F 상단 — 잔액 카드 하나 · .kpi-row 마지막 자식 · 좌우 = .kpi-row(한 줄 전체) · 카드 넷 아래 · 카드 넷 = PC 한 줄 / 모바일 2·2 · 글자 넘침 0 · 값 글자 크기 = 카드 넷 · 글자 = compute "잔액".
    nbud(판 L — config markers.budget_card) 면 `.kpi-wide` 둘: 잔액 카드 = 다섯째 · 하루예산 카드 = 여섯째(마지막 자식) · 잔액 카드 아래 · 좌우 = .kpi-row."""
    if "err" in t:
        return False, t["err"]
    rows = sorted({round(c["y"]) for c in t["cards"]})
    want_rows = 2 if w <= maxpx else 1
    wd = t["wide"]
    v, sv = top_want(R)
    bd = t.get("bud")
    if nbud:
        pos_ok = (t["wideCount"] == 2 and t["widePos"] == 4 and bd is not None and bd["pos"] == 5 and bd["last"] and wd is not None
                  and bd["r"]["y"] >= wd["b"] and abs(bd["r"]["x"] - t["row"]["x"]) <= 1 and abs(bd["r"]["r"] - t["row"]["r"]) <= 1)
    else:
        pos_ok = t["wideCount"] == 1 and t["wideLast"] and bd is None
    ok = (pos_ok and len(t["cards"]) == 4 and len(rows) == want_rows and wd is not None
          and abs(wd["x"] - t["row"]["x"]) <= 1 and abs(wd["r"] - t["row"]["r"]) <= 1 and wd["y"] >= max(c["b"] for c in t["cards"])
          and t["over"] is not None and max(t["over"]) <= 0 and t["font"][0] == t["font"][1] and t["value"] == v and t["sub"] == sv)
    det = (f"한 줄 전체 카드 {t['wideCount']}개(기대 {2 if nbud else 1}) · 잔액 카드 자리 {t['widePos']} · 마지막 자식 {t['wideLast']} · "
           + (f"하루예산 카드 자리 {bd['pos']} · 마지막 {bd['last']} · 위 {bd['r']['y']:.1f} ≥ 잔액 아래 {wd['b'] if wd else '?'} · " if bd else ("하루예산 카드 없음 · " if nbud else ""))
           + f"카드 넷 {len(t['cards'])}개 {len(rows)}줄(기대 {want_rows}) · "
           + (f"카드 x {wd['x']:.1f}~{wd['r']:.1f} = 줄 {t['row']['x']:.1f}~{t['row']['r']:.1f} · 위 {wd['y']:.1f} ≥ 넷 아래 {max(c['b'] for c in t['cards']):.1f} · 높이 {wd['h']:.1f} · "
              f"글자 넘침(값·보조 줄 px) {t['over']} · 값 글자 {t['font'][0]}(넷 {t['font'][1]}) · 글자 {t['value']!r} / {t['sub']!r}(기대 {v!r} / {sv!r})" if wd else "잔액 카드 없음"))
    return ok, det


# 판 L(2026-10-27) 하루예산 카드 — 접기 열림·글(값·보조 줄·summary·목록 줄)·글자 넘침·목록 줄 두 칸 겹침·summary 글꼴(= 03 접기 summary)·자리(.kpi-row 마지막 자식 · 한 줄 전체)
BUDJS = """() => {
  const c = document.querySelector('[data-budget="card"]'); if (!c) return {err: '하루예산 카드(data-budget="card") 없음'};
  const R = (e) => { const b = e.getBoundingClientRect(); return {x: b.left + window.scrollX, y: b.top + window.scrollY, w: b.width, h: b.height, r: b.right + window.scrollX, b: b.bottom + window.scrollY}; };
  const d = c.querySelector('details'), s = c.querySelector('summary'), list = c.querySelector('[data-budget="list"]');
  const v = c.querySelector('[data-budget="value"]'), sb = c.querySelector('[data-budget="sub"]'), row = c.parentElement;
  const s3 = document.querySelector('summary.fold-more:not([data-budget])'), f = (e) => { const x = getComputedStyle(e); return [x.fontSize, x.fontWeight, x.color, x.fontFamily]; };
  const rows = [...list.children].map(e => ({t: [...e.children].map(x => x.textContent), r: R(e), over: e.scrollWidth - e.clientWidth, kids: [...e.children].map(R)}));
  // 보임 = checkVisibility(닫힌 details 안은 content-visibility:hidden — 크기는 남아 getClientRects 로는 못 가름, 2026-10-27 실측)
  const shown = typeof list.checkVisibility === 'function' ? list.checkVisibility() : list.offsetHeight > 0;
  return {open: d.open, summary: s.textContent, value: v.textContent, sub: sb.textContent, rows, listShown: shown,
          over: [v.scrollWidth - v.clientWidth, sb.scrollWidth - sb.clientWidth, s.scrollWidth - s.clientWidth, list.scrollWidth - list.clientWidth],
          font: f(s), font3: s3 ? f(s3) : null, card: R(c), rowR: R(row), last: row.lastElementChild === c, docSW: document.documentElement.scrollWidth};
}"""


def bud_ok(b, w, R, open_):
    """판 L 하루예산 카드 — 열림 = open_ · 글 = apply.budget_texts(compute "예산") · 목록 줄 수·글 · 보임(open_ 이고 줄이 있으면) · 글자 넘침 0 · 줄 두 칸 겹침 0 · summary 글꼴 = 03 · 자리 · 문서 넘침 0."""
    import apply as A
    if "err" in b:
        return False, b["err"]
    val, sub, summ, rows = A.budget_texts(R["예산"])
    plain = lambda x: re.sub(r"<[^>]+>", "", x)
    S = R["예산"].get("멈춤") or {}
    if S.get("상태") == "ok" and S.get("빈날"):   # (2026-12-11 개선 U1 아는 데까지) 화면 글에 아는 끝 · 빈 날이 그대로 보이나(apply 글 대조와 따로 — 날짜만)
        known = (f"{S['끝']}까지 최근 7일" in b["value"] and (S.get("파워링크") is None or f"{S['끝']}까지 멈춤" in b["sub"])
                 and f"({S['끝']}까지) · {S['빈날']} 멈춤은 확인 못 함" in b["summary"])
        if not known:
            return False, f"아는 데까지 꼴(끝 {S['끝']} · 빈 날 {S['빈날']})이 화면 글에 없음 — 값 {b['value']!r} · 보조 줄 {b['sub']!r} · summary {b['summary']!r}"
    got_rows = [r["t"] for r in b["rows"]]
    shown_ok = (b["listShown"] == (open_ and bool(rows))) if open_ else not b["listShown"]
    pair = all(len(r["kids"]) == 2 and (r["kids"][1]["x"] >= r["kids"][0]["r"] - 0.5 or r["kids"][1]["y"] >= r["kids"][0]["b"] - 0.5) for r in b["rows"]) if open_ else True
    row_over = max([r["over"] for r in b["rows"]] or [0]) if open_ else 0
    ok = (b["open"] == open_ and b["value"] == plain(val) and b["sub"] == sub and b["summary"] == summ and got_rows == [list(r) for r in rows] and shown_ok and pair
          and max(b["over"]) <= 0 and row_over <= 0 and b["font"] == b["font3"] and b["last"] and abs(b["card"]["x"] - b["rowR"]["x"]) <= 1 and abs(b["card"]["r"] - b["rowR"]["r"]) <= 1
          and b["docSW"] <= w)
    det = (f"{'펼침' if open_ else '처음(닫힘)'} 열림 {b['open']} · 값 {b['value']!r} · 보조 줄 {b['sub']!r} · summary {b['summary']!r}(기대 {summ!r}) · 목록 {len(got_rows)}줄(기대 {len(rows)}) "
           f"보임 {b['listShown']} · 글자 넘침 {b['over']} · 줄 넘침 {row_over} · 두 칸 겹침 0 {pair} · summary 글꼴 {'= 03' if b['font'] == b['font3'] else str(b['font']) + ' ≠ 03 ' + str(b['font3'])} · "
           f"마지막 자식 {b['last']} · 카드 높이 {round(b['card']['h'], 1)} · 문서 폭 {b['docSW']}(≤ {w})")
    if got_rows != [list(r) for r in rows]:
        det += f" · 첫 다름 화면 {next((a for a, c in zip(got_rows, rows) if a != list(c)), None)} · 기대 {next((list(c) for a, c in zip(got_rows, rows) if a != list(c)), None)}"
    return ok, det


def pdf_budget_ok(path, R):
    """판 L 인쇄 — 하루예산 카드 머리·summary·목록 줄 시각 전부가 PDF 한 쪽에 있는가(pypdf 쪽별 글자 — 띄어쓰기 뺀 대조). (통과, 설명)"""
    import apply as A
    from pypdf import PdfReader
    _, _, summ, rows = A.budget_texts(R["예산"])
    sq = lambda x: re.sub(r"\s+", "", x)
    pages = [sq(pg.extract_text() or "") for pg in PdfReader(path).pages]
    want = [sq("하루예산 · 예산 도달 멈춤"), sq(summ)] + [sq(a) for a, _ in rows]
    hit = [i + 1 for i, t in enumerate(pages) if want[0] in t]
    page = pages[hit[0] - 1] if len(hit) == 1 else ""
    miss = [x for x in want if x not in page]
    return len(hit) == 1 and not miss, f"카드 머리 쪽 {hit} · 그 쪽에 없는 글 {miss[:3]}{'…' if len(miss) > 3 else ''}(찾은 글 {len(want) - len(miss)}/{len(want)} — 머리 · summary · 목록 줄 {len(rows)})"


# 판 G(2026-10-12) — 04 계정 변경 기록 · 05 성별·연령대 카드: 하나씩 · 제 구역 안 · 카드 자체 가로 넘침 0(넓은 표는 안쪽 .wide-table 이 스크롤) · 문서 가로 넘침 0
EXTRAJS = """() => {
  const sec = (n) => { const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT); let c;
    while ((c = tw.nextNode())) { if (c.nodeValue.trim().startsWith('Section ' + n + ':')) { let e = c.nextSibling; while (e && e.nodeType !== 1) e = e.nextSibling; return e; } } return null; };
  const out = {};
  for (const [k, n] of [['history', 4], ['gender-age', 5]]) {
    const cards = [...document.querySelectorAll('[data-extra="' + k + '"]')], s = sec(n), c = cards[0];
    out[k] = {count: cards.length, inSec: !!(c && s && s.contains(c)), over: c ? c.scrollWidth - c.clientWidth : null,
              head: c ? (c.querySelector('.sub-head') || {}).textContent : null, tables: c ? c.querySelectorAll('table').length : 0};
  }
  out.docSW = document.documentElement.scrollWidth;
  return out;
}"""


def extra_ok(x, w, R):
    """판 G 카드 둘 — 각 하나 · 제 구역 안 · 카드 넘침 0 · 문서 넘침 0 · 머리 글 = compute(변경 기록 기간 · 확인 못 함)."""
    if not R.get("변경기록") and not R.get("성별연령"):
        return x["history"]["count"] == 0 and x["gender-age"]["count"] == 0, "판 G 아님(compute 에 추가 키 없음) — 카드 0 이어야"
    H = R.get("변경기록") or {}
    want_h = (f"({H['기간']} 기록" if H.get("상태") == "ok" else "(확인 못 함)")
    ok = (all(x[k]["count"] == 1 and x[k]["inSec"] and x[k]["over"] is not None and x[k]["over"] <= 0 for k in ("history", "gender-age"))
          and x["docSW"] <= w and want_h in (x["history"]["head"] or ""))
    det = " · ".join(f"{k} {x[k]['count']}개 구역 안 {x[k]['inSec']} 넘침 {x[k]['over']} 표 {x[k]['tables']}" for k in ("history", "gender-age")) + \
        f" · 문서 폭 {x['docSW']}(≤ {w}) · 변경 기록 머리 {x['history']['head']!r}(기대 {want_h!r} 포함)"
    return ok, det


# 판 K(2026-10-26) 01 요일 카드 — 자리(01 구역 안 · 앞 형제 = dailyChart 카드 · 뒤 형제 = ① 박스) · 글(머리·보조 줄) · 차트 배열(data · clicks) · 카드 가로 넘침 · 카드 높이(전환 대조)
WEEKJS = """() => {
  const cv = document.getElementById('weekdayChart'); if (!cv) return {err: 'weekdayChart 캔버스 없음'};
  const c = window.Chart ? Chart.getChart(cv) : null, card = cv.closest('.card');
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT); let cm, s1 = null;
  while ((cm = tw.nextNode())) { if (cm.nodeValue.trim().startsWith('Section 1:')) { let e = cm.nextSibling; while (e && e.nodeType !== 1) e = e.nextSibling; s1 = e; break; } }
  const prev = card ? card.previousElementSibling : null, next = card ? card.nextElementSibling : null, ds = c ? c.data.datasets[0] : null;
  return {chart: !!c, indexAxis: c ? (c.options.indexAxis || 'x') : null, labels: c ? c.data.labels : null, data: ds ? ds.data : null, clicks: ds ? ds.clicks : null,
          inSec1: !!(s1 && card && s1.contains(card)), prevChart: !!(prev && prev.querySelector('#dailyChart')), nextBox: !!(next && next.textContent.indexOf('① 일별 지표') !== -1),
          head: card ? (card.querySelector('.sub-head') || {}).textContent : null, sub: card ? (card.querySelector('[data-weekday="sub"]') || {}).textContent : null,
          over: card ? card.scrollWidth - card.clientWidth : null, h: card ? card.getBoundingClientRect().height : null, mt: card ? parseFloat(getComputedStyle(card).marginTop) : null};
}"""


def week_ok(wk, inf, R):
    """판 K 요일 카드 — 그려짐(Chart.getChart · 세로 막대 · labels 월~일) · data·clicks = compute 01.요일 · 보이는 라벨 = 7(노출) + 클릭 null 아닌 수 · 캔버스 밖 0 ·
    글자 겹침 0 · 자리(01 구역 안 · 차트 카드 바로 뒤 · ① 박스 바로 앞) · 머리 '요일별 하루 평균' · 보조 줄 = apply.week_sub(승인 꼴) · 카드 가로 넘침 0."""
    import apply as A
    if "err" in wk or "err" in inf:
        return False, wk.get("err") or inf.get("err")
    W = R["01"]["요일"]
    want_dl = 7 + sum(x is not None for x in W["클릭"])
    ok = (wk["chart"] and wk["indexAxis"] == "x" and wk["labels"] == list("월화수목금토일") and wk["data"] == W["노출"] and wk["clicks"] == W["클릭"]
          and inf["dlVisible"] == want_dl and inf["outside"] == 0 and inf["glyphOverlap"] == 0 and wk["inSec1"] and wk["prevChart"] and wk["nextBox"]
          and wk["head"] == "요일별 하루 평균" and wk["sub"] == A.week_sub(W) and wk["over"] is not None and wk["over"] <= 0)
    det = (f"Chart.getChart {wk['chart']} · indexAxis {wk['indexAxis']} · labels {''.join(wk['labels'] or [])} · data {wk['data']} · clicks {wk['clicks']}(compute {W['노출']} · {W['클릭']}) · "
           f"라벨 {inf['dl']}(기대 보임 {want_dl}) · 밖 {inf['outside']} · 글자 겹침 {inf['glyphOverlap']} {inf['glyphPairs'] if inf['glyphOverlap'] else ''}· "
           f"자리 01 안 {wk['inSec1']} · 앞 = 차트 카드 {wk['prevChart']} · 뒤 = ① 박스 {wk['nextBox']} · 머리 {wk['head']!r} · 보조 줄 {wk['sub']!r} · 카드 넘침 {wk['over']} · 높이 {round(wk['h'] or 0, 1)}")
    return ok, det


def shot_top(pg, out, tag):
    """상단(마스트헤드 ~ 01 머리 줄 아래 12px — 판 L 2026-10-27 부터, 머리 줄을 못 찾으면 .kpi-row 아래 12px) 캡처 — 전후 비교 페이지 재료(옛 판은 잔액 카드까지, 새 판은 하루예산 카드까지).
    문서 높이보다 길면 뷰포트를 잠시 늘려(폭 그대로) 찍고 되돌린다(shot 과 같은 방식 — full_page 캡처 안 씀)."""
    if not out:
        return
    t = pg.evaluate(TOPJS)
    if "err" in t:
        return
    bottom = int((t.get("head1") or t["row"])["b"]) + 12
    vp = pg.viewport_size
    if bottom > vp["height"]:
        pg.set_viewport_size({"width": vp["width"], "height": bottom})
    pg.evaluate("window.scrollTo(0, 0)")
    pg.wait_for_timeout(300)
    try:
        pg.screenshot(path=os.path.join(out, f"{tag}_top.png"), clip={"x": 0, "y": 0, "width": vp["width"], "height": bottom})
    finally:
        if bottom > vp["height"]:
            pg.set_viewport_size(vp)
            pg.wait_for_timeout(300)


class Run:
    def __init__(self):
        self.n_pass, self.fails, self.blocked, self.allowed, self.errors = 0, [], [], set(), []

    def check(self, name, ok, detail):
        print(f"[{'PASS' if ok else 'FAIL'}] {name} — {detail}")
        if ok:
            self.n_pass += 1
        else:
            self.fails.append(name)

    def route(self, route):
        u = route.request.url
        if u.startswith(("file:", "data:", "blob:", "about:")):
            route.continue_()
        elif u in CDN_ALLOW:
            self.allowed.add(u)
            route.continue_()
        else:
            self.blocked.append(u)
            route.abort()


def url_of(path):
    return "file:///" + os.path.abspath(path).replace("\\", "/")


def new_ctx(b, run, w, h, mobile, hook=None):
    ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mobile else 1, is_mobile=mobile, has_touch=mobile)
    ctx.route("**/*", run.route)
    if hook:
        ctx.add_init_script(hook)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    return ctx, pg, errs


def load(pg, path):
    pg.goto(url_of(path), wait_until="networkidle")
    pg.wait_for_timeout(SETTLE)
    return pg.evaluate("typeof Chart !== 'undefined' && typeof ChartDataLabels !== 'undefined'")


def measure(pg):
    return {"01": pg.evaluate(INFO, "dailyChart"), "06": pg.evaluate(INFO, "rankChart"), "page": pg.evaluate(PAGE)}


def taps01(pg):
    """판 E 01 모바일 터치 팝업 — 그리는 날짜 줄마다 가로 세 자리를 진짜 손가락(touchscreen.tap)으로 눌러 팝업 제목 = 그 줄 날짜인지.
    줄이 화면 가운데 오게 문서를 스크롤한 뒤 누른다(펼친 01 은 화면보다 길다). (맞음, 누른 수, 그린 줄 수, 틀린 예 ≤ 3)"""
    g = pg.evaluate(TOUCH, "dailyChart")
    if not g:
        return 0, 0, 0, ["Chart.getChart(dailyChart) 없음"]
    good, bad, vh = 0, [], pg.viewport_size["height"]
    for i, lab in enumerate(g["labels"]):
        y = g["top"] + g["ys"][i]
        pg.evaluate(f"window.scrollTo(0, {max(0, int(y - vh / 2))})")
        sx, sy = pg.evaluate("[window.scrollX, window.scrollY]")
        for x in g["xs"]:
            pg.touchscreen.tap(g["left"] + x - sx, y - sy)
            pg.wait_for_timeout(120)
            t = pg.evaluate(TIP, "dailyChart")
            if t == lab:
                good += 1
            else:
                bad.append(f"{lab} 줄 x{int(x)} → {t}")
    return good, 3 * len(g["labels"]), len(g["labels"]), bad[:3]


def shot(pg, page_info, out, tag):
    """섹션 1·6 캡처 — full_page 캡처는 쓰지 않는다: 같은 페이지에서 두 번째부터 창이 순간 4×4 로 바뀌는 resize 가 와서 Chart.js 가 다시 붙으며
    애니메이션 첫 프레임(막대 0)이 찍힌다(2026-10-07 실측 — 차트 인스턴스·판정 수치는 그대로). 대신 뷰포트 높이를 문서 높이로 잠시 늘려(폭 그대로 — 분기 경계 무관)
    맨 위에서 찍고 되돌린다."""
    if not out:
        return
    vp = pg.viewport_size
    sy = pg.evaluate("window.scrollY")
    pg.set_viewport_size({"width": vp["width"], "height": max(vp["height"], int(page_info["docSH"]))})
    pg.evaluate("window.scrollTo(0, 0)")
    pg.wait_for_timeout(300)
    try:
        for s in ("1", "4", "5", "6"):   # 4·5 = 판 G(2026-10-12) 추가 카드·표 전후 비교 재료
            r = page_info["secs"].get(s)
            if r:
                pg.screenshot(path=os.path.join(out, f"{tag}_sec{s}.png"),
                              clip={"x": max(0, r["x"]), "y": max(0, r["y"]), "width": r["w"], "height": r["h"]})
    finally:
        pg.set_viewport_size(vp)
        pg.evaluate(f"window.scrollTo(0, {int(sy)})")
        pg.wait_for_timeout(300)


def write_compare(out, new_path, base_path, widths, maxpx, hts):
    """전후 비교 페이지(첫 적용 보류 회차에 사용자에게 보인다) — 섹션 1·6 캡처를 옛 판(--base) · 새 판(로드 상태 = 모바일 접힘) · 새 판 펼침(모바일)
    나란히, 그림은 base64 로 넣은 한 파일(<out>/compare.html). 높이 표는 이 실행의 측정값."""
    import base64
    import html as H

    def meta(p):
        with open(p, encoding="utf-8") as f:
            t = f.read()
        lid = re.search(r'<meta name="report-layout" content="([^"]*)">', t)
        per = re.search(r"집계 기간<b>([^<]+)</b>", t)
        return (lid.group(1) if lid else "meta 없음"), (per.group(1) if per else "?")

    def img(name, cap):
        p = os.path.join(out, name)
        if not os.path.exists(p):
            return f"<figure><figcaption>{H.escape(cap)}</figcaption><p class='k'>캡처 없음</p></figure>"
        with open(p, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        return f"<figure><figcaption>{H.escape(cap)}</figcaption><img alt='{H.escape(name)}' src='data:image/png;base64,{b64}'></figure>"
    (lo, po), (ln, pn) = meta(base_path), meta(new_path)
    rows = "".join(f"<tr><td>{w}</td><td>{k}</td>" + "".join(f"<td class='n'>{v if v is not None else '—'}</td>" for v in hts[w].get(k, (None, None, None))) + "</tr>"
                   for w in widths for k in ("옛 판", "새 판(처음)", "새 판(펼침)") if k in hts.get(w, {}))
    secs = "<h2>맨 위(마스트헤드 ~ 01 머리 — KPI · 광고비 잔액(판 F) · 하루예산 카드(판 L))</h2>"
    for w in widths:
        secs += (f"<h3>{w}px 폭</h3><div class='pair{' w3' if os.path.exists(os.path.join(out, f'{w}_open_top.png')) else ''}'>" + img(f"base_{w}_top.png", f"옛 판 {lo} · {w}px")
                 + img(f"{w}_top.png", f"새 판 {ln} · {w}px · 처음(접기 닫힘)")
                 + (img(f"{w}_open_top.png", f"새 판 {ln} · {w}px · 하루예산 접기 펼침") if os.path.exists(os.path.join(out, f"{w}_open_top.png")) else "") + "</div>")
    for s, name in (("4", "04 캠페인 상세 지표 — 아래 계정 변경 기록(판 G)"), ("5", "05 매체·기기별 분포 — 아래 성별·연령대(판 G)")):
        secs += f"<h2>{name}</h2>"
        for w in widths:
            secs += f"<h3>{w}px 폭</h3><div class='pair'>" + img(f"base_{w}_sec{s}.png", f"옛 판 {lo} · {w}px") + img(f"{w}_sec{s}.png", f"새 판 {ln} · {w}px") + "</div>"
    for s, name in (("1", "01 일별 추이"), ("6", "06 파워링크 키워드 노출순위 추이")):
        secs += f"<h2>{name}</h2>"
        for w in widths:
            mob = w <= maxpx
            figs = img(f"base_{w}_sec{s}.png", f"옛 판 {lo} · {w}px") + img(f"{w}_sec{s}.png", f"새 판 {ln} · {w}px" + (" · 처음(접힘)" if mob else ""))
            if mob:
                figs += img(f"{w}_open_sec{s}.png", f"새 판 {ln} · {w}px · 펼침(버튼 누른 뒤)")
            secs += f"<h3>{w}px 폭</h3><div class='pair{' w3' if mob else ''}'>{figs}</div>"
    page = ("<!doctype html><html lang='ko'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>전후 비교</title><style>"
            ":root{--mint:#45ceb3;--mint-dark:#2ea88f;--ink:#1c2b2a;--ink-soft:#5b6b6a;--paper:#fbfaf7;--card:#fff;--line:#e7e2d8;}"
            "*{box-sizing:border-box} body{margin:0;background:var(--paper);color:var(--ink);font-family:'Pretendard','Apple SD Gothic Neo','Noto Sans KR',sans-serif;}"
            ".wrap{max-width:1400px;margin:0 auto;padding:24px 16px 60px} h1{font-size:22px;margin:0 0 6px} h2{font-size:17px;border-left:4px solid var(--mint);padding-left:8px;margin:28px 0 8px}"
            "h3{font-size:13px;color:var(--ink-soft);margin:14px 0 6px} .k,.meta{font-size:12.5px;color:var(--ink-soft);line-height:1.6}"
            "table{border-collapse:collapse;font-size:12.5px;background:var(--card)} th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;white-space:nowrap}"
            "th{color:var(--ink-soft);font-size:11.5px} .n{text-align:right;font-variant-numeric:tabular-nums} .tw{overflow-x:auto}"
            ".pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start} .pair.w3{grid-template-columns:repeat(3,minmax(0,420px))}"
            "figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px} figcaption{font-size:12px;font-weight:700;color:var(--mint-dark);margin-bottom:6px}"
            "img{width:100%;height:auto;display:block} @media (max-width:700px){.pair,.pair.w3{grid-template-columns:1fr}}"
            "</style></head><body><div class='wrap'><h1>전후 비교 — 맨 위(KPI · 잔액 · 하루예산 카드) · 04·05번(판 G 추가 카드·표) · 01, 06번</h1>"
            f"<p class='meta'>옛 판 <b>{H.escape(base_path)}</b> (레이아웃 meta {lo} · 집계 기간 {H.escape(po)})<br>새 판 <b>{H.escape(new_path)}</b> (레이아웃 meta {ln} · 집계 기간 {H.escape(pn)})<br>"
            "캡처: tests/chart_check.py(Chart.js CDN 2건만 허용 · networkidle + 1.8초). 새 판 모바일은 처음(접힘)과 01·06 버튼을 누른 뒤(펼침) 두 가지.</p>"
            "<h2>높이(px)</h2><div class='tw'><table><thead><tr><th>폭</th><th>판</th><th class='n'>섹션 1</th><th class='n'>섹션 6</th><th class='n'>문서 전체</th></tr></thead>"
            f"<tbody>{rows}</tbody></table></div>{secs}</div></body></html>")
    p = os.path.join(out, "compare.html")
    with open(p, "w", encoding="utf-8") as f:
        f.write(page)
    return p


# ── PDF(pypdf): 큰 이미지가 어느 쪽 어디에 얼마나 보이게(클립) 그려졌는지 ──
def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _pt(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def _box(m, x0, y0, x1, y1):
    ps = [_pt(m, x0, y0), _pt(m, x1, y0), _pt(m, x0, y1), _pt(m, x1, y1)]
    return (min(p[0] for p in ps), min(p[1] for p in ps), max(p[0] for p in ps), max(p[1] for p in ps))


def _isect(a, b):
    if a is None:
        return b
    return (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))


def pdf_images(path, min_h=100):
    """쪽마다 높이 min_h px 이상 이미지 XObject 의 배치: (쪽, 이미지 px 크기, 그려진 상자 pt, 보이는 비율 가로·세로(클립·쪽 경계 교집합), 그려진 픽셀)."""
    from pypdf import PdfReader
    from pypdf.generic import ContentStream
    r = PdfReader(path)
    out, drawn_cache = [], {}

    def drawn_px(o):
        key = id(o)
        if key not in drawn_cache:
            try:
                im = o.decode_as_image()
                im = im.convert("RGBA")
                drawn_cache[key] = sum(1 for p in (im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()) if p[3] > 0 and not (p[0] > 245 and p[1] > 245 and p[2] > 245))
            except Exception as e:  # pragma: no cover
                drawn_cache[key] = f"디코드 실패 {e}"
        return drawn_cache[key]

    def walk(pno, res, ops, ctm0, page_box, clip0):
        xo = (res.get("/XObject") or {}) if res else {}
        ctm, clip, stack, rects = ctm0, clip0, [], []
        for operands, op in ops:
            if op == b"q":
                stack.append((ctm, clip))
            elif op == b"Q":
                if stack:
                    ctm, clip = stack.pop()
            elif op == b"cm":
                ctm = _mul([float(x) for x in operands], ctm)
            elif op == b"re":
                x, y, w, h = [float(v) for v in operands]
                rects.append(_box(ctm, x, y, x + w, y + h))
            elif op in (b"n", b"f", b"F", b"S", b"B", b"f*", b"B*", b"b", b"b*", b"s"):
                rects = []
            elif op in (b"W", b"W*"):
                for rc in rects:
                    clip = _isect(clip, rc)
            elif op == b"Do":
                o = xo[operands[0]].get_object() if operands[0] in xo else None
                if o is None:
                    continue
                if o.get("/Subtype") == "/Image":
                    W, H = int(o["/Width"]), int(o["/Height"])
                    if H < min_h:
                        continue
                    ib = _box(ctm, 0, 0, 1, 1)
                    vis = _isect(_isect(clip, page_box), ib)
                    vw = max(0.0, vis[2] - vis[0]) / max(1e-9, ib[2] - ib[0])
                    vh = max(0.0, vis[3] - vis[1]) / max(1e-9, ib[3] - ib[1])
                    out.append({"page": pno, "size": [W, H], "pt": [round(v, 1) for v in ib], "vis_w": round(vw, 4), "vis_h": round(vh, 4),
                                "drawn": drawn_px(o)})
                elif o.get("/Subtype") == "/Form":
                    m = o.get("/Matrix")
                    walk(pno, o.get("/Resources"), ContentStream(o, r).operations, _mul([float(v) for v in m], ctm) if m else ctm, page_box, clip)

    for i, pg in enumerate(r.pages):
        mb = pg.mediabox
        page_box = (float(mb.left), float(mb.bottom), float(mb.right), float(mb.top))
        walk(i + 1, pg.get("/Resources"), ContentStream(pg.get_contents(), r).operations, [1, 0, 0, 1, 0, 0], page_box, None)
    return len(r.pages), out


def pdf_row_pages(path, rows):
    """캔버스가 벡터로 실린 PDF(Chromium 은 beforeprint 에 다시 그린 캔버스를 그리기 명령 그대로 — 글자가 PDF 텍스트로 남는다)에서
    차트 한 행(날짜 tick + 그 행의 datalabels)이 layout 추출 한 줄의 토큰과 정확히 같은 줄을 쪽마다 센다. → {쪽: [(줄 번호, 행 번호)]}
    (HTML 표의 숫자는 tabular 글꼴이라 다른 글자로 뽑혀 섞이지 않는다 — 2026-10-06 실측)"""
    from pypdf import PdfReader
    want = {tuple(sorted(t)): i for i, t in enumerate(rows)}
    hits = {}
    for p, pg in enumerate(PdfReader(path).pages):
        for li, line in enumerate(pg.extract_text(extraction_mode="layout").split("\n")):
            k = tuple(sorted(line.split()))
            if k in want:
                hits.setdefault(p + 1, []).append((li, want[k]))
    return hits


def print_rows_ok(hits, n):
    """한 쪽에만, n 행 전부 한 번씩, 위에서 아래로 최신 → 오래된(화면과 같은 순서)."""
    if len(hits) != 1:
        return False
    (_, h), = hits.items()
    order = [i for _, i in sorted(h)]
    return sorted(order) == list(range(n)) and order == list(range(n))[::-1]


def place_size(page):
    """판 I(2026-10-23 콘텐츠 지면 빼기) 전환 판정 — 문서의 placementChart 캔버스 비트맵 (가로, 세로) · 없으면 None(판 I 부터 지면 구역 없음).
    --base 에만 있으면 '섹션 1·6 높이'·'PC PDF' 기준 대조를 판 I 의 의도된 차이(01 ① 두 칸 · placementChart 이미지 하나)만큼 넓힌다."""
    for cid, cw, ch in (page or {}).get("cvs", []):
        if cid == "placementChart":
            return (cw, ch)
    return None


def layout_of(path):
    """html 파일의 레이아웃 판 meta 값(없으면 None) — 판 J 전환 판정(2026-10-23 오후)."""
    if not path:
        return None
    with open(path, encoding="utf-8") as f:
        m = re.search(r'<meta name="report-layout" content="([^"]*)">', f.read())
    return m.group(1) if m else None


def pdf_signature(imgs):
    """이미지 구성 비교용 — (크기, 배치 수, 보이는 비율) 정렬 목록."""
    by = {}
    for im in imgs:
        by.setdefault(tuple(im["size"]), []).append((im["vis_w"], im["vis_h"]))
    return sorted((k[0], k[1], len(v), tuple(sorted((round(a, 3), round(b, 3)) for a, b in v))) for k, v in by.items())


def btn_text(labels, k):
    """판 D 펼치기 버튼 문구 기대값 — 접는 앞쪽 n−K 일의 처음~끝(요일 괄호 뺀 M/D). 접을 날짜가 없으면 None(버튼 없음)."""
    n = len(labels)
    if k < 1 or n <= k:
        return None
    md = lambda s: s.split("(")[0]
    return f"이전 {n - k}일({md(labels[0])}~{md(labels[n - k - 1])}) 펼치기"


def view_ok(key, v, labels, k, open_, row, padpx, pad_max, sum3):
    """모바일 한 차트(01/06)의 기대 — open_ 이면 전 기간 n, 아니면 최근 min(n, K). (통과 여부, 설명)"""
    n = len(labels)
    m = n if open_ or n <= k else k
    dl = f"{2 * m}/{2 * m}" if key == "01" else f"{m}/{m}"
    want_h = m * row[key] + padpx[key]
    txt = btn_text(labels, k)
    b = v.get("btn")
    if txt is None:
        b_ok = b is None
    else:
        b_ok = bool(b) and b["count"] == 1 and b["text"] == txt and b["expanded"] == ("true" if open_ else "false") and b["font"] == sum3
    ok = (v["indexAxis"] == "y" and v["n"] == m and v["ticks"] == m and v["dl"] == dl and v["outside"] == 0 and v["glyphOverlap"] == 0
          and v["padOverlap"] <= pad_max and v["titleInvade"] == 0 and abs(v["contH"] - want_h) < 0.6 and v["box"] and v["box"]["sw"] == v["box"]["cw"]
          and not v["hint"] and v["topLabel"] == labels[-1] and v["bottomLabel"] == labels[n - m] and v["lab0"] == labels[n - m] and b_ok)
    det = (f"{'펼침' if open_ else '접힘'} indexAxis {v['indexAxis']} · 날짜 {v['n']}(기대 {m}/{n}) · ticks {v['ticks']} · 라벨 {v['dl']}(기대 {dl}) · 밖 {v['outside']} · "
           f"글자 겹침 {v['glyphOverlap']}{v['glyphPairs'] or ''} · padding 겹침 {v['padOverlap']}{v['padPairs'] or ''}(≤ {pad_max}) · 제목 띠 {v['titleInvade']} · "
           f"높이 {v['contH']} = {m}×{row[key]}+{padpx[key]}({want_h}) · 맨 위 {v['topLabel']} · 맨 아래 {v['bottomLabel']} · 뱃지 {v['hint']} · 캔버스 {v['w']}×{v['h']} · "
           f"버튼 {('없음' if not b else repr(b['text']) + ' aria-expanded ' + str(b['expanded']) + ' · 글꼴 ' + ('= 03 summary' if b['font'] == sum3 else str(b['font']) + ' ≠ 03 ' + str(sum3)))}"
           f"(기대 {txt!r})")
    return ok, det


KEYS = ("indexAxis", "n", "ticks", "dl", "glyphOverlap", "padOverlap", "outside", "contH", "contMinW", "topLabel", "bottomLabel", "w", "h")


def same_view(a, b):
    """두 측정(같은 차트)이 같은 모양인가 — 회전 복귀·다시 접힘 대조(버튼 문구·aria-expanded 포함, 화면 위치 제외)."""
    ba, bb = a.get("btn"), b.get("btn")
    return all(a[x] == b[x] for x in KEYS) and ((ba is None and bb is None) or (ba and bb and (ba["text"], ba["expanded"]) == (bb["text"], bb["expanded"])))


def main():
    ap = argparse.ArgumentParser(description="01·06 라이브 차트 확인 + 상단 잔액 카드(레이아웃 판 r2026-10-F — precheck 밖)")
    ap.add_argument("html")
    ap.add_argument("compute")
    ap.add_argument("--base", help="직전 배포본 html — PC 폭 측정값·padding 겹침 기준·PC 인쇄 이미지 구성의 기준")
    ap.add_argument("--out", help="캡처(섹션 1·6 PNG)·PDF 저장 폴더")
    ap.add_argument("--widths", default="390,1280")
    a = ap.parse_args()
    cfg = load_config()
    mob = cfg["report_layout"]["mobile"]
    ncv = int(cfg["report_layout"]["markers"]["canvases"])   # 캔버스 수(판 K 2026-10-26 부터 8 — 01 요일 카드 · 판 I·J 7 — 지면 구역 placementChart 가 빠짐 · 판 H 까지 8)
    wcard = int(cfg["report_layout"]["markers"].get("weekday_card", 0))   # 판 K 01 요일 카드 수(config — 0 이면 요일 카드 검사 없음)
    nbud = int(cfg["report_layout"]["markers"].get("budget_card", 0))     # 판 L 하루예산 카드 수(config — 0 이면 하루예산 카드 검사 없음)
    tr_k_all = layout_of(a.base) == "r2026-10-J" and layout_of(a.html) == "r2026-10-K"   # 판 K 전환(--base 판 J · 작업본 판 K)
    maxpx, printmax = int(mob["max_px"]), int(mob["print_max_height_px"])
    row, padpx = {k: int(v) for k, v in mob["row_px"].items()}, {k: int(v) for k, v in mob["pad_px"].items()}
    K = {k: int(v) for k, v in mob["recent_days"].items()}
    with open(a.compute, encoding="utf-8") as f:
        R = json.load(f)
    n, minwidth, labels = int(R["nlabels"]), int(R["minwidth"]), R["01"]["labels"]
    widths = [int(x) for x in a.widths.split(",") if x.strip()]
    out = a.out
    if out:
        os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="saero-chart-")
    pdfdir = out or tmp
    run = Run()
    hook = EV_HOOK.replace("@@MAX@@", str(maxpx))
    print(f"chart_check: {os.path.abspath(a.html)} · compute nlabels {n} · minwidth {minwidth} · config mobile max_px {maxpx} · print_max_height_px {printmax} · "
          f"row {row} · pad {padpx} · recent {K} · 기준 {os.path.abspath(a.base) if a.base else '없음'}")
    kv = {k: (n if n <= K[k] else K[k]) for k in ("01", "06")}   # 모바일 처음(접힘) 그리는 날짜 수
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()

            def base_measure(w, h, mobile):
                if not a.base:
                    return None
                ctx, pg, errs = new_ctx(b, run, w, h, mobile)
                try:
                    if not load(pg, a.base):
                        return None
                    mb = measure(pg)
                    shot(pg, mb["page"], out, f"base_{w}")   # 전후 비교 재료(로드 상태)
                    shot_top(pg, out, f"base_{w}")            # 판 F 상단(옛 판 — 카드 넷)
                    if not mobile:  # 기준도 같은 스크롤 자리(맨 왼쪽)에서 — 판 C 이후 기준은 로드 때 최신 쪽(S)이라
                        to_left(pg)
                        mb["start"] = measure(pg)
                    return mb
                finally:
                    ctx.close()

            def to_left(pg):
                pg.evaluate("() => ['dailyChart', 'rankChart'].forEach(id => { const b = document.getElementById(id).closest('.scroll-x'); "
                            "if (b) { b.scrollLeft = 0; b.dispatchEvent(new Event('scroll')); } })")
                pg.wait_for_timeout(300)

            def click(pg, cid):
                """판 D 펼치기 버튼(그 차트 카드 안 .chart-fold) 진짜 누르기 — (누르기 전 화면 y, 뒤 화면 y) · 버튼이 하나가 아니면 None."""
                loc = pg.locator(".card", has=pg.locator(f"#{cid}")).locator(".chart-fold")
                if loc.count() != 1:
                    return None
                loc.scroll_into_view_if_needed()
                t0 = loc.bounding_box()["y"]
                loc.click()
                pg.wait_for_timeout(SETTLE)
                bb = loc.bounding_box() if loc.count() == 1 else None
                return round(t0, 1), (round(bb["y"], 1) if bb else None)

            folds = {k: n > K[k] for k in ("01", "06")}
            hts = {}   # 전후 비교 높이 표 — {폭: {판: (섹션 1, 섹션 6, 문서)}}
            sec_h = lambda pi: (pi["secs"].get("1", {}).get("h"), pi["secs"].get("6", {}).get("h"), pi["docSH"])
            bpad = {"01": 1, "06": 0}   # 모바일 padding 겹침 상한(01 = --base 측정값, 아래 모바일 폭에서 채움)
            wks = {}   # 판 K 요일 카드 측정(폭마다 — 섹션 1 높이 전환 대조에 카드 높이·위 여백)
            for w in widths:
                mobile = w <= maxpx
                h = 844 if mobile else 900
                ctx, pg, errs = new_ctx(b, run, w, h, mobile)
                if not load(pg, a.html):
                    ctx.close()
                    b.close()
                    print("[FAIL] chart_check: Chart.js CDN 미로드 — 라이브 차트 확인 불가")
                    return 2
                m = measure(pg)
                shot(pg, m["page"], out, f"{w}")
                hts.setdefault(w, {})["새 판(처음)"] = sec_h(m["page"])
                ok_t, det_t = top_ok(pg.evaluate(TOPJS), w, maxpx, R, nbud)          # 판 F 상단 잔액 카드(로드 상태 — 버튼 누르기 전) · 판 L 하루예산 카드 자리
                run.check(f"{w} 상단 잔액 카드 한 줄 전체(판 F)" + (" · 하루예산 카드 마지막 자식(판 L)" if nbud else ""), ok_t, det_t)
                ok_x, det_x = extra_ok(pg.evaluate(EXTRAJS), w, R)                    # 판 G 04·05 추가 카드·표
                run.check(f"{w} 04·05 추가 카드·표 제 구역 안·넘침 0(판 G)", ok_x, det_x)
                if wcard:   # 판 K 01 요일 카드(로드 상태 — 모바일도 같은 세로 막대 7칸)
                    wks[w] = pg.evaluate(WEEKJS)
                    ok_w, det_w = week_ok(wks[w], pg.evaluate(INFO, "weekdayChart"), R)
                    run.check(f"{w} 01 요일 카드 그려짐·자리·글·겹침 0(판 K)", ok_w, det_w)
                shot_top(pg, out, f"{w}")
                if nbud:   # 판 L 하루예산 카드 — 처음 닫힘 → summary 진짜 눌러 펼침(캡처) → 다시 눌러 닫힘(처음과 같음) · 뒤 측정은 닫힌 상태 그대로
                    b0 = pg.evaluate(BUDJS)
                    run.check(f"{w} 하루예산 카드 처음 닫힘·글 = compute(판 L)", *bud_ok(b0, w, R, False))
                    sm = pg.locator('[data-budget="summary"]')
                    sm.scroll_into_view_if_needed()
                    sm.click()
                    pg.wait_for_timeout(400)
                    b1 = pg.evaluate(BUDJS)
                    run.check(f"{w} 하루예산 카드 펼침 — 목록 줄 = compute · 넘침·겹침 0(판 L)", *bud_ok(b1, w, R, True))
                    shot_top(pg, out, f"{w}_open")                                   # 전후 비교 셋째 그림 <폭>_open_top.png
                    sm.scroll_into_view_if_needed()
                    sm.click()
                    pg.wait_for_timeout(400)
                    b2 = pg.evaluate(BUDJS)
                    ok_c, det_c = bud_ok(b2, w, R, False)
                    run.check(f"{w} 하루예산 카드 다시 닫힘(처음과 같음 · 판 L)", ok_c and b2["card"]["h"] == b0["card"]["h"], det_c + f" · 높이 처음 {round(b0['card']['h'], 1)}")
                    pg.evaluate("window.scrollTo(0, 0)")
                    pg.wait_for_timeout(300)
                m_start = None
                if not mobile:  # PC 모양 대조는 기준과 같은 스크롤 자리(맨 왼쪽)에서 — S 는 로드 상태(m)로 따로 본다
                    to_left(pg)
                    m_start = measure(pg)
                seq = {}
                if mobile and folds["01"] and folds["06"]:  # 판 D 버튼 — 01 펼침 → 01 다시 접힘(버튼 자리) → 06 펼침 → 01 도 펼침(둘 다)
                    for step, cid in (("open01", "dailyChart"), ("close01", "dailyChart"), ("open06", "rankChart"), ("both", "dailyChart")):
                        t = click(pg, cid)
                        if t is None:
                            break
                        seq[step] = measure(pg)
                        seq[step]["tops"] = t
                    if "both" in seq:
                        pg.mouse.move(0, 0)   # 캡처 전 마우스를 카드 밖(왼쪽 여백)으로 — 누른 자리에 남은 호버(툴팁·강조)가 비교 캡처에 찍히지 않게.
                        # 펼침 PNG 는 그래도 실행마다 하위 픽셀만 다를 수 있다(2026-10-07 실측 — 눈으로 같음 · 판정 수치는 같음). 로드 상태 PNG 는 바이트 같음
                        pg.wait_for_timeout(SETTLE)
                        shot(pg, seq["both"]["page"], out, f"{w}_open")
                        hts[w]["새 판(펼침)"] = sec_h(seq["both"]["page"])
                ctx.close()
                B = base_measure(w, h, mobile)
                if B:
                    hts[w]["옛 판"] = sec_h(B["page"])
                d, r, pgi = m["01"], m["06"], m["page"]
                for k, v in (("01", d), ("06", r)):
                    if "err" in v:
                        run.check(f"{w} {k}", False, v["err"])
                if "err" in d or "err" in r:
                    continue
                run.check(f"{w} 캔버스·pageerror", pgi["charts"] == pgi["canvases"] == ncv and not errs,
                          f"캔버스 {pgi['canvases']} · Chart.getChart {pgi['charts']}(없음 {pgi['missing']}) · pageerror {len(errs)}{(' ' + errs[0][:120]) if errs else ''}")
                run.check(f"{w} 문서 가로 넘침", pgi["docSW"] == w, f"scrollWidth {pgi['docSW']} / 폭 {w}")
                if mobile:
                    bpad["01"] = B["01"]["padOverlap"] if B and "err" not in B["01"] else 1
                    sum3 = pgi["sum3"]
                    for k, v in (("01", d), ("06", r)):
                        ok, det = view_ok(k, v, labels, K[k], False, row, padpx, bpad[k], sum3)
                        run.check(f"{w} {k} 모바일 처음{'(최근 ' + str(K[k]) + '일 · 접힘)' if folds[k] else '(전부 — 날짜 ≤ K)'}", ok,
                                  det + ("" if k == "06" else f" · padding 기준 {bpad['01']}{'' if B else ' — --base 없음, 기본값'}"))
                    print(f"       {w} 섹션 높이 1 {pgi['secs'].get('1', {}).get('h')} · 6 {pgi['secs'].get('6', {}).get('h')} · 문서 높이 {pgi['docSH']}"
                          + (f"(기준 1 {B['page']['secs'].get('1', {}).get('h')} · 6 {B['page']['secs'].get('6', {}).get('h')} · 문서 {B['page']['docSH']})" if B else ""))
                    if folds["01"] != folds["06"]:
                        run.check(f"{w} 판 D 접기 시험 범위", False, f"01 접힘 {folds['01']} · 06 접힘 {folds['06']} — K 가 달라 한쪽만 접히는 경우는 이 도구가 버튼 순서를 다루지 않음")
                    elif folds["01"]:
                        sA, sB, sC, sD = (seq.get(x) for x in ("open01", "close01", "open06", "both"))
                        if not sA:
                            run.check(f"{w} 01 펼침(06 그대로)", False, "01 펼치기 버튼이 하나가 아님 — 누르지 못함")
                        else:
                            ok, det = view_ok("01", sA["01"], labels, K["01"], True, row, padpx, bpad["01"], sum3)
                            run.check(f"{w} 01 펼침(06 그대로)", ok and same_view(sA["06"], r), det + f" | 06 처음과 같음 {same_view(sA['06'], r)}")
                        if sB:
                            t0, t1 = sB["tops"]
                            ok = same_view(sB["01"], d) and same_view(sB["06"], r) and t1 is not None and abs(t1 - t0) <= 1
                            run.check(f"{w} 01 다시 접힘(처음과 같음 · 버튼 자리 그대로)", ok,
                                      f"01 처음과 같음 {same_view(sB['01'], d)} · 06 {same_view(sB['06'], r)} · 버튼 화면 y {t0} → {t1} · scrollY {sA['page']['scrollY'] if sA else '?'} → {sB['page']['scrollY']} · "
                                      f"날짜 {sB['01']['n']} · 높이 {sB['01']['contH']}")
                        else:
                            run.check(f"{w} 01 다시 접힘(처음과 같음 · 버튼 자리 그대로)", False, "누르지 못함")
                        if sC:
                            ok, det = view_ok("06", sC["06"], labels, K["06"], True, row, padpx, bpad["06"], sum3)
                            run.check(f"{w} 06 펼침(01 그대로)", ok and same_view(sC["01"], d), det + f" | 01 처음과 같음 {same_view(sC['01'], d)}")
                        else:
                            run.check(f"{w} 06 펼침(01 그대로)", False, "06 펼치기 버튼이 하나가 아님 — 누르지 못함")
                        if sD:
                            ok1, det1 = view_ok("01", sD["01"], labels, K["01"], True, row, padpx, bpad["01"], sum3)
                            ok6, det6 = view_ok("06", sD["06"], labels, K["06"], True, row, padpx, bpad["06"], sum3)
                            ok = ok1 and ok6 and sD["page"]["charts"] == sD["page"]["canvases"] == ncv and sD["page"]["docSW"] == w and not errs
                            run.check(f"{w} 01·06 둘 다 펼침", ok, f"01 {det1} | 06 {det6} | 캔버스 {sD['page']['charts']}/{sD['page']['canvases']} · 문서 폭 {sD['page']['docSW']} · pageerror {len(errs)}")
                            print(f"       {w} 펼침 섹션 높이 1 {sD['page']['secs'].get('1', {}).get('h')} · 6 {sD['page']['secs'].get('6', {}).get('h')} · 문서 높이 {sD['page']['docSH']}")
                        else:
                            run.check(f"{w} 01·06 둘 다 펼침", False, "누르지 못함")
                else:
                    for k, v, want_dl in (("01", d, 2 * n), ("06", r, 0)):
                        bx = v["box"] or {}
                        end_ok = bool(bx) and abs(bx["sl"] - (bx["sw"] - bx["cw"])) <= 1
                        ok = (v["indexAxis"] == "x" and v["ticks"] == n and v["dlVisible"] == want_dl and end_ok and v["atEnd"] and not v["atStart"]
                              and v["first"] and v["first"]["to"] == labels[-1] and v["hint"])
                        run.check(f"{w} {k} S 최신 쪽 시작", ok,
                                  f"indexAxis {v['indexAxis']} · ticks {v['ticks']}/{n} · 라벨 {v['dl']} · scrollLeft {bx.get('sl')} = {bx.get('sw')}−{bx.get('cw')} · "
                                  f"at-end {v['atEnd']} · at-start {v['atStart']} · 첫 화면 {v['first']} · 뱃지 {v['hint']}")
                        v0 = m_start[k]
                        ok = v0["atStart"] and not v0["atEnd"] and v0["chartArea"] == v["chartArea"]
                        det = (f"맨 왼쪽에서 at-start {v0['atStart']} · at-end {v0['atEnd']} · chartArea {v0['chartArea']} · 첫 화면 {v0['first']} · 라벨 {v0['dl']} · "
                               f"뱃지 {v0['hint']} · 캔버스 {v0['w']}×{v0['h']}")
                        if B and "err" not in B[k] and "err" not in B["start"][k]:
                            bv = B["start"][k]
                            ok = ok and (v0["chartArea"] == bv["chartArea"] and v0["first"] == bv["first"] and v0["hint"] == bv["hint"]
                                         and v0["dl"] == bv["dl"] and [v0["w"], v0["h"]] == [bv["w"], bv["h"]] and v0["ticks"] == bv["ticks"])
                            det += f" | 기준 chartArea {bv['chartArea']} · 첫 화면 {bv['first']} · 라벨 {bv['dl']} · 뱃지 {bv['hint']} · 캔버스 {bv['w']}×{bv['h']}"
                        else:
                            det += " | --base 없음 — 기준 대조 생략"
                        run.check(f"{w} {k} PC 모양 = 기준", ok, det)
                    if B:
                        s_new = [pgi["secs"].get(s, {}).get("h") for s in ("1", "6")]
                        s_old = [B["page"]["secs"].get(s, {}).get("h") for s in ("1", "6")]
                        tr_i = bool(place_size(B["page"])) and not place_size(pgi)   # 판 I 전환 — 직전 배포본에만 지면 구역(placementChart)
                        tr_j = layout_of(a.base) == "r2026-10-I" and layout_of(a.html) == "r2026-10-J"   # 판 J 전환(2026-10-23 오후 — 01 머리 줄·② 각주 줄임 · 06 카드 빠짐)
                        tr_k = tr_k_all   # 판 K 전환(2026-10-26 — 01 은 요일 카드 높이 + 위 여백만큼만 늘어남 · 06 같음)
                        add = ((wks.get(w) or {}).get("h") or 0) + ((wks.get(w) or {}).get("mt") or 0)
                        if tr_i:
                            ok = s_new[1] == s_old[1] and None not in (s_new[0], s_old[0]) and s_new[0] <= s_old[0]
                        elif tr_j:
                            ok = None not in s_new + s_old and s_new[0] <= s_old[0] and s_new[1] <= s_old[1]
                        elif tr_k:
                            ok = None not in s_new + s_old and s_new[1] == s_old[1] and add > 0 and abs(s_new[0] - (s_old[0] + add)) <= 1
                        else:
                            ok = s_new == s_old
                        run.check(f"{w} 섹션 1·6 높이 = 기준", ok, f"새 {s_new} · 기준 {s_old}" + (" · 판 I 전환 — 06 같음 · 01 은 ① 검색·콘텐츠 두 칸이 빠져 같거나 줄어듦만" if tr_i else "")
                                  + (" · 판 J 전환 — 01(머리 줄·② 각주 줄임)·06(카드 규칙 밖 카드 빠짐)은 같거나 줄어듦만" if tr_j else "")
                                  + (f" · 판 K 전환 — 06 같음 · 01 = 기준 + 요일 카드 {round(add, 1)}px(높이 + 위 여백, ±1)" if tr_k else ""))
                    run.check(f"{w} 펼치기 버튼 없음(PC)", pgi["foldBtns"] == 0, f"문서의 .chart-fold {pgi['foldBtns']}개")

            # ── 회전: 모바일 폭 → 가로(844) → 모바일 ──
            mws = [w for w in widths if w <= maxpx]
            if mws:
                w = mws[0]
                ctx, pg, errs = new_ctx(b, run, w, 844, True)
                load(pg, a.html)
                m0 = measure(pg)
                opened = click(pg, "dailyChart") if folds["01"] else None   # 판 D: 01 을 펼친 채로 회전 — 모바일로 돌아오면 접힘부터
                pg.set_viewport_size({"width": 844, "height": w})
                pg.wait_for_timeout(700)
                m1 = measure(pg)
                pg.set_viewport_size({"width": w, "height": 844})
                pg.wait_for_timeout(SETTLE)
                m2 = measure(pg)
                ctx.close()
                d1, r1_ = m1["01"], m1["06"]
                bx = d1.get("box") or {}
                ok = (d1.get("indexAxis") == "x" and d1.get("ticks") == n and bx.get("sw") == minwidth and d1.get("hint") and abs(bx.get("sl", -9) - (bx.get("sw", 0) - bx.get("cw", 0))) <= 1
                      and d1.get("atEnd") and not d1.get("atStart") and r1_.get("indexAxis") == "x" and r1_.get("ticks") == n and r1_.get("hint") and m1["page"]["foldBtns"] == 0)
                run.check(f"회전 {w}→844 PC 분기", ok,
                          f"01 indexAxis {d1.get('indexAxis')} · ticks {d1.get('ticks')} · 박스 {bx}(scrollWidth = minwidth {minwidth}) · 뱃지 {d1.get('hint')} · at-end {d1.get('atEnd')} · at-start {d1.get('atStart')} · "
                          f"06 indexAxis {r1_.get('indexAxis')} · ticks {r1_.get('ticks')} · 뱃지 {r1_.get('hint')} · 박스 {r1_.get('box')} · 펼치기 버튼 {m1['page']['foldBtns']}"
                          + (f" · 회전 전 01 펼침 {opened}" if folds["01"] else ""))
                same = all(same_view(m2[k], m0[k]) for k in ("01", "06"))
                fade_ok = all((not m2[k]["fade"]) or (m2[k]["atEnd"] and m2[k]["atStart"]) for k in ("01", "06"))
                ok = (same and fade_ok and not m2["01"]["hint"] and not m2["06"]["hint"] and m2["01"]["indexAxis"] == "y" and not errs
                      and m2["page"]["foldBtns"] == m0["page"]["foldBtns"] and (opened is not None or not folds["01"]))
                run.check(f"회전 844→{w} 복원(처음 = 접힘과 같음)", ok,
                          f"01 {[m2['01'][x] for x in KEYS]} 버튼 {(m2['01']['btn'] or {}).get('expanded')} · 처음 {[m0['01'][x] for x in KEYS]} 버튼 {(m0['01']['btn'] or {}).get('expanded')} · "
                          f"06 같음 {same_view(m2['06'], m0['06'])} · 펼치기 버튼 {m2['page']['foldBtns']}(처음 {m0['page']['foldBtns']}) · "
                          f"래퍼 01 {m2['01']['fade']}(at-end {m2['01']['atEnd']} · at-start {m2['01']['atStart']}) · 06 {m2['06']['fade']}(at-end {m2['06']['atEnd']} · at-start {m2['06']['atStart']}) · "
                          f"뱃지 {m2['01']['hint']}/{m2['06']['hint']} · pageerror {len(errs)}")

                # ── 터치(판 E): 01 모바일 처음(접힘)·펼침 — 줄마다 왼쪽·가운데·오른쪽을 눌러 팝업 = 그 줄 날짜(판 D 까지는 가로 위치로 골라 다른 날짜) ──
                ctx, pg, errs = new_ctx(b, run, w, 844, True)
                load(pg, a.html)
                for tag, want in (("처음", kv["01"]), ("펼침", n)):
                    if tag == "펼침":
                        if not folds["01"]:
                            break
                        if click(pg, "dailyChart") is None:
                            run.check(f"{w} 01 모바일 터치 팝업({tag}) = 누른 줄 날짜", False, "01 펼치기 버튼이 하나가 아님 — 누르지 못함")
                            break
                    good, total, nrow, bad = taps01(pg)
                    run.check(f"{w} 01 모바일 터치 팝업({tag}) = 누른 줄 날짜", total > 0 and good == total and nrow == want and not errs,
                              f"줄 {nrow}(= {want}) × 왼쪽·가운데·오른쪽 → 맞음 {good}/{total}" + (f" · 틀린 예 {bad}" if bad else "") + f" · pageerror {len(errs)}")
                ctx.close()

                # ── 짧은 사본(판 D 가장자리): apply 로 01·06 배열을 최근 K일·K+1일로 자른 판 — K일이면 버튼 없이 전부, K+1일이면 "이전 1일(…)" ──
                if n > max(K.values()):
                    import apply as A
                    with open(a.html, encoding="utf-8", newline="") as f:
                        H = f.read()
                    for nn in sorted({K["01"], K["01"] + 1, K["06"], K["06"] + 1}):
                        Rs = json.loads(json.dumps(R))
                        for s1, s2 in (("01", "labels"), ("01", "노출"), ("01", "총비용"), ("06", "rankChart")):
                            Rs[s1][s2] = Rs[s1][s2][-nn:]
                        ps = os.path.join(tmp, f"short_{nn}.html")
                        with open(ps, "w", encoding="utf-8", newline="") as f:
                            f.write(A.apply(H, Rs, cfg))
                        ctx, pg, errs = new_ctx(b, run, w, 844, True)
                        load(pg, ps)
                        ms = measure(pg)
                        ctx.close()
                        for k in ("01", "06"):
                            ok, det = view_ok(k, ms[k], labels[-nn:], K[k], False, row, padpx, bpad[k], ms["page"]["sum3"])
                            run.check(f"짧은 사본 {nn}일 {k}({'버튼 없음' if nn <= K[k] else '이전 ' + str(nn - K[k]) + '일 버튼'})", ok and not errs, det + f" · pageerror {len(errs)}")

            # ── 인쇄 = page.pdf 실물 ──
            for w in widths:
                mobile = w <= maxpx
                h = 844 if mobile else 900
                res = {}
                for tag, path in (("new", a.html), ("base", a.base)):
                    if tag == "base" and (mobile or not a.base):
                        continue
                    ctx, pg, errs = new_ctx(b, run, w, h, mobile, hook)
                    load(pg, path)
                    m0 = measure(pg)
                    pdf = os.path.join(pdfdir, f"{'' if tag == 'new' else 'base_'}{w}.pdf")
                    pg.pdf(path=pdf, format="A4", margin=PDF_MARGIN, print_background=True)
                    pg.wait_for_timeout(600)
                    ev = pg.evaluate("window.__ev")
                    m1 = measure(pg)
                    ctx.close()
                    pages, imgs = pdf_images(pdf)
                    res[tag] = {"m0": m0, "m1": m1, "ev": ev, "pages": pages, "imgs": imgs, "errs": errs, "pdf": pdf}
                N = res["new"]
                ev = N["ev"]
                if nbud:   # 판 L — 인쇄 때 하루예산 접기 열림(접기 스크립트) · 뒤 닫힘 · PDF 한 쪽에 카드 머리·summary·목록 줄 전부
                    bo = [x.get("budgetOpen") for x in ev["beforeprint"]] + [x.get("budgetOpen") for x in ev["afterprint"]]
                    ok_p, det_p = pdf_budget_ok(N["pdf"], R)
                    run.check(f"인쇄 {w} 하루예산 카드 펼쳐 찍힘·안 잘림(판 L)", bo == [True, False] and ok_p and not N["errs"],
                              f"beforeprint·afterprint 접기 열림 {bo}(기대 [True, False]) · {det_p} · pageerror {len(N['errs'])}")
                wsize = next(([cw, ch] for cid, cw, ch in N["m0"]["page"].get("cvs", []) if cid == "weekdayChart"), None) if wcard else None
                if wcard:   # 판 K — 요일 캔버스(인쇄 때 다시 그리지 않음 — 로드 때 비트맵 그대로)가 PDF 에 한 번 · 쪽 경계·클립에 안 잘림
                    wim = [im for im in N["imgs"] if wsize and im["size"] == wsize]
                    run.check(f"인쇄 {w} 01 요일 카드 PDF 한 번·안 잘림(판 K)", len(wim) == 1 and wim[0]["vis_w"] >= 0.999 and wim[0]["vis_h"] >= 0.999 and not N["errs"],
                              f"요일 캔버스 비트맵 {wsize} · PDF 이미지 {[(x['page'], x['vis_w'], x['vis_h']) for x in wim]} · pageerror {len(N['errs'])}")
                if mobile:
                    bp = ev["beforeprint"][0] if ev["beforeprint"] else None
                    apv = ev["afterprint"][0] if ev["afterprint"] else None
                    ok = bool(bp and apv)
                    det = f"beforeprint {len(ev['beforeprint'])} · afterprint {len(ev['afterprint'])} · 인쇄 중 mq change {[(x['matches'], x['docW']) for x in ev['mq']]}"
                    for k, cid in (("01", "dailyChart"), ("06", "rankChart")):
                        if not ok:
                            break
                        full_h, fold_h = n * row[k] + padpx[k], kv[k] * row[k] + padpx[k]   # 인쇄 = 전 기간(높이 캡) · 뒤 = 처음(접힘)
                        b0, a0 = bp[cid], apv[cid]
                        ok = (b0["idx"] == "y" and b0["n"] == n and b0["h"] <= printmax + 0.5 and abs(b0["h"] - min(full_h, printmax)) < 0.6
                              and a0["idx"] == "y" and a0["n"] == kv[k] and abs(a0["h"] - fold_h) < 0.6
                              and N["m1"][k]["indexAxis"] == "y" and abs(N["m1"][k]["contH"] - fold_h) < 0.6 and same_view(N["m1"][k], N["m0"][k]))
                        det += (f" | {k}: beforeprint {b0['idx']} 날짜 {b0['n']}(= {n}) 높이 {b0['h']}(= min({full_h}, {printmax})) 비트맵 {b0['bitmap']} · "
                                f"afterprint {a0['idx']} 날짜 {a0['n']}(= {kv[k]}) 높이 {a0['h']}(= {fold_h}) · "
                                f"뒤 상태 {N['m1'][k]['indexAxis']} {N['m1'][k]['contH']} 라벨 {N['m1'][k]['dl']} · 처음과 같음 {same_view(N['m1'][k], N['m0'][k])}")
                    run.check(f"인쇄 {w} 이벤트(전 기간 · 높이 캡 · 뒤 접힘 복원)", ok and not N["errs"], det + f" · pageerror {len(N['errs'])}")
                    rows = {"01": [(labels[i], f"{R['01']['노출'][i]:,}", f"{R['01']['총비용'][i]:,}원") for i in range(n)],
                            "06": [(labels[i], f"{R['06']['rankChart'][i]:.2f}") for i in range(n)]}
                    for k, cid in (("01", "dailyChart"), ("06", "rankChart")):
                        # 벡터(글자 = PDF 텍스트): 한 쪽에 n 행 전부·최신 위 / 비트맵: beforeprint 캔버스 비트맵과 같은 크기 이미지가 한 번·클립 없이·그려진 픽셀 > 0
                        vec = pdf_row_pages(N["pdf"], rows[k])
                        size = bp[cid]["bitmap"] if bp else None
                        imgs = [im for im in N["imgs"] if size and im["size"] == size]
                        vec_ok = print_rows_ok(vec, n)
                        img_ok = (len(imgs) == 1 and imgs[0]["vis_w"] >= 0.999 and imgs[0]["vis_h"] >= 0.999 and isinstance(imgs[0]["drawn"], int) and imgs[0]["drawn"] > 0)
                        ok = (vec_ok or img_ok) and not (vec and imgs)
                        run.check(f"인쇄 {w} {k} PDF 한 쪽 안·누락 0", ok,
                                  f"PDF {N['pages']}쪽 · 벡터 행 {({p: len(v) for p, v in vec.items()}) or 0}/{n}{'(최신 위 순서)' if vec_ok else ''} · "
                                  f"비트맵 {size} 이미지 {len(imgs)}"
                                  + (f"({imgs[0]['page']}쪽 · 보이는 비율 {imgs[0]['vis_w']}×{imgs[0]['vis_h']} · 그려진 픽셀 {imgs[0]['drawn']})" if imgs else "")
                                  + f" → {'벡터' if vec_ok else '비트맵' if img_ok else '못 찾음'}")
                else:
                    big = [im for im in N["imgs"] if im["size"][0] == minwidth]
                    det = f"PDF {N['pages']}쪽 · 폭 {minwidth} 캔버스 이미지 {[(x['size'], x['page'], x['vis_w'], x['vis_h']) for x in big]}"
                    ok = not N["errs"] and len(big) == 2
                    if "base" in res:
                        imgs_new = list(N["imgs"])
                        wk_out = tr_k_all and wsize and next((x for x in imgs_new if x["size"] == wsize), None)   # 판 K 전환 — 새 판의 요일 캔버스 이미지 하나만 더해져야
                        if wk_out:
                            imgs_new.remove(wk_out)
                        sig_new, sig_old = pdf_signature(imgs_new), pdf_signature(res["base"]["imgs"])
                        pl = place_size(res["base"]["m0"]["page"]) if not place_size(N["m0"]["page"]) else None   # 판 I 전환 — 직전 배포본 placementChart 이미지 하나만 빠져야
                        want = [e for e in sig_old if not ((e[0], e[1]) == pl and e[2] == 1)] if pl else sig_old
                        ok = ok and sig_new == want and (not pl or len(want) == len(sig_old) - 1)
                        det += (f" · 이미지 구성 기준과 {'같음' if sig_new == want else '다름 새 ' + str(sig_new) + ' / 기준 ' + str(want)}"
                                + (f"(판 I 전환 — 기준에서 placementChart {pl[0]}×{pl[1]} 하나 뺌)" if pl else "")
                                + (f"(판 K 전환 — 새 판에서 요일 캔버스 {wsize[0]}×{wsize[1]} 이미지 하나 뺌)" if wk_out else ""))
                        ok = ok and (not tr_k_all or bool(wk_out))
                    else:
                        det += " · --base 없음 — 기준 대조 생략"
                    run.check(f"인쇄 {w} PC PDF = 기준", ok, det + f" · pageerror {len(N['errs'])}")
            b.close()
            if out and a.base:
                print(f"전후 비교: {write_compare(out, a.html, a.base, widths, maxpx, hts)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)   # 짧은 사본·(--out 없을 때) PDF — --out 이 있으면 PDF 는 거기에 있다
    run.check("외부 요청", not run.blocked and len(run.allowed) == len(CDN_ALLOW),
              f"허용 {len(run.allowed)} · 차단 {len(run.blocked)}" + (f" {sorted(set(run.blocked))}" if run.blocked else ""))
    print(f"외부 요청 허용 {len(run.allowed)} · 차단 {len(run.blocked)}")
    if out:
        print(f"캡처·PDF: {os.path.abspath(out)}")
    print(f"chart_check: PASS {run.n_pass} / FAIL {len(run.fails)}" + (f" — 실패 {run.fails}" if run.fails else " — 전부 통과"))
    return 1 if run.fails else 0


if __name__ == "__main__":
    sys.exit(main())
