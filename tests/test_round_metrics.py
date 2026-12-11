#!/usr/bin/env python3
"""scripts/round_metrics.py 시험(계산) — 가짜 기록 fixture 둘(옛 꼴 · 새 꼴 효율 줄)과 창 인자.

① 열 값(옛 꼴 · 새 꼴 · 2026-12-11 기록 판 64d7fc1 — git 에 그 커밋이 있을 때만)
② 값을 못 찾은 열 = '못 잼'(조용한 0 금지) — 효율 줄 없음 · 답 대기 분 없음 · 창 안 회차 0 · 그 항목이 적힌 회차 0
③ 옛 꼴 · 새 꼴 효율 줄을 둘 다 읽음(한 파일에 섞여도)
④ 도구는 파일을 쓰지 않음 · CLI 종료 코드(날짜 꼴 틀림 2 · 파일 없음 1)
실행: "$PY" tests/test_round_metrics.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPT = os.path.join(ROOT, "scripts", "round_metrics.py")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import round_metrics as rm  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass

OLD = os.path.join(HERE, "fixtures", "metrics_old.md")
NEW = os.path.join(HERE, "fixtures", "metrics_new.md")
BASELINE_COMMIT = "64d7fc1"  # 2026-12-11 개선 탐색 기준선이 든 main 판(9/30 ~ 12/11 · 82회차)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def table(text, since=None, until=None):
    rows, _detail, _rs = rm.measure(text, since, until)
    return rows


def val(rows, prefix):
    hit = [v for k, v in rows if k.startswith(prefix)]
    assert len(hit) == 1, (prefix, [k for k, _ in rows])
    return hit[0]


class ParseUnits(unittest.TestCase):
    def test_p90_nearest_rank(self):
        self.assertEqual(rm.p90(list(range(1, 11))), 9)       # ceil(0.9·10) = 9번째
        self.assertEqual(rm.p90(list(range(1, 78))), 70)      # ceil(0.9·77) = 70번째(1절 77회차 셈)
        self.assertEqual(rm.p90([5]), 5)

    def test_wait_forms(self):
        cases = {
            " 벽시계 약 13분(02:52~03:05, 사용자 답 대기 약 1분) · 도구 호출 약 32회": 1,
            " 벽시계 약 13시간 20분(06:50~20:10, 사용자 답 대기 약 13시간 — 실작업 약 30분) · ": 780,
            " 벽시계 약 11분(07:42~07:53, 사용자 답 대기 1분 미만) · ": 0,
            " 벽시계 약 60분(21:32~22:32, 수집 약 1분·사용자 답 대기 2번(보류 멈춤 뒤 약 48분) 포함) · ": 48,
            " 벽시계 약 15분(15:10~15:25, 사용자 답 대기 약 3분 포함) · ": 3,
            " 벽시계 약 12분(06:51~07:03, 사용자 답 대기 포함) · ": None,
            " 벽시계 12분(06:51~07:03) · 답 대기 0분 · 도구 호출 45회": 0,
            " 벽시계 12분(06:51~07:03) · 답 대기 약 4분 · 도구 호출 45회": 4,
        }
        for bold, want in cases.items():
            self.assertEqual(rm.parse_wait(bold), want, bold)

    def test_efficiency_line_both_forms(self):
        old = rm.parse_efficiency(["**효율: 벽시계 약 13시간 20분(06:50~20:10, 사용자 답 대기 약 13시간 — 실작업 약 30분) · 도구 호출 약 40회 · 즉석 코드 약 200행**"])
        self.assertEqual((old["wall"], old["wait"], old["tools"], old["code"], old["new_form"]), (800, 780, 40, 200, False))
        new = rm.parse_efficiency(["**효율: 벽시계 12분(06:51~07:03) · 답 대기 3분 · 도구 호출 45회 · 즉석 코드 230행**"
                                   "(work 스크립트 152 · 판단 파일 0 · 그 밖 78 — 갈래: 그룹 판정 15 · 경쟁사 증감·이름 조회 30 · 값 뽑기 28 · 선례 조회 5)"])
        self.assertEqual((new["wall"], new["wait"], new["tools"], new["code"], new["new_form"]), (12, 3, 45, 230, True))
        self.assertEqual(new["branches"], {"서술 스크립트": 152, "그룹 판정": 15, "경쟁사 증감과 이름 조회": 30, "값 뽑기": 28, "선례 조회": 5})

    def test_old_branches_nested_parens(self):
        b = rm.parse_branches("(그룹 판정 12 · 경쟁사 증감·지켜보던 이름 30 · 선례 조회(registry·판정 이력·n1021) 20 · 서술·기록용 값 뽑기 45 · "
                              "n1208 만들기 약 165(n1207.py 꼴 + n1021 cpc_item·n1205 days30 꼴) — narr_lib 재사용)")
        self.assertEqual(b, {"그룹 판정": 12, "경쟁사 증감과 이름 조회": 30, "선례 조회": 20, "값 뽑기": 45, "서술 스크립트": 165})
        b = rm.parse_branches("(그룹 판정·경쟁사 증감·첫 등장 25 · 후보·상호 선례 조회 25 · 서술용 값 뽑기 25 · 서술 스크립트 `work/n1201.py` 약 145(n1130.py 꼴) — narr_lib 재사용)")
        self.assertEqual(b, {"그룹 판정": 25, "선례 조회": 25, "값 뽑기": 25, "서술 스크립트": 145})
        self.assertIsNone(rm.parse_branches(""))


class OldForm(unittest.TestCase):
    rows = table(read(OLD))

    def test_counts_and_efficiency(self):
        r = self.rows
        self.assertEqual(val(r, "운영 회차 수"), "4(데이터 회차 3 · 2-1 같음 다시 적용 1) · 효율 줄 있는 회차 3(새 꼴 0)")
        self.assertTrue(val(r, "벽시계").startswith("12분 / 65분(벽시계 적힌 회차 3) · 데이터 회차 38.5분 / 65분"))
        self.assertTrue(val(r, "〃 사용자 답 대기 뺀 값").startswith("12분 / 15분(답 대기 분이 적힌 1회차만 뺌"))
        self.assertTrue(val(r, "도구 호출").startswith("30회 / 40회(적힌 회차 3"))
        self.assertTrue(val(r, "즉석 코드 행").startswith("150행 / 200행(적힌 데이터 회차 2)"))
        self.assertTrue(val(r, "〃 갈래별").startswith(
            "서술 스크립트 107.5(2) · 그룹 판정 12.5(2) · 경쟁사 증감과 이름 조회 15(1) · 값 뽑기 12.5(1) · 선례 조회 2.5(1) — 10-05 ~ 10-06 2회차"))
        self.assertTrue(val(r, "사용자 답 대기 10분 이상").startswith("적힌 것 1(10-06)"))

    def test_kinds(self):
        r = self.rows
        self.assertEqual(val(r, "수집 실패"), "본 수집 1(10-06) · 변경이력 1(10-06) · 성별 · 연령대 0")  # 10-08 '다음에 볼 것'의 지난 실패는 안 셈
        self.assertEqual(val(r, "[주의]"), "장부 확인 못 함 1 · 성별 · 연령대 합 ≠ 키워드 못 잼(적힌 회차 0) · 변경자 규칙 밖 0 · "
                                         "변경 이력 fail 못 잼(적힌 회차 0) · 쌍둥이 1 · public 다름 0 · 콘텐츠 재발 0")  # 쌍둥이 [주의] 0 은 안 셈
        self.assertEqual(val(r, "답이 오지 않은 질문"), "(5) 지난주 숫자 질문 1 · 하루예산 화면 대조 못 잼(적힌 회차 0) · 변경 이력 원인 0 · "
                                                    "상계동 차트 전환 못 잼(적힌 회차 0)")
        self.assertEqual(val(r, "'다음에 볼 것'"), "1주제(파워링크 연속 4) · 분모 = '다음에 볼 것' 줄 있는 4회차")  # 잔액 3회차는 '넘게' 아님
        self.assertTrue(val(r, "이월 줄 수").startswith("1절 3줄"))  # ### 이월 은 안 셈
        self.assertEqual(val(r, "precheck"), "1(10-06) · 서술 스크립트 다시 돌림까지 1회차")
        self.assertEqual(val(r, "last-audit.md 바이트"), f"{len(read(OLD).encode('utf-8')):,}B({read(OLD).count(chr(10))}줄)")

    def test_columns_in_1section_order(self):
        # 1절 표 20행 이름 · 차례 그대로(창에 묶인 두 이름만 창과 무관한 이름 — 갈래별 · 구간 중앙값)
        want = ["운영 회차 수", "벽시계 중앙값 / 90%선", "〃 사용자 답 대기 뺀 값", "구간 중앙값(커밋 시각)",
                "도구 호출 중앙값 / 90%선", "즉석 코드 행 중앙값 / 90%선(데이터 회차)", "〃 갈래별(최근 데이터 회차 10개 · 중앙값)",
                "사용자 답 대기 10분 이상 회차", "매 회차 읽게 한 규칙 문서 바이트 합", "last-audit.md 바이트",
                "운영 회차 절 한 개 바이트(중앙값)", "배포 작업본 '확인 못 함' 수", "수집 실패 종류별 회차", "추가 수집 걸린 시간(시작 ~ 끝)",
                "[주의] 종류별 회차", "답이 오지 않은 질문 종류별 회차", "'다음에 볼 것' 3회차 넘게 되풀이된 항목",
                "이월 줄 수(## 이월 절)", "precheck 를 다시 돌린 회차", "저장소 밖에 쌓이는 파일 수"]
        self.assertEqual([k for k, _ in self.rows], want)
        self.assertEqual([k for k, _ in table("")], want)  # 전부 못 잼이어도 같은 차례

    def test_outside_columns_say_how(self):
        for name in ("구간 중앙값", "매 회차 읽게 한 규칙 문서", "배포 작업본 '확인 못 함'", "추가 수집 걸린 시간", "저장소 밖에 쌓이는"):
            self.assertTrue(val(self.rows, name).startswith("도구 밖 — 재는 법: "), name)


class NewForm(unittest.TestCase):
    rows = table(read(NEW))

    def test_new_and_old_lines_in_one_file(self):
        r = self.rows
        self.assertEqual(val(r, "운영 회차 수"), "3(데이터 회차 3 · 2-1 같음 다시 적용 0) · 효율 줄 있는 회차 3(새 꼴 2)")
        self.assertTrue(val(r, "벽시계").startswith("12분 / 20분(벽시계 적힌 회차 3)"))
        self.assertTrue(val(r, "〃 사용자 답 대기 뺀 값").startswith("9분 / 9분(답 대기 분이 적힌 3회차만 뺌"))
        self.assertTrue(val(r, "도구 호출").startswith("40회 / 45회(적힌 회차 3"))
        self.assertTrue(val(r, "즉석 코드 행").startswith("230행 / 240행(적힌 데이터 회차 3)"))
        # 새 꼴: 서술 = work 스크립트 + 판단 파일 · '선례 조회 0' 처럼 0 으로 적힌 갈래는 적힌 회차로 센다
        self.assertTrue(val(r, "〃 갈래별").startswith(
            "서술 스크립트 150(3) · 그룹 판정 15(3) · 경쟁사 증감과 이름 조회 20(2) · 값 뽑기 20(2) · 선례 조회 0(2) — 12-12 ~ 12-14 3회차"))
        self.assertTrue(val(r, "사용자 답 대기 10분 이상").startswith("적힌 것 1(12-13) · 분모 = 답 대기 분이 적힌 3회차"))
        self.assertEqual(val(r, "'다음에 볼 것'"), "0주제(3회차 넘은 주제 없음) · 분모 = '다음에 볼 것' 줄 있는 3회차")


class NotMeasured(unittest.TestCase):
    EFF_COLS = ("벽시계", "〃 사용자 답 대기 뺀 값", "도구 호출", "즉석 코드 행", "〃 갈래별", "사용자 답 대기 10분 이상")

    def test_round_without_efficiency_line(self):
        r = table(read(OLD), "2026-10-08", "2026-10-08")
        self.assertTrue(val(r, "운영 회차 수").startswith("1(데이터 회차 1 · 2-1 같음 다시 적용 0) · 효율 줄 있는 회차 0"))
        for col in self.EFF_COLS:
            self.assertTrue(val(r, col).startswith("못 잼("), (col, val(r, col)))

    def test_wait_not_written(self):
        r = table(read(OLD), "2026-10-05", "2026-10-05")  # '사용자 답 대기 포함' — 분 없음
        self.assertTrue(val(r, "벽시계").startswith("12분 / 12분"))
        self.assertEqual(val(r, "〃 사용자 답 대기 뺀 값"), "못 잼(답 대기 분이 적힌 회차 0)")
        self.assertEqual(val(r, "사용자 답 대기 10분 이상"), "못 잼(답 대기 분이 적힌 회차 0)")

    def test_empty_window(self):
        r = table(read(OLD), "2027-01-01", None)
        for col in ("운영 회차 수", "운영 회차 절", "'다음에 볼 것'", "precheck") + self.EFF_COLS:
            self.assertTrue(val(r, col).startswith("못 잼("), (col, val(r, col)))
        for col in ("수집 실패", "[주의]", "답이 오지 않은 질문"):
            self.assertNotRegex(val(r, col), r"\D0(?: ·|$)", col)  # 종류마다 '못 잼(적힌 회차 0)' — 숫자 0 이 아님
        self.assertRegex(val(r, "last-audit.md 바이트"), r"^[\d,]+B\(")  # 파일 전체 열은 창과 무관

    def test_no_audit_sections(self):
        r = table("# 빈 기록\n\n그냥 글.\n")
        self.assertTrue(val(r, "이월 줄 수").startswith("못 잼("))
        self.assertTrue(val(r, "운영 회차 수").startswith("못 잼("))


class Window(unittest.TestCase):
    def test_since_until_inclusive(self):
        r = table(read(OLD), "2026-10-06", "2026-10-07")
        self.assertTrue(val(r, "운영 회차 수").startswith("2(데이터 회차 1 · 2-1 같음 다시 적용 1)"))
        self.assertEqual(val(r, "수집 실패"), "본 수집 1(10-06) · 변경이력 1(10-06) · 성별 · 연령대 0")
        r = table(read(OLD), "2026-10-07", None)
        self.assertEqual(val(r, "수집 실패"), "본 수집 0 · 변경이력 0 · 성별 · 연령대 0")
        self.assertTrue(val(r, "이월 줄 수").startswith("1절 3줄"))  # 창과 무관

    def test_cli_window_and_no_writes(self):
        with tempfile.TemporaryDirectory() as d:
            audit = os.path.join(d, "last-audit.md")
            shutil.copyfile(OLD, audit)
            before = sorted(os.listdir(d)), os.path.getmtime(audit)
            p = subprocess.run([sys.executable, SCRIPT, "--audit", audit, "--since", "2026-10-06", "--until", "2026-10-06", "--detail"],
                               cwd=d, capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("| 열 | 값 |", p.stdout)
            self.assertIn("· 창 2026-10-06 ~ 2026-10-06 · 운영 회차 1", p.stdout)
            self.assertIn("- 수집 실패 · 본 수집: 1 — 10-06", p.stdout)
            self.assertEqual((sorted(os.listdir(d)), os.path.getmtime(audit)), before)  # 파일 쓰기 0

    def test_cli_errors(self):
        p = subprocess.run([sys.executable, SCRIPT, "--audit", OLD, "--since", "2026-13-01"], capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 2)
        p = subprocess.run([sys.executable, SCRIPT, "--audit", OLD, "--since", "2026-10-08", "--until", "2026-10-05"], capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 2)
        p = subprocess.run([sys.executable, SCRIPT, "--audit", os.path.join(HERE, "fixtures", "없는파일.md")], capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 1)
        self.assertIn("[FAIL] 기록 파일을 못 읽음", p.stderr)


def baseline_text():
    try:
        p = subprocess.run(["git", "-C", ROOT, "show", f"{BASELINE_COMMIT}:audit/last-audit.md"], capture_output=True)
    except OSError:
        return None
    return p.stdout.decode("utf-8") if p.returncode == 0 else None


@unittest.skipUnless(baseline_text(), f"git 에 {BASELINE_COMMIT} 이 없음(얕은 clone 등)")
class Baseline1211(unittest.TestCase):
    """① 첫 기준선(1절)과 이어짐 — 기록 원문으로 판정한 값(1절과 다른 열은 U6 구현 기록 절의 리허설 표가 까닭)."""
    rows = table(baseline_text() or "", None, "2026-12-11")

    def test_values(self):
        r = self.rows
        self.assertEqual(val(r, "운영 회차 수"), "82(데이터 회차 69 · 2-1 같음 다시 적용 13) · 효율 줄 있는 회차 77(새 꼴 0)")
        self.assertTrue(val(r, "벽시계").startswith("12분 / 26분(벽시계 적힌 회차 77) · 데이터 회차 12분 / 22분"))
        self.assertTrue(val(r, "〃 사용자 답 대기 뺀 값").startswith("12분 / 21분"))
        self.assertTrue(val(r, "도구 호출").startswith("40회 / 48회(적힌 회차 77"))
        self.assertTrue(val(r, "즉석 코드 행").startswith("212.5행 / 250행"))
        self.assertTrue(val(r, "〃 갈래별").startswith(
            "서술 스크립트 145(10) · 그룹 판정 15(10) · 경쟁사 증감과 이름 조회 30(9) · 값 뽑기 27.5(10) · 선례 조회 5(6) — 12-01 ~ 12-11 10회차"))
        self.assertTrue(val(r, "사용자 답 대기 10분 이상").startswith("적힌 것 6(11-26 · 11-25 · 11-23 · 11-10 · 10-27 · 10-23)"))
        self.assertIn("2026-11 10.6KB(10) → 2026-12 13.7KB(10)", val(r, "운영 회차 절"))
        self.assertEqual(val(r, "수집 실패"), "본 수집 1(10-29) · 변경이력 6(11-30 · 12-02 · 12-03 · 12-05 · 12-07 · 12-11) · 성별 · 연령대 0")
        self.assertTrue(val(r, "[주의]").startswith("장부 확인 못 함 68 · "))
        self.assertIn("변경자 규칙 밖 35 · 변경 이력 fail 6 · 쌍둥이 4 · public 다름 0 · 콘텐츠 재발 0", val(r, "[주의]"))
        self.assertTrue(val(r, "답이 오지 않은 질문").startswith("(5) 지난주 숫자 질문 69 · "))
        self.assertIn("변경 이력 원인 3", val(r, "답이 오지 않은 질문"))
        self.assertTrue(val(r, "'다음에 볼 것'").startswith("12주제("))
        self.assertTrue(val(r, "이월 줄 수").startswith("11절 88줄"))
        self.assertTrue(val(r, "precheck").startswith("4(10-01 · 10-06 · 10-14 · 11-14)"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
