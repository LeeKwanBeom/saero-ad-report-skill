#!/usr/bin/env python3
"""조회 도구(개선 U4 줄인 판 — 2026-12-28) — 회차마다 세션이 읽는 값을 한 번에 찍는다. **읽기 전용**: 파일 쓰기 0 · 네트워크 0 · 키 파일 안 읽음.

옛 꼴은 운영 `work/look<날짜>.py`(git 밖 · 날마다 지난 회차 폴더와 날짜 두 줄을 고쳐 씀)였다. 고칠 줄이 없게 창을 두 compute 의 masthead 에서 읽는다.

    "$PY" scripts/digest.py --prev work/c<N-1>/compute.json
    (기본값: --compute work/compute.json · --combined work/combined · --registry audit/exclusions.csv · --history audit/last-audit.md)

- 창 = 지난 회차 집계 끝 + 1일 ~ 이번 집계 끝(하루치 · 이틀치 · 해 넘김 모두).
- **가. 지난 회차 → 이번 회차** — look 이 찍던 값 전부. 숫자는 compute.json 의 값 그대로(반올림 · 계산을 다시 하지 않는다).
  광고그룹별 최근 3일 노출(줄이 없는 날 = 0)은 원숫자만 — 제외 그룹 후보 판정은 세션이 한다(SKILL.md "제외 그룹 판정").
- **나. 이미 본 이름이 다시 나옴** — 창 안에 노출이나 클릭이 있는 검색어 가운데 창보다 먼저 첫 등장했고, registry 에 등록돼 있지 않고,
  금지 패턴 · 경쟁사명에 안 걸리는 이름 전부. `exclusions.py propose` 는 이런 이름을 빼므로(first_seen < 창 시작) 보류해 둔 이름이 다시
  나와도 거기서는 안 보인다. 뺀 이름은 까닭별 개수를 끝 줄에 찍고, 합이 창 안 이름 수와 다르면 멈춘다.

판정 이력(last-audit "## 경쟁사 판정 이력" 표) 맞추기 — 후보 칸은 사람이 쓴 글이라 둘로 가른다:
- **딱 맞음** = 후보 칸을 `·` `,` 괄호 · 따옴표 · ` — ` 로 나눈 조각과 같음(조각이 "이름 11/6 확장 1" · "이름 2" 꼴이면 그 이름도).
- **일부만 맞음** = 이름이 후보 칸 글 안에 들어 있기만 함("필라테스노원" ⊂ "W필라테스노원") — 남의 판정일 수 있어 맨 위로 올리지 않는다.
- 가장 최근 줄 = 일자가 가장 늦은 줄. 표가 최신 위 · 아래로 섞여 있어(12-28 실물) 자리로는 못 고른다. 일자는 MM-DD 뿐이라 집계 끝 + 31일을
  넘지 않는 가장 늦은 해를 붙인다. 같은 날 여러 줄이면 보류 줄(놓치는 쪽이 비싸다), 그다음 표에서 아래 줄.
- 맨 위 '보류' = 딱 맞는 가장 최근 줄의 판정 글에 '보류' 로 시작하는 마디가 있음(마디 = `·` `/` `=` 로 나눔 — "예쁘게 = 보류 유지" 꼴).
  판정 글이 '그대로' 로 시작하면 새 판정이 아니므로("그대로 · 종결 유지" 한 줄에 보류 이름이 섞인 12-24 줄) 그 앞 판정으로 본다 — 둘 다 찍는다.

입력이 없거나 꼴이 다르면 `[FAIL] digest: <파일> — <까닭>` 한 줄 · exit 1. '나' 만 실패하면 '가' 는 찍는다.
"""
import sys

sys.dont_write_bytecode = True  # 파일 쓰기 0 — import 가 scripts/__pycache__ 도 남기지 않게

import argparse  # noqa: E402
import datetime as dt  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY_HEAD = "## 경쟁사 판정 이력"
PIECE = re.compile(r"[·,()（）\"“”'‘’]|\s—\s")
HELD = re.compile(r"(?:^|[·/=])\s*보류")
NUMERIC = ("노출수", "클릭수", "총비용")


class DigestStop(Exception):
    """입력이 없거나 꼴이 다름 — 어느 파일이 왜인지 한 줄."""


# ---------------------------------------------------------------- 입력
def load_compute(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        raise DigestStop(f"{path} — 읽지 못함({type(e).__name__})")


def period(masthead, path):
    """'2026.08.26 — 12.27 (124일)' → (시작, 끝). 끝에는 해가 없다 — 일수가 들어가는 가장 이른 해."""
    m = re.fullmatch(r"(\d{4})\.(\d\d)\.(\d\d) — (\d\d)\.(\d\d) \((\d+)일\)", str(masthead))
    if not m:
        raise DigestStop(f"{path} — masthead 꼴이 다름: {masthead!r}")
    y, mo, d, emo, ed, n = map(int, m.groups())
    try:
        start = dt.date(y, mo, d)
    except ValueError:
        raise DigestStop(f"{path} — masthead 날짜가 틀림: {masthead!r}")
    for yy in range(y, y + 9):
        try:
            end = dt.date(yy, emo, ed)
        except ValueError:  # 2/29 가 없는 해
            continue
        if (end - start).days + 1 >= n:
            return start, end
    raise DigestStop(f"{path} — masthead 날짜가 틀림: {masthead!r}")


def load_report(folder, name, cols, end):
    """합본 CSV 하나 — `d` 열(날짜)을 붙인다. 마지막 날이 집계 끝과 다르면 멈춤(다른 회차 합본을 읽으면 숫자가 조용히 틀린다)."""
    import pandas as pd
    from reportlib import read_csv
    path = os.path.join(folder, f"{name}.csv")
    try:
        df = read_csv(path)
    except Exception as e:  # 없음 · 빈 파일 · 인코딩 · 쉼표 어긋남
        raise DigestStop(f"{path} — 읽지 못함({type(e).__name__})")
    miss = [c for c in cols if c not in df.columns]
    if miss:
        raise DigestStop(f"{path} — 열 없음: {', '.join(miss)}")
    bad = [c for c in cols if c in NUMERIC and not pd.api.types.is_numeric_dtype(df[c])]
    if bad:
        raise DigestStop(f"{path} — 숫자가 아닌 값이 있음: {', '.join(bad)}")
    try:
        df["d"] = pd.to_datetime(df["일별"].astype(str).str.rstrip("."), format="%Y.%m.%d").dt.date
    except ValueError:
        raise DigestStop(f"{path} — 일별 날짜 꼴이 다름")
    last = df["d"].max() if len(df) else None
    if last != end:
        raise DigestStop(f"{path} — 마지막 날 {last} 이 집계 끝 {end} 과 다름(같은 회차의 합본 · compute 가 아님)")
    return df


def pick(X, path):
    """compute.json 하나에서 look 이 찍던 값만 — 키가 없으면 어느 파일인지 말하고 멈춤."""
    try:
        s7 = X["07"]
        return {
            "masthead": X["masthead"],
            "표5": X["01"]["표5"], "요일노출": X["01"]["요일"]["노출"], "요일클릭": X["01"]["요일"]["클릭"],
            "순위": {k: v for k, v in X["01"].items() if "순위" in k},
            "03": X["03"]["rows"][-2:],
            "04": {f"{r['유형']} {r['그룹']}": {k: v for k, v in r.items() if k not in ("유형", "그룹")} for r in X["04"]["rows"]},
            "비율": {"CPC격차": X["04"]["CPC격차"], "플레이스비중": X["02"]["플레이스비중"], "파워링크비중": X["04"]["파워링크비중"],
                   "모바일비중": X["05"]["모바일비중"], **{f"08 노원 {k}": v for k, v in X["08"]["노원"].items()}},
            "09": {"최다": X["09"]["최다"], "2위": X["09"]["2위"], "심야": X["09"]["심야"]}, "시": X["09"]["클릭"],
            "30회": X["06"]["카드30회이상일"],
            "07": {k: len(v) if isinstance(v, list) else v for k, v in s7.items() if not isinstance(v, dict)},
            "경쟁": {r["검색어"]: [r["노출"], r["클릭"]] for r in s7["경쟁사표"]},
            "클릭1": [r["검색어"] for r in s7["클릭1"]],
        }
    except (KeyError, TypeError, IndexError, AttributeError) as e:
        raise DigestStop(f"{path} — 꼴이 다름({type(e).__name__}: {e})")


# ---------------------------------------------------------------- 가. 지난 회차 → 이번 회차
def show(v):
    if isinstance(v, dict):
        return " ".join(f"{k} {show(x)}" for k, x in v.items())
    if isinstance(v, (list, tuple)):
        return (" | " if v and isinstance(v[0], dict) else ", ").join(show(x) for x in v)
    return {None: "없음", True: "예", False: "아니오"}[v] if v is None or isinstance(v, bool) else str(v)


def arrows(a, b):
    """두 dict 를 키마다 '지난 → 이번' 으로."""
    keys = list(b) + [k for k in a if k not in b]
    return " · ".join(f"{k} {show(a.get(k))} → {show(b.get(k))}" for k in keys)


def threes(xs):
    """짧은 조각을 한 줄에 셋씩 — 이틀치도 100줄 안쪽."""
    return ["  " + " | ".join(xs[i:i + 3]) for i in range(0, len(xs), 3)]


def compare_lines(p, r, kw, sr, lo, hi):
    L = ["== 가. 지난 회차 → 이번 회차 =="]
    d3 = [hi - dt.timedelta(days=i) for i in (2, 1, 0)]
    g = kw.groupby(["광고그룹", "d"])["노출수"].sum()
    L.append(f"광고그룹별 노출 — {' · '.join(f'{d:%m/%d}' for d in d3)}(줄 없는 날 = 0 · 원숫자, 판정은 세션)")
    L += [f"  {name}: {' · '.join(str(int(g.get((name, d), 0))) for d in d3)}" for name in kw["광고그룹"].unique()]
    for label, key in (("01 표5", "표5"), ("01 요일 노출(월~일)", "요일노출"), ("01 요일 클릭(월~일)", "요일클릭"), ("01 순위", "순위"),
                       ("03 끝 이틀(비용, 클릭, CPC)", "03"), ("09 시간대 클릭(0~23시)", "시")):
        L += [f"{label} 지난: {show(p[key])}", f"{' ' * 4}이번: {show(r[key])}"]
    for name in list(r["04"]) + [n for n in p["04"] if n not in r["04"]]:
        L.append(f"04 {name}: {arrows(p['04'].get(name, {}), r['04'].get(name, {}))}")
    if list(p["04"]) != list(r["04"]):
        L.append(f"04 줄 순서 바뀜: {' > '.join(p['04'])} → {' > '.join(r['04'])}")
    L.append(f"비율 {arrows(p['비율'], r['비율'])}")
    L.append(f"09 {arrows(p['09'], r['09'])}")
    for name in list(r["30회"]) + [n for n in p["30회"] if n not in r["30회"]]:
        a, b = p["30회"].get(name, []), r["30회"].get(name, [])
        L.append(f"06 하루 30회 이상인 날 {name}: {len(a)}일 → {len(b)}일 · 늘어난 날 {show([x for x in b if x not in a]) or '없음'} · "
                 f"빠진 날 {show([x for x in a if x not in b]) or '없음'} · 이번 목록 {show(b)}")
    L.append(f"07 {arrows(p['07'], r['07'])}")
    diff = [f"{k} {'·'.join(map(str, p['경쟁'].get(k, [0, 0])))} → {'·'.join(map(str, v))}" for k, v in r["경쟁"].items() if p["경쟁"].get(k, [0, 0]) != v]
    L.append(f"07 경쟁사표 바뀐 이름(노출·클릭): {' | '.join(diff) or '없음'}")
    a, b = set(p["클릭1"]), set(r["클릭1"])
    L.append(f"07 클릭1 목록: + {' · '.join(sorted(b - a)) or '없음'} / − {' · '.join(sorted(a - b)) or '없음'}")
    win = sr[(sr["d"] >= lo) & (sr["d"] <= hi)]
    days = [lo + dt.timedelta(days=i) for i in range((hi - lo).days + 1)]
    by = win.groupby("d")[["노출수", "클릭수"]].sum()
    tot = [f"{d:%m/%d} {int(by['노출수'].get(d, 0))}회·클릭 {int(by['클릭수'].get(d, 0))}" for d in days]
    if len(days) > 1:
        tot.append(f"합 {int(win['노출수'].sum())}회·클릭 {int(win['클릭수'].sum())}")
    L.append(f"검색어 보고서 합: {' | '.join(tot)}")
    L.append("클릭 있는 검색어(창 안 — 유형 · 노출 · 클릭 · 비용):")
    clicked = [f"{x['d']:%m/%d} {x['검색어']}: {x['검색 유형']} · {x['노출수']} · {x['클릭수']} · {x['총비용']}" for x in win[win["클릭수"] > 0].to_dict("records")]
    return L + threes(clicked)


# ---------------------------------------------------------------- 나. 이미 본 이름이 다시 나옴
def dated(mmdd, hi):
    """'12-28' · '~09-05' · '09-05 확정' → 날짜(집계 끝 + 31일을 넘지 않는 가장 늦은 해). 못 읽으면 None."""
    m = re.search(r"(\d\d)-(\d\d)", mmdd)
    for y in range(hi.year + 1, hi.year - 8, -1) if m else ():
        try:
            d = dt.date(y, int(m[1]), int(m[2]))
        except ValueError:
            continue
        if d <= hi + dt.timedelta(days=31):
            return d
    return None


def load_history(path, hi):
    """판정 이력 표 → [(일자, 행 번호, 후보 칸, 판정 글)], 못 읽은 행 번호."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        raise DigestStop(f"{path} — 읽지 못함({type(e).__name__})")
    heads = [i for i, l in enumerate(text) if l.startswith(HISTORY_HEAD)]
    if len(heads) != 1:
        raise DigestStop(f"{path} — '{HISTORY_HEAD}' 절이 {len(heads)}개(하나여야 함)")
    rows, bad = [], []
    for i in range(heads[0] + 1, len(text)):
        if re.match(r"#{1,2} ", text[i]):
            break
        if not text[i].startswith("|"):
            continue
        c = [x.strip() for x in text[i].strip().strip("|").split("|")]
        if c[0] == "후보" or set("".join(c)) <= set("-: "):
            continue
        d = dated(c[3], hi) if len(c) == 4 else None
        if d is None:
            bad.append(i + 1)
        else:
            rows.append((d, i + 1, c[0].replace("*", ""), c[1].replace("*", "")))  # 굵게 표시만 뺌
    if not rows:
        raise DigestStop(f"{path} — '{HISTORY_HEAD}' 표에 읽을 줄이 없음")
    return rows, bad


def names_in(cell, key):
    """후보 칸에서 딱 맞는 이름으로 볼 조각들."""
    out = set()
    for p in PIECE.split(cell):
        p = p.strip()
        out.add(key(p))
        m = re.match(r"(\S+)\s+\+?\d", p)  # "이름 11/6 확장 1" · "이름 2"
        if m:
            out.add(key(m[1]))
    return out - {""}


def judge(name, history, key):
    """(딱 맞음|일부만 맞음|이력 없음, 보류인가, 글) — history = [(일자, 행, 후보, 판정, 조각)]."""
    order = lambda h: (h[0], bool(HELD.search(h[3])), h[1])  # noqa: E731
    hit = sorted((h for h in history if key(name) in h[4]), key=order, reverse=True)
    if hit:
        base = next((h for h in hit if not h[3].startswith("그대로")), hit[0])
        text = f"{hit[0][0]:%m-%d} {hit[0][3]}"
        if base is not hit[0]:
            text += f" ← 앞 판정 {base[0]:%m-%d} {base[3]}"
        return "딱 맞음", bool(HELD.search(base[3])), text
    part = max((h for h in history if key(name) in key(h[2])), key=order, default=None)
    if part:
        whose = next((p.strip() for p in PIECE.split(part[2]) if key(name) in key(p)), part[2])
        return "일부만 맞음", False, f"'{whose}' 줄 {part[0]:%m-%d} {part[3]}"
    return "이력 없음", False, ""


def again(sr, lo, hi, status, blocked, history, key):
    """창 안 이름을 하나도 빠짐없이 한 칸에만 넣는다 — {"보임": [...], "등록됨": [...], "금지": [...], "첫 등장": [...], "모두": n}
    + 참고 둘(칸을 옮기지 않고 이름만 알림): "propose 밖" = 첫 등장인데 propose 가 안 보이는 것 · "뺀 보류" = 뺀 이름 가운데 판정이 보류인 것."""
    sr = sr.assign(검색어=sr["검색어"].fillna("(이름 빈칸)").astype(str))
    win = sr[(sr["d"] >= lo) & (sr["d"] <= hi)]
    w = win.groupby("검색어")[["노출수", "클릭수"]].sum()
    w = w[(w["노출수"] > 0) | (w["클릭수"] > 0)]
    allsum, first = sr.groupby("검색어")[["노출수", "클릭수"]].sum(), sr.groupby("검색어")["d"].min()
    ext = win[win["검색 유형"] == "확장"].groupby("검색어")["클릭수"].sum()
    out = {"보임": [], "등록됨": [], "금지": [], "첫 등장": [], "propose 밖": [], "뺀 보류": [], "모두": len(w)}
    for name, x in w.iterrows():
        st, num = status(name), f"{name} {int(x['노출수'])}·{int(x['클릭수'])}"
        kind, held, text = judge(name, history, key)
        if st == "registered" or blocked(name):
            out["등록됨" if st == "registered" else "금지"].append(name)
            if held:
                out["뺀 보류"].append(num)
        elif first[name] >= lo:
            out["첫 등장"].append(name)
            if ext.get(name) != 0:  # propose 는 확장 유형 · 클릭 0 만 후보로 올린다(build_proposal)
                out["propose 밖"].append(num)
        else:
            out["보임"].append(dict(이름=name, 창=(int(x["노출수"]), int(x["클릭수"])), 누적=tuple(int(v) for v in allsum.loc[name]),
                                  첫=first[name], 맞음=kind, 보류=held, 글=text, registry="" if st == "unknown" else st))
    if sum(len(out[k]) for k in ("보임", "등록됨", "금지", "첫 등장")) != out["모두"]:
        raise DigestStop("창 안 이름 수가 맞지 않음 — 빠진 이름이 있다")
    out["보임"].sort(key=lambda x: (-x["창"][1], -x["창"][0], x["이름"]))
    return out


def again_lines(res, bad):
    def one(x, cut=None):
        t = x["글"] if not cut or len(x["글"]) <= cut else x["글"][:cut] + "…"
        tag = f" [registry {x['registry']}]" if x["registry"] else ""
        return f"{x['이름']} {x['창'][0]}·{x['창'][1]} / {x['누적'][0]}·{x['누적'][1]} / {x['첫']}{tag}" + (f" / {t}" if t else "")

    seen = res["보임"]
    held = [x for x in seen if x["보류"]]
    L = [f"== 나. 이미 본 이름이 다시 나옴 {len(seen)}개 — 이름 창 노출·클릭 / 모두 노출·클릭 / 첫 등장 / 가장 최근 판정 ==",
         f"[보류 이름 {len(held)}개 — 늘었거나 클릭이 붙었으면 승인 묶음 (1)로]"]
    L += [f"  ★ {one(x)}" for x in held] or ["  없음"]
    for kind, title in (("딱 맞음", "이력 있음"), ("일부만 맞음", "이름이 남의 이력 글 안에 들어 있기만 함 — 그 판정이 이 이름 것이 아닐 수 있음")):
        xs = [x for x in seen if x["맞음"] == kind and not x["보류"]]
        L += [f"[{title} {len(xs)}개]"] + [f"  {one(x, 70)}" for x in xs]
    none = [one(x) for x in seen if x["맞음"] == "이력 없음"]
    L += [f"[이력 없음 {len(none)}개]"] + threes(none)
    L.append(f"창 안 이름 {res['모두']}개 = 보인 것 {len(seen)} + 뺀 것(등록됨 {len(res['등록됨'])} · 금지 패턴/경쟁사 {len(res['금지'])} · "
             f"첫 등장이라 propose 몫 {len(res['첫 등장'])})")
    if res["propose 밖"]:
        L.append(f"[주의] 첫 등장인데 propose 후보에 안 오르는 이름(일치 유형이거나 클릭 있음 — 노출·클릭): {' | '.join(res['propose 밖'])}")
    if res["뺀 보류"]:
        L.append(f"[주의] 뺀 이름(등록됨 · 금지 패턴/경쟁사) 가운데 판정이 보류인 것(노출·클릭): {' | '.join(res['뺀 보류'])}")
    if bad:
        L.append(f"[주의] 판정 이력 표에서 못 읽은 줄 {len(bad)}개(칸 수나 일자 꼴이 다름) — {', '.join(map(str, bad))}행")
    return L


# ---------------------------------------------------------------- 실행
def main(argv=None):
    ap = argparse.ArgumentParser(description="회차 조회(읽기 전용) — 지난 회차 → 이번 회차 값 · 이미 본 이름이 다시 나옴")
    ap.add_argument("--prev", required=True, help="지난 회차 compute.json(work/c<N-1>/compute.json)")
    ap.add_argument("--compute", default=os.path.join("work", "compute.json"))
    ap.add_argument("--combined", default=os.path.join("work", "combined"))
    ap.add_argument("--registry", help="기본 config exclusions.registry")
    ap.add_argument("--history", default=os.path.join(ROOT, "audit", "last-audit.md"), help="'## 경쟁사 판정 이력' 표가 든 파일")
    a = ap.parse_args(argv)
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # pragma: no cover
            pass
    try:
        p, r = pick(load_compute(a.prev), a.prev), pick(load_compute(a.compute), a.compute)
        (_, pend), (_, hi) = period(p["masthead"], a.prev), period(r["masthead"], a.compute)
        lo = pend + dt.timedelta(days=1)
        if lo > hi:
            raise DigestStop(f"{a.prev} — 집계 끝 {pend} 이 이번 집계 끝 {hi} 보다 앞이 아님(지난 회차 것을 넣을 것)")
        kw = load_report(a.combined, "키워드", ("일별", "광고그룹", "노출수"), hi)
        sr = load_report(a.combined, "검색어", ("일별", "검색어", "검색 유형", "노출수", "클릭수", "총비용"), hi)
        lines = compare_lines(p, r, kw, sr, lo, hi)
    except DigestStop as e:
        print(f"[FAIL] digest: {e}")
        return 1
    except Exception as e:
        print(f"[FAIL] digest: '가' 를 만들지 못함 — {a.prev} · {a.compute} · {a.combined} 가운데 꼴이 다른 것이 있음({type(e).__name__}: {e})")
        return 1
    print(f"[digest] 지난 {p['masthead']} → 이번 {r['masthead']} · 창 {lo} ~ {hi}({(hi - lo).days + 1}일)")
    print("\n".join(lines))
    try:
        import exclusions as ex  # 읽기 함수만 — registry · 금지 패턴
        rows = ex.load_registry(ex.registry_path(a.registry))
        table, bad = load_history(a.history, hi)
        history = [(*h, names_in(h[2], ex.K)) for h in table]
        res = again(sr, lo, hi, lambda k: ex.registration_status(rows, k)[0], ex.blocked_reason, history, ex.K)
        print("\n".join(again_lines(res, bad)))
    except (Exception, SystemExit) as e:  # '가' 는 이미 찍었다
        why = str(e) if isinstance(e, DigestStop) or type(e).__name__ == "RegistryUnavailable" else f"{type(e).__name__}: {e}"
        print(f"[FAIL] digest: '나. 이미 본 이름이 다시 나옴' 을 만들지 못함 — {' '.join(why.split())}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
