#!/usr/bin/env python3
"""scripts/digest.py 시험(개선 U4 줄인 판 — 2026-12-28). 이름은 전부 가짜(운영 표 사본 0), 임시 폴더에 작은 입력을 만들어 돌린다.

계산
  ① 집계 기간 읽기 — 해 넘김 · 1년 넘음 · 꼴이 다르면 멈춤
  ② 창 — 하루 · 이틀치 · 달 넘김 · 해 넘김(12/31 → 1/1), 창 안 합과 클릭 있는 검색어
  ③ '가' 값 — 지난 → 이번 · 줄 없는 날 = 0 · 경쟁사표 바뀐 이름 · 클릭1 목록 증감
  ④ '다시 나옴' 고르기 — 보류 / 종결 / 이력 없음 / 등록됨 / 경쟁사 · 금지 패턴 / 첫 등장, 끝 줄 합 = 창 안 이름 수
  ⑤ 딱 맞음과 일부 맞음 — 짧은 일반 이름이 남의 보류 줄로 맨 위에 오지 않음
  ⑥ 최근 줄 고르기 — 표 순서가 섞여도 · 해가 바뀌어도 · 같은 날이면 보류 · '그대로' 줄은 앞 판정(12-24 "그대로 · 종결 유지" 꼴)
흐름
  ⑦ 파일 쓰기 0 · 네트워크 0 · 키 파일 안 읽음(감사 훅으로 열린 파일과 소켓을 셈)
  ⑧ 입력이 없거나 꼴이 다르면 한 줄로 멈춤(traceback 0 · exit 1) · '나' 만 실패하면 '가' 는 찍음
실행: "$PY" tests/test_digest.py
"""
import contextlib
import copy
import datetime as dt
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)
import digest as D  # noqa: E402
import exclusions as ex  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass

START = dt.date(2026, 8, 26)
RIVAL = ex.CFG["competitors"][0]           # 진짜 config 의 경쟁사 하나(이름을 시험에 적지 않는다)
BANNED = ex.EX["never_exclude_patterns"][0]
HEAD = "| 후보 | 판정 | 근거 | 일자 |\n|---|---|---|---|\n"


def compute(end, **over):
    """compute.json 가운데 digest 가 읽는 자리만."""
    n = (end - START).days + 1
    X = {"masthead": f"{START:%Y.%m.%d} — {end:%m.%d} ({n}일)",
         "01": {"표5": [{"날짜": f"{end:%m/%d}", "노출": 100 + n, "클릭": 3, "CTR": 2.91, "hl": False, "CPC": 500}],
                "요일": {"노출": [1, 2, 3, 4, 5, 6, 7], "클릭": [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]}, "플레이스누적가중순위": 3.24},
         "02": {"플레이스비중": 91.8}, "03": {"rows": [{"날짜": "a", "플레이스": [1, 2, 3], "파워링크": [4, 5, 6], "합계": 5}] * 3},
         "04": {"rows": [{"유형": "플레이스", "그룹": "가그룹", "노출": 1000 + n, "CPC": 1333}, {"유형": "파워링크", "그룹": "나그룹", "노출": 10, "CPC": 408}],
                "CPC격차": 3.27, "파워링크비중": 8.2},
         "05": {"모바일비중": 76.9}, "06": {"카드30회이상일": {"나그룹": ["12/1", "12/2"]}},
         "07": {"정식표": [1, 2], "상위2비중": 45, "클릭0전체": {"개수": 9}, "경쟁사표": [{"검색어": "경쟁하나", "노출": n, "클릭": 0}, {"검색어": "경쟁둘", "노출": 7, "클릭": 1}],
                "클릭1": [{"검색어": "옛클릭"}]},
         "08": {"노원": {"노출%": 48, "클릭%": 52}}, "09": {"최다": {"시": 14, "클릭": 99}, "2위": {"시": 15, "클릭": 92}, "클릭": [8, 5], "심야": {"노출": 7609}}}
    X.update(over)
    return X


class Box:
    """임시 작업 폴더 하나 — terms = [(날짜, 검색어, 유형, 노출, 클릭, 비용)], groups = [(날짜, 그룹, 노출)]."""

    def __init__(self, tmp, prev_end, end, terms, history="", registered=(), groups=None):
        self.tmp = tmp
        os.makedirs(os.path.join(tmp, "work", "combined"))
        os.makedirs(os.path.join(tmp, "work", "c1"))
        self.prev, self.now = os.path.join(tmp, "work", "c1", "compute.json"), os.path.join(tmp, "work", "compute.json")
        self.dump(self.prev, compute(prev_end))
        self.dump(self.now, compute(end))
        self.combined = os.path.join(tmp, "work", "combined")
        self.csv("검색어", "검색어,검색 유형,일별,노출수,클릭수,총비용", [f"{k},{t},{d:%Y.%m.%d}.,{i},{c},{w}" for d, k, t, i, c, w in terms])
        self.csv("키워드", "광고그룹,일별,노출수", [f"{g},{d:%Y.%m.%d}.,{i}" for d, g, i in (groups or [(end, "가그룹", 5)])])
        self.registry, self.history = os.path.join(tmp, "registry.csv"), os.path.join(tmp, "history.md")
        self.text(self.registry, "keyword,group_id,group_name,type,status,source,registered_at,restrict_kwd_id,verified_at,note\n"
                  + "".join(f"{k},g,그룹,EXP_SEARCH,registered,api,2026-10-01,1,2026-10-01,\n" for k in registered))
        self.text(self.history, f"## 갱신 회차\n글\n\n## 경쟁사 판정 이력 (현행)\n{HEAD}| 상관없는옛이름 | 종결 | 근거 | ~09-05 |\n{history}\n## 보관 파일\n| 남의표 | 보류 | x | 12-30 |\n")

    def text(self, path, s):
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(s)

    def dump(self, path, X):
        self.text(path, json.dumps(X, ensure_ascii=False))

    def csv(self, name, head, rows):
        self.text(os.path.join(self.combined, f"{name}.csv"), "\n".join(["기간 머리", head, *rows]) + "\n")

    def argv(self, **over):
        a = dict(prev=self.prev, compute=self.now, combined=self.combined, registry=self.registry, history=self.history)
        a.update(over)
        return [x for k, v in a.items() for x in (f"--{k}", v)]

    def run(self, **over):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = D.main(self.argv(**over))
        return rc, out.getvalue()


def rows(*cells):
    return "".join(f"| {a} | {b} | 근거 | {d} |\n" for a, b, d in cells)


class Case(unittest.TestCase):
    def box(self, *a, **k):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        return Box(t.name, *a, **k)

    def judge(self, name, cells, hi=dt.date(2026, 12, 27)):
        """이력 표 글 → judge 결과."""
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "h.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write(f"{D.HISTORY_HEAD}\n{HEAD}{rows(*cells)}")
            table, bad = D.load_history(p, hi)
        self.assertEqual(bad, [])
        return D.judge(name, [(*h, D.names_in(h[2], ex.K)) for h in table], ex.K)


class Period(Case):
    """① 집계 기간."""

    def test_period(self):
        for s, end in (("2026.08.26 — 12.27 (124일)", dt.date(2026, 12, 27)), ("2026.08.26 — 01.01 (129일)", dt.date(2027, 1, 1)),
                       ("2026.08.26 — 09.01 (372일)", dt.date(2027, 9, 1)), ("2026.08.26 — 02.29 (553일)", dt.date(2028, 2, 29)),
                       ("2026.08.26 — 12.27 (123일)", dt.date(2026, 12, 27))):  # 일수 = 자료가 있는 날 수 — 빈 날이 있으면 하루 적다
            self.assertEqual(D.period(s, "x"), (START, end), s)
        for s in ("2026.08.26 ~ 12.27 (124일)", None, "2026.13.26 — 12.27 (124일)", "2026.08.26 — 13.27 (124일)"):
            with self.assertRaises(D.DigestStop):
                D.period(s, "x")


class Window(Case):
    """② 창."""

    def check(self, prev_end, end, days):
        before, terms = prev_end, []
        for i, d in enumerate([before, *days]):
            terms.append((d, "늘나오는이름", "일치", 10 + i, i, 100 * i))
        rc, out = self.box(prev_end, end, terms).run()
        self.assertEqual(rc, 0, out)
        self.assertIn(f"창 {days[0]} ~ {days[-1]}({len(days)}일)", out)
        want = " | ".join(f"{d:%m/%d} {11 + i}회·클릭 {1 + i}" for i, d in enumerate(days))
        if len(days) > 1:
            want += f" | 합 {sum(11 + i for i in range(len(days)))}회·클릭 {sum(1 + i for i in range(len(days)))}"
        self.assertIn(f"검색어 보고서 합: {want}\n", out)
        for i, d in enumerate(days):
            self.assertIn(f"{d:%m/%d} 늘나오는이름: 일치 · {11 + i} · {1 + i} · {100 * (1 + i)}", out)
        self.assertNotIn(f"{before:%m/%d} 늘나오는이름", out)       # 창 앞날은 안 섞임
        self.assertIn(f"늘나오는이름 {sum(11 + i for i in range(len(days)))}·", out.split("== 나.")[1])

    def test_one_day(self):
        self.check(dt.date(2026, 12, 26), dt.date(2026, 12, 27), [dt.date(2026, 12, 27)])

    def test_two_days(self):
        self.check(dt.date(2026, 12, 18), dt.date(2026, 12, 20), [dt.date(2026, 12, 19), dt.date(2026, 12, 20)])

    def test_month(self):
        self.check(dt.date(2026, 11, 29), dt.date(2026, 12, 1), [dt.date(2026, 11, 30), dt.date(2026, 12, 1)])

    def test_year(self):
        self.check(dt.date(2026, 12, 31), dt.date(2027, 1, 1), [dt.date(2027, 1, 1)])
        self.check(dt.date(2026, 12, 30), dt.date(2027, 1, 1), [dt.date(2026, 12, 31), dt.date(2027, 1, 1)])


class Compare(Case):
    """③ '가' 값."""

    def test_values(self):
        e = dt.date(2027, 1, 1)
        b = self.box(e - dt.timedelta(days=1), e, [(e, "이름", "일치", 1, 0, 0)],
                     groups=[(e, "가그룹", 5), (e, "가그룹", 6), (dt.date(2026, 12, 30), "가그룹", 7), (dt.date(2026, 12, 1), "멈춘그룹", 9)])
        X = compute(e)
        X["07"]["클릭1"] = [{"검색어": "새클릭"}]
        X["06"]["카드30회이상일"]["나그룹"].append("1/1")
        X["04"]["CPC격차"] = 3.1
        b.dump(b.now, X)
        rc, out = b.run()
        self.assertEqual(rc, 0, out)
        self.assertIn("12/30 · 12/31 · 01/01(줄 없는 날 = 0", out)
        self.assertIn("  가그룹: 7 · 0 · 11\n  멈춘그룹: 0 · 0 · 0\n", out)
        self.assertIn("04 플레이스 가그룹: 노출 1128 → 1129 · CPC 1333 → 1333", out)
        self.assertIn("CPC격차 3.27 → 3.1 · 플레이스비중 91.8 → 91.8 · 파워링크비중 8.2 → 8.2 · 모바일비중 76.9 → 76.9 · 08 노원 노출% 48 → 48", out)
        self.assertIn("나그룹: 2일 → 3일 · 늘어난 날 1/1 · 빠진 날 없음 · 이번 목록 12/1, 12/2, 1/1", out)
        self.assertIn("07 정식표 2 → 2 · 상위2비중 45 → 45 · 경쟁사표 2 → 2 · 클릭1 1 → 1", out)
        self.assertIn("바뀐 이름(노출·클릭): 경쟁하나 128·0 → 129·0\n", out)   # 그대로인 '경쟁둘' 은 안 찍음
        self.assertIn("클릭1 목록: + 새클릭 / − 옛클릭", out)
        self.assertIn("01 표5 지난: 날짜 12/31 노출 228 클릭 3 CTR 2.91 hl 아니오 CPC 500\n    이번: 날짜 01/01 노출 229", out)
        self.assertNotIn("04 줄 순서 바뀜", out)
        for word in ("후보", "의심", "제외할"):                             # 그룹 판정 낱말은 쓰지 않는다
            self.assertNotIn(word, out.split("01 표5")[0])

    def test_order(self):
        e = dt.date(2026, 12, 27)
        b = self.box(e - dt.timedelta(days=1), e, [(e, "이름", "일치", 1, 0, 0)])
        X = compute(e)
        X["04"]["rows"].reverse()
        b.dump(b.now, X)
        self.assertIn("04 줄 순서 바뀜: 플레이스 가그룹 > 파워링크 나그룹 → 파워링크 나그룹 > 플레이스 가그룹", b.run()[1])


class Again(Case):
    """④ 고르기 · 끝 줄 합."""

    def test_pick(self):
        e, old = dt.date(2026, 12, 27), dt.date(2026, 12, 20)
        seen = ["미뤄둔필라테스", "끝난필라테스", "처음보는말", "남의표", "막은이름", RIVAL + "점", BANNED + "센터"]
        terms = [(old, k, "확장", 7, 0, 0) for k in seen] + [(old, "창밖이름", "확장", 3, 0, 0)]
        terms += [(e, k, "확장", 2, 0, 0) for k in seen] + [(e, "미뤄둔필라테스", "일치", 4, 1, 300)]
        terms += [(e, "첫날이름", "확장", 1, 0, 0), (e, "첫날일치", "일치", 1, 0, 0), (e, "첫날클릭", "확장", 0, 1, 90), (e, "빈줄", "확장", 0, 0, 0)]
        b = self.box(e - dt.timedelta(days=1), e, terms, registered=["막은이름"],
                     history=rows(("미뤄둔필라테스(12/20 확장 7)", "보류(리포트 미언급)", "12-21"), ("끝난필라테스(12/20 7회)", "**종결(자연 소멸)**", "12-21")))
        rc, out = b.run()
        self.assertEqual(rc, 0, out)
        low = out.split("== 나.")[1]
        self.assertIn("[보류 이름 1개", low)
        self.assertIn("  ★ 미뤄둔필라테스 6·1 / 13·1 / 2026-12-20 / 12-21 보류(리포트 미언급)\n", low)
        self.assertIn("[이력 있음 1개]\n  끝난필라테스 2·0 / 9·0 / 2026-12-20 / 12-21 종결(자연 소멸)\n", low)
        self.assertIn("[이력 없음 2개]\n  남의표 2·0 / 9·0 / 2026-12-20 | 처음보는말 2·0 / 9·0 / 2026-12-20\n", low)   # 다른 절의 표는 안 읽음
        self.assertIn("창 안 이름 10개 = 보인 것 4 + 뺀 것(등록됨 1 · 금지 패턴/경쟁사 2 · 첫 등장이라 propose 몫 3)\n", low)
        self.assertIn("propose 후보에 안 오르는 이름(일치 유형이거나 클릭 있음 — 노출·클릭): 첫날일치 1·0 | 첫날클릭 0·1\n", low)
        for name in ("창밖이름", "빈줄", "막은이름", RIVAL + "점"):
            self.assertNotIn(name, low)
        self.assertNotIn("뺀 이름(등록됨", low)

    def test_held_but_excluded_is_named(self):
        """보류 이름이 금지 패턴에 걸려 빠져도 이름은 알린다."""
        e, old = dt.date(2026, 12, 27), dt.date(2026, 12, 20)
        k = f"미뤄둔{BANNED}센터"
        b = self.box(e - dt.timedelta(days=1), e, [(old, k, "확장", 1, 0, 0), (e, k, "확장", 5, 0, 0)], history=rows((k, "보류", "12-21")))
        self.assertIn(f"[주의] 뺀 이름(등록됨 · 금지 패턴/경쟁사) 가운데 판정이 보류인 것(노출·클릭): {k} 5·0\n", b.run()[1])

    def test_partial_registration_shown(self):
        """일부 그룹에만 등록된 이름은 '등록됨' 이 아니다 — 표시를 달고 보인다."""
        e, old = dt.date(2026, 12, 27), dt.date(2026, 12, 20)
        b = self.box(e - dt.timedelta(days=1), e, [(old, "반만", "확장", 1, 0, 0), (e, "반만", "확장", 5, 0, 0)], registered=["반만"])
        with open(b.registry, "a", encoding="utf-8") as f:
            f.write("반만,h,다른그룹,EXP_SEARCH,missing,api,,,,\n")
        self.assertIn("  반만 5·0 / 6·0 / 2026-12-20 [registry partial]\n", b.run()[1])

    def test_count_guard(self):
        """이름을 놓치면(합이 안 맞으면) 멈춘다 — 이름 칸이 빈 줄도 센다."""
        import pandas as pd
        e = dt.date(2026, 12, 27)
        sr = pd.DataFrame({"검색어": [None, "이름"], "검색 유형": ["확장"] * 2, "d": [e, e], "노출수": [1, 1], "클릭수": [0, 0]})
        r = D.again(sr, e, e, lambda k: "unknown", lambda k: None, [], ex.K)
        self.assertEqual((r["모두"], sorted(r["첫 등장"])), (2, ["(이름 빈칸)", "이름"]))


class Match(Case):
    """⑤ 딱 맞음과 일부 맞음."""

    def test_exact(self):
        for name, cell in (("미뤄둔필라테스", "미뤄둔필라테스(12/20 확장 1 — 업종어 5번)"), ("미뤄둔필라테스점", '미뤄둔("미뤄둔필라테스점" 12/24 확장 1)'),
                           ("미뤄둔필라테스", "남의이름(1번) · 미뤄둔필라테스(2번)"), ("미뤄둔필라테스", "묶음 계열(미뤄둔필라테스 — 업종어 3번, 12/27)"),
                           ("미뤄둔필라테스", "묶음(남의이름·미뤄둔필라테스 11/3 확장 각 1)"), ("미뤄둔필라테스", "**미뤄둔필라테스** 2"),
                           ("abc필라테스", "ABC필라테스(1번)")):
            self.assertEqual(self.judge(name, [(cell, "보류", "12-21")])[:2], ("딱 맞음", True), cell)

    def test_short_name_not_on_top(self):
        cells = [("W동네필라테스(업종어 1번 — 12/27 확장 1)", "보류(리포트 미언급)", "12-28"), ("동네필라테스가격(1번)", "경쟁사 후보 아님", "12-22")]
        kind, held, text = self.judge("동네필라테스", cells)
        self.assertEqual((kind, held), ("일부만 맞음", False))
        self.assertTrue(text.startswith("'W동네필라테스' 줄 12-28 보류"), text)   # 누구 판정인지 같이 보인다
        self.assertEqual(self.judge("없는말", cells), ("이력 없음", False, ""))
        e, old = dt.date(2026, 12, 27), dt.date(2026, 12, 20)
        b = self.box(e - dt.timedelta(days=1), e, [(old, "동네필라테스", "일치", 9, 0, 0), (e, "동네필라테스", "일치", 9, 2, 0)], history=rows(*cells))
        out = b.run()[1]
        self.assertIn("[보류 이름 0개", out)
        self.assertNotIn("★", out)
        self.assertIn("  동네필라테스 9·2 / 18·2 / 2026-12-20 / 'W동네필라테스' 줄 12-28", out)

    def test_exact_wins_over_newer_partial(self):
        cells = [("동네필라테스(1번)", "보류", "12-01"), ("W동네필라테스(1번)", "종결", "12-28")]
        self.assertEqual(self.judge("동네필라테스", cells), ("딱 맞음", True, "12-01 보류"))

    def test_mixed_verdict(self):
        self.assertTrue(self.judge("가나필라테스", [("가나필라테스 · 다라필라테스", "다라 = 종결 · 가나 = 보류 유지", "12-01")])[1])
        self.assertTrue(self.judge("가나필라테스", [("가나(1) · 가나필라테스(2)", "제외·보류 각각 유지", "12-01")])[1])
        self.assertFalse(self.judge("가나필라테스", [("가나필라테스", "재상정 안 함 — 09-09 보류 뒤 종결한 계열", "12-01")])[1])


class Latest(Case):
    """⑥ 최근 줄."""

    def test_mixed_order(self):
        a, z = ("가나필라테스", "보류", "12-28"), ("가나필라테스", "종결", "12-22")
        for cells in ([a, z], [z, a], [("가나필라테스", "채택", "~09-05"), a, z], [a, z, ("가나필라테스", "채택", "09-05 확정")]):
            self.assertEqual(self.judge("가나필라테스", cells)[1:], (True, "12-28 보류"), cells)

    def test_year(self):
        cells = [("가나필라테스", "보류(1월)", "01-02"), ("가나필라테스", "종결(12월)", "12-28")]
        for c in (cells, cells[::-1]):
            self.assertEqual(self.judge("가나필라테스", c, dt.date(2027, 1, 5))[1:], (True, "01-02 보류(1월)"))
        # 집계 끝 12/31 · 회차 날짜 1/1 — 판정 일자가 집계 끝보다 하루 늦고 해가 다르다
        self.assertEqual(self.judge("가나필라테스", [("가나필라테스", "보류", "01-01"), ("가나필라테스", "종결", "12-31")], dt.date(2026, 12, 31))[1:], (True, "01-01 보류"))
        self.assertEqual(D.dated("12-28", dt.date(2027, 1, 5)), dt.date(2026, 12, 28))
        self.assertEqual(D.dated("02-29", dt.date(2028, 3, 1)), dt.date(2028, 2, 29))
        self.assertIsNone(D.dated("날짜 없음", dt.date(2027, 1, 5)))

    def test_same_day(self):
        a, b = ("가나필라테스", "보류", "12-28"), ("가나필라테스", "채택 유지", "12-28")
        self.assertEqual(self.judge("가나필라테스", [a, b])[1:], (True, "12-28 보류"))
        self.assertEqual(self.judge("가나필라테스", [b, a])[1:], (True, "12-28 보류"))
        self.assertEqual(self.judge("가나필라테스", [("가나필라테스", "종결", "12-28"), b])[2], "12-28 채택 유지")

    def test_as_is_row(self):
        """12-24 실물 꼴 — 여러 이름을 한 줄에 '그대로 · 종결 유지' 로 적어 보류 이름이 종결로 읽히던 것(12-28 놓침)."""
        cells = [("끝난필라테스(12/23 1회) · 미뤄둔필라테스(0회 — 모두 7회 보류)", "그대로 · 종결 유지", "12-24"),
                 ("미뤄둔필라테스(12/22 확장 5 더)", "보류(리포트 미언급)", "12-23"), ("끝난필라테스(1번)", "**종결(자연 소멸)**", "12-10")]
        self.assertEqual(self.judge("미뤄둔필라테스", cells)[1:], (True, "12-24 그대로 · 종결 유지 ← 앞 판정 12-23 보류(리포트 미언급)"))
        self.assertEqual(self.judge("끝난필라테스", cells)[1:], (False, "12-24 그대로 · 종결 유지 ← 앞 판정 12-10 종결(자연 소멸)"))


HOOK = r"""
import json, os, runpy, sys
seen = {"write": [], "net": [], "read": []}
FL = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
def hook(ev, a):
    if ev == "open":
        path, mode, flags = str(a[0]), a[1], a[2]
        bad = (isinstance(mode, str) and any(c in mode for c in "wax+")) or (mode is None and isinstance(flags, int) and flags & FL)
        (seen["write"] if bad else seen["read"]).append(path)
    elif ev in ("os.mkdir", "os.rename", "os.remove", "os.rmdir", "os.truncate", "shutil.copyfile", "subprocess.Popen", "os.system"):
        seen["write"].append(ev + " " + str(a[:1]))
    elif ev.startswith(("socket.", "urllib.", "http.")):
        seen["net"].append(ev)
sys.addaudithook(hook)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(sys.argv[0]))
rc = 0
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as e:
    rc = e.code
sys.stderr.write(json.dumps([rc, seen]))
"""


class Flow(Case):
    def small(self):
        e = dt.date(2026, 12, 27)
        return self.box(e - dt.timedelta(days=1), e, [(dt.date(2026, 12, 20), "이름", "확장", 1, 0, 0), (e, "이름", "확장", 1, 0, 0)],
                        history=rows(("이름", "보류", "12-21")))

    def test_read_only(self):
        """⑦ 쓰기 0 · 네트워크 0 · 키 파일 0. PYTHONDONTWRITEBYTECODE 가 없는 자리에서도."""
        b = self.small()
        tree = lambda: sorted((os.path.join(p, f), os.path.getsize(os.path.join(p, f))) for r in (b.tmp, SCRIPTS) for p, _, fs in os.walk(r) for f in fs)  # noqa: E731
        before = tree()
        env = {k: v for k, v in os.environ.items() if k != "PYTHONDONTWRITEBYTECODE"}
        p = subprocess.run([sys.executable, "-c", HOOK, os.path.join(SCRIPTS, "digest.py"), *b.argv()], cwd=b.tmp, env=dict(env, PYTHONUTF8="1"), capture_output=True)
        rc, seen = json.loads(p.stderr.decode("utf-8").splitlines()[-1])
        self.assertEqual(rc, 0)
        self.assertIn("★ 이름 1·0", p.stdout.decode("utf-8"))
        self.assertEqual((seen["write"], seen["net"]), ([], []))
        self.assertTrue(any(x.endswith("registry.csv") for x in seen["read"]))      # 훅이 실제로 보고 있음
        self.assertEqual([x for x in seen["read"] if "keys" in os.path.basename(x).lower() or "saero-fetch" in x], [])
        self.assertEqual(tree(), before)

    def stop(self, b, *words, ga=False, **over):
        rc, out = b.run(**over)
        self.assertEqual(rc, 1, out)
        fails = [x for x in out.splitlines() if x.startswith("[FAIL] digest: ")]
        self.assertEqual(len(fails), 1, out)
        for w in words:
            self.assertIn(w, fails[0])
        self.assertNotIn("Traceback", out)
        self.assertEqual("== 가." in out, ga, out)
        if not ga:
            self.assertEqual(out.strip(), fails[0])

    def test_stops(self):
        """⑧ 어느 파일이 왜인지 한 줄."""
        b = self.small()
        none = os.path.join(b.tmp, "없음")
        self.stop(b, none, prev=none)
        self.stop(b, none, compute=none)
        self.stop(b, "키워드.csv", combined=none)
        self.stop(b, "앞이 아님", prev=b.now)                                   # 이번 회차 것을 지난 회차로 넣음
        self.stop(b, none, "registry 없음", ga=True, registry=none)
        self.stop(b, none, ga=True, history=none)
        self.stop(b, "절이 0개", ga=True, history=b.registry)
        X = compute(dt.date(2026, 12, 27))
        for path, change in ((("07", "클릭1"), "클릭1"), (("09",), "09"), (("masthead",), "masthead")):
            Y = copy.deepcopy(X)
            at = Y
            for k in path[:-1]:
                at = at[k]
            del at[path[-1]]
            b.dump(b.now, Y)
            self.stop(b, b.now, change)
        b.text(b.now, "{깨짐")
        self.stop(b, b.now, "읽지 못함")

    def test_stops_csv(self):
        b = self.small()
        b.csv("키워드", "광고그룹,일별", ["가그룹,2026.12.27."])
        self.stop(b, "키워드.csv", "열 없음: 노출수")
        b.csv("키워드", "광고그룹,일별,노출수", ["가그룹,2026.12.27.,많음"])
        self.stop(b, "키워드.csv", "숫자가 아닌 값", "노출수")
        b.csv("키워드", "광고그룹,일별,노출수", ["가그룹,12/27,1"])
        self.stop(b, "키워드.csv", "날짜 꼴")
        b.csv("키워드", "광고그룹,일별,노출수", ["가그룹,2026.12.26.,1"])          # 다른 회차의 합본
        self.stop(b, "키워드.csv", "2026-12-26", "2026-12-27")

    def test_unreadable_history_rows_are_named(self):
        b = self.small()
        with open(b.history, encoding="utf-8") as f:
            s = f.read()
        b.text(b.history, s.replace("| 이름 | 보류 |", "| 칸이셋 | 보류 | 12-21 |\n| 이름 | 보류 |"))
        rc, out = b.run()
        self.assertEqual(rc, 0, out)
        self.assertIn("못 읽은 줄 1개", out)
        self.assertIn("★ 이름", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
