#!/usr/bin/env python3
"""scripts/narrate.py 시험(개선 U3 — 2026-12-11).

계산
  ① 회귀 3쌍 — 운영 12/8 · 12/10 · 12/11 입력(compute 사본 R · 지난 회차 P) + 그 회차 META → 26자리(blocks 25 + 12-3)가 배포본 글과 바이트 같음
     (fixtures/narr_1208.json · narr_1210.json · narr_1211.json — 배포 커밋 0e37a78 · 9c5269a · a81f3e4 의 서술 표지 안쪽)
     12/8 = 총비용 1위 파워링크 그룹이 바뀐 날(노원산전 → 노원역) — 04-desc 끝 "비교 그룹 바뀜"(검증 회차 1 막음 1)
  ② 우회 없이 '조건 도달'(06 카드 · 12-2) · '절반 이하'(04-desc) 갈래가 나옴 · blocks 는 입력을 바꾸지 않음
흐름
  ③ 모르는 상태에서는 글 없이 멈춤(NarrateStop) — 카드 그룹 바뀜 · '전부 절반 이하' 깨짐(1위 그룹이 바뀐 날 포함) · 조건 미달(30회 이상인 날 2일 미만)
     (+ 11번 플레이스 행 있음 · 표지 이름이 맞지 않음 — rep_all)
  ④ narrate import 에 부작용 0 — 출력 0 · 파일 쓰기 0 · leads · place import 0
실행: "$PY" tests/test_narrate.py
"""
import copy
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
import narrate as N  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass


def fixture(mmdd):
    with open(os.path.join(HERE, "fixtures", f"narr_{mmdd}.json"), encoding="utf-8") as f:
        return json.load(f)


def texts(fx):
    T = N.blocks(fx["R"], N.prev_from_compute(fx["P"]), fx["meta"])
    T.update(N.ledger_rows(fx["R"]))
    return T


class Regression(unittest.TestCase):
    """① 계산 — 배포본 글과 바이트 같음."""

    def check(self, mmdd, md, days, tail):
        fx = fixture(mmdd)
        T = texts(fx)
        exp = fx["expected"]
        self.assertEqual(len(exp), 26)
        self.assertEqual(sorted(T), sorted(exp))
        for k in exp:
            self.assertEqual(T[k], exp[k], k)
        g = fx["meta"]["promo_group"]
        # ② 조건 도달 · 절반 이하 갈래(옛 틀은 deepcopy 로 30회 이상인 날을 하루로 속이고 세 자리를 덮어썼다)
        self.assertIn(f"{md}까지 하루 노출 30회 이상인 날 ", T[f"06-card-{g}"])
        self.assertIn(f"{days}로 승격 조건에 닿아 있음", T[f"06-card-{g}"])
        self.assertTrue(T["12-2"].startswith('<span class="tag tag-mint">조건 도달</span>'))
        self.assertTrue(T["04-desc"].startswith(f"파워링크 CPC가 플레이스의 절반 이하 — {md}까지 격차 "))
        self.assertTrue(T["04-desc"].endswith(f"배, {tail}"), T["04-desc"])
        self.assertNotIn("1/3", T["04-desc"])

    def test_1208_group_changed(self):
        # 총비용 1위 파워링크 그룹이 바뀐 날(P 노원산전 → R 노원역) — 운영 n1208 · n1021 꼴, 방향어 없이
        fx = fixture("1208")
        self.assertNotEqual(fx["P"]["04"]["rows"][1]["그룹"], fx["R"]["04"]["rows"][1]["그룹"])
        self.check("1208", "12/7", "17일", "비교 그룹 바뀜")
        self.assertEqual(texts(fx)["04-desc"], "파워링크 CPC가 플레이스의 절반 이하 — 12/7까지 격차 2.57 → 3.40배, 비교 그룹 바뀜")

    def test_1210(self):
        self.check("1210", "12/9", "19일", "그대로")       # 1위 노원역 그대로 · 3.39 → 3.39

    def test_1211(self):
        self.check("1211", "12/10", "20일", "줄어듦")      # 1위 노원역 그대로 · 3.39 → 3.37

    def test_group_changed_synthetic(self):
        # 12/11 입력에서 지난 회차 1위 그룹 이름만 바꿈 → 방향어 대신 "비교 그룹 바뀜"(그 밖 25자리는 그대로)
        fx = fixture("1211")
        P = copy.deepcopy(fx["P"])
        P["04"]["rows"][1]["그룹"], P["04"]["rows"][2]["그룹"] = P["04"]["rows"][2]["그룹"], P["04"]["rows"][1]["그룹"]
        T = N.blocks(fx["R"], N.prev_from_compute(P), fx["meta"])
        self.assertEqual(T["04-desc"], "파워링크 CPC가 플레이스의 절반 이하 — 12/10까지 격차 3.39 → 3.37배, 비교 그룹 바뀜")
        for k in T:
            if k != "04-desc":
                self.assertEqual(T[k], fx["expected"][k], k)

    def test_input_untouched(self):
        fx = fixture("1211")
        before = json.dumps([fx["R"], fx["P"], fx["meta"]], ensure_ascii=False, sort_keys=True)
        texts(fx)
        self.assertEqual(json.dumps([fx["R"], fx["P"], fx["meta"]], ensure_ascii=False, sort_keys=True), before)

    def test_rep_all_round_trip(self):
        # 표지 26 + 고정 1 을 가진 작은 문서 → rep_all 이 표지 안쪽만 바꾼다(고정은 keep_fixed 로 그대로)
        fx = fixture("1211")
        T = texts(fx)
        h = "".join(f"<p><!-- n:{k}:매회차 -->옛 글<!-- /n --></p>\n" for k in T) + "<p><!-- n:04-foot:고정 -->고정 글<!-- /n --></p>\n"
        T2 = dict(T)
        T2["04-foot"] = N.body(h, "04-foot")
        out = N.rep_all(h, T2)
        self.assertEqual(sorted(N.names(out)), sorted(N.names(h)))
        for k in T:
            self.assertEqual(N.body(out, k), T[k])
        self.assertEqual(N.body(out, "04-foot"), "고정 글")


class Stops(unittest.TestCase):
    """③ 흐름 — 모르는 상태에서는 글 없이 멈춤."""

    def setUp(self):
        self.fx = fixture("1211")
        self.R = copy.deepcopy(self.fx["R"])
        self.prev = N.prev_from_compute(self.fx["P"])
        self.meta = self.fx["meta"]

    def stop(self, word):
        with self.assertRaises(N.NarrateStop) as cm:
            N.blocks(self.R, self.prev, self.meta)
        self.assertIn(word, str(cm.exception))

    def test_card_group_changed(self):
        self.R["06"]["카드"]["새그룹필라테스"] = {"순위": 2.0}
        self.stop("06 카드 그룹")

    def test_card_group_replaced(self):
        v = self.R["06"]["카드"].pop("상계동필라테스")
        self.R["06"]["카드"]["다른그룹필라테스"] = v
        self.stop("06 카드 그룹")

    def test_half_rule_broken(self):
        pl = self.R["04"]["rows"][0]["CPC"]
        self.R["04"]["rows"][-1]["CPC"] = pl // 2 + 1        # 파워링크 그룹 하나가 절반을 넘음
        self.stop("절반 이하")

    def test_half_rule_broken_group_changed(self):
        # 1위 그룹이 바뀐 날이라도 '전부 절반 이하' 가 깨지면 그대로 멈춤
        fx = fixture("1208")
        R = copy.deepcopy(fx["R"])
        R["04"]["rows"][-1]["CPC"] = R["04"]["rows"][0]["CPC"] // 2 + 1
        with self.assertRaises(N.NarrateStop) as cm:
            N.blocks(R, N.prev_from_compute(fx["P"]), fx["meta"])
        self.assertIn("절반 이하", str(cm.exception))

    def test_half_rule_edge_ok(self):
        pl = self.R["04"]["rows"][0]["CPC"]
        self.R["04"]["rows"][-1]["CPC"] = pl // 2              # 정확히 절반(×2 ≤ 플레이스)은 갈래 안
        T = N.blocks(self.R, self.prev, self.meta)
        self.assertIn("절반 이하", T["04-desc"])

    def test_condition_not_reached(self):
        g = self.meta["promo_group"]
        for days in ([], ["10/30"]):
            self.R["06"]["카드30회이상일"][g] = days
            self.stop("조건 미달")

    def test_place_rows(self):
        import place
        orig = place.rows_html
        place.rows_html = lambda R: ["행"]
        try:
            with self.assertRaises(N.NarrateStop) as cm:
                N.ledger_rows(self.R)
            self.assertIn("플레이스 행", str(cm.exception))
        finally:
            place.rows_html = orig

    def test_rep_all_mismatch(self):
        h = "<!-- n:01-desc:매회차 -->옛<!-- /n -->"
        with self.assertRaises(N.NarrateStop):
            N.rep_all(h, {"01-desc": "새", "01-rank": "남는 글"})
        with self.assertRaises(N.NarrateStop):
            N.rep_all(h + h, {"01-desc": "새"})               # 같은 표지 둘


class ImportClean(unittest.TestCase):
    """④ 흐름 — import 부작용 0."""

    def test_import(self):
        before = sorted(os.listdir(SCRIPTS))
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, PYTHONPATH=SCRIPTS, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
            code = ("import sys\nimport narrate\n"
                    "sys.exit(3 if ('leads' in sys.modules or 'place' in sys.modules) else 0)\n")
            p = subprocess.run([sys.executable, "-B", "-c", code], cwd=tmp, env=env, capture_output=True)
            self.assertEqual(p.returncode, 0, p.stderr.decode("utf-8", "replace"))
            self.assertEqual((p.stdout, p.stderr), (b"", b""))
            self.assertEqual(os.listdir(tmp), [])
        self.assertEqual(sorted(os.listdir(SCRIPTS)), before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
