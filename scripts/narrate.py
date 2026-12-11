#!/usr/bin/env python3
"""서술 틀(개선 U3 — 2026-12-11) — 5단계 서술 스크립트(`work/n<날짜>.py`, 저장소 밖 스크래치)가 `import narrate as N` 로 쓴다.

옛 정본은 운영 `work/narr_lib.py`(git 밖 · 10-23 판 J 뒤 수정 0)였다. 그 가운데 살아 있는 부분만 옮겼다 —
입출력(read · write · jload) · 표지 교체(body · keep_fixed · names · rep · rep_all) · 글(blocks · items_j · ul · trend · c · ndays · md_of) ·
지난 회차 값(prev_from_compute) · 11번 장부 행(ledger_rows). 죽은 부분(첫 적용용 wrap_old · SPANS · DELETE · 10/5 · 10/6 회차 글 ·
items_common · same_direction_all · short)은 옮기지 않았다.

- **글은 옛 틀 + 12월 n 스크립트가 덮어쓴 글과 바이트 그대로**(쉼표 · `<wbr>` · 낱말 손대지 않음). 바뀐 것은 blocks() 의 두 갈래뿐 —
  06 카드 · 12-2 = "조건 도달"(승격 그룹의 하루 노출 30회 이상인 날 2일 이상 — 11-25 뒤 n 스크립트 꼴) ·
  04-desc = "절반 이하"(파워링크 그룹 전부의 CPC × 2 ≤ 플레이스 CPC — 10-21 뒤 n 스크립트 꼴 · 끝말은 총비용 1위 파워링크 그룹이
  지난 회차와 같으면 방향어 그대로|벌어짐|줄어듦, 바뀌었으면 "비교 그룹 바뀜" — 10-21 · 12-8 꼴). 옛 틀의 "보류 유지"(30회 이상인 날 2일 미만) ·
  "1/3 이하" 글은 근거 · 본보기가 낡아 만들지 않는다.
- **틀이 모르는 상태에서는 글을 내지 않고 멈춘다**(NarrateStop — 표지 하나도 안 바뀜): 06 카드 그룹이 META promo_group 하나가 아님 ·
  승격 그룹의 30회 이상인 날 2일 미만(조건 미달) · 파워링크 그룹 하나라도 플레이스 CPC 의 절반 초과 · 11번 플레이스 행 있음 ·
  그 밖 글의 전제(상향 유지 · 자동매칭 우위 · 경쟁사 대부분 클릭 0 · 08 합 · 서울 · 경기 밖 비용 5% 미만 · 심야 효율).
  멈추면 세션은 그 갈래의 글을 사람이 정하게 묻는다 — 틀을 우회해 덮어쓰지 않는다.
- import 에 부작용 0(파일 쓰기 · 출력 · 다른 스크립트 import 없음 — ledger_rows 가 부를 때만 leads · place 를 import).
- 숫자는 그 회차 compute.json(R)과 지난 회차 compute.json(P → prev_from_compute) · META(그 회차에만 있는 사실 — 등록 · 경쟁사 판정)에서만.

서술 스크립트 꼴(12/11 회차 본보기 — references/code-tab.md 3절 5행):
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
    import narrate as N
    R = N.jload("work/compute.json"); P = N.jload("work/c<N-1>/compute.json"); prev = N.prev_from_compute(P)
    T = N.blocks(R, prev, META)          # 25자리 — 06 카드 · 12-2 · 04-desc 를 덮어쓰지 않는다
    T.update(N.ledger_rows(R))           # 12-3(leads.row_html) — 11번 플레이스 행이 있으면 멈춤
    T["11-list"] = N.ul(...); T["11-verdict"] = ...   # 10번 — 세션이 판단(items_j)
    h = N.read("work/index.html"); N.keep_fixed(h, T); N.write("work/index.html", N.rep_all(h, T))
"""
import json
import re

# 판 J — 고정 글 표지. 판 변환(apply --layout)이 쓴 글 그대로(서술이 다시 쓰지 않음)
FIXED_KEEP = ("04-foot", "07-src", "07-legend", "12-desc", "12-basis")


class NarrateStop(Exception):
    """틀이 모르는 상태 — 글을 내지 않는다(세션이 사람에게 묻는다)."""


def need(ok, msg):
    if not ok:
        raise NarrateStop(msg)


# ---------------------------------------------------------------- 입출력 · 표지
def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def write(p, h):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(h)


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def body(h, name):
    pat = re.compile(r"<!-- n:" + re.escape(name) + r":(?:매회차|고정) -->(.*?)<!-- /n -->", re.S)
    found = pat.findall(h)
    need(len(found) == 1, f"표지 {name} {len(found)}개 — 하나여야 함")
    return found[0]


def keep_fixed(h, T):
    """판 J — FIXED_KEEP 표지는 작업본(apply --layout 뒤) 글 그대로."""
    for n in FIXED_KEEP:
        T[n] = body(h, n)
    return T


def names(h):
    return re.findall(r"<!-- n:([^\s:]+):(?:매회차|고정) -->", h)


def rep(h, name, new):
    pat = re.compile(r"(<!-- n:" + re.escape(name) + r":(?:매회차|고정) -->)(.*?)(<!-- /n -->)", re.S)
    k = len(pat.findall(h))
    need(k == 1, f"표지 {name} {k}개 — 하나여야 함")
    return pat.sub(lambda m: m.group(1) + new + m.group(3), h, count=1)


def rep_all(h, texts):
    """표지 전부를 texts 로 — 빠진 자리 · 남는 글이 있으면 멈춘다(교체 누락을 스크립트에서도 막음)."""
    have = names(h)
    miss = [n for n in have if n not in texts]
    extra = [n for n in texts if n not in have]
    need(not miss and not extra, f"자리 불일치 — 글 없는 표지 {miss} · 표지 없는 글 {extra}")
    for n in have:
        h = rep(h, n, texts[n])
    return h


# ---------------------------------------------------------------- 글 도우미
DAYW = {2: "이틀", 3: "사흘", 4: "나흘", 5: "닷새", 6: "엿새", 7: "이레"}


def c(n):
    return f"{n:,}"


def ndays(n):
    return DAYW.get(n, f"{n}일")


def md_of(lab):  # '10/5(월)' → '10/5'
    return lab.split("(")[0]


def trend(arr):
    """마지막 움직임 — '나흘 연속 감소' / '나흘 연속 감소 뒤 반등' / '전날보다 늘었음'."""
    mv = [(b > a) - (b < a) for a, b in zip(arr, arr[1:])]
    last, run = mv[-1], 1
    while run < len(mv) and mv[-1 - run] == last:
        run += 1
    word = {1: "증가", -1: "감소", 0: "같음"}
    if last == 0:
        return "전날과 같음"
    if run >= 2:
        return f"{ndays(run)} 연속 {word[last]}"
    prev = mv[-2] if len(mv) >= 2 else 0
    if prev and prev != last:
        pr = 1
        while pr < len(mv) - 1 and mv[-2 - pr] == prev:
            pr += 1
        if pr >= 2:
            return f"{ndays(pr)} 연속 {word[prev]} 뒤 {'반등' if last == 1 else '감소'}"
    return "전날보다 " + ("늘었음" if last == 1 else "줄었음")


def prev_from_compute(P):
    """지난 회차 값 = 직전 기간 compute.json(직전 배포본이 통과한 값)."""
    return {"CTR": P["KPI"]["CTR"], "가중순위": P["01"]["플레이스누적가중순위"], "CPC격차": P["04"]["CPC격차"], "파워링크1위": P["04"]["rows"][1]["그룹"],
            "플레이스비중": P["02"]["플레이스비중"], "파워링크비중": P["04"]["파워링크비중"], "파워링크클릭": P["02"]["groupChart"]["클릭"][1],
            "클릭1수": len(P["07"]["클릭1"]), "정식표행": len(P["07"]["정식표"]), "경쟁사행": len(P["07"]["경쟁사표"]),
            "클릭0개수": P["07"]["클릭0전체"]["개수"], "클릭0노출": P["07"]["클릭0전체"]["노출"], "상위2비중": P["07"]["상위2비중"],
            "확인불가비용%": P["08"]["확인불가"]["비용%"], "확인불가CTR": P["08"]["확인불가"]["CTR"], "노원노출%": P["08"]["노원"]["노출%"],
            "노원클릭%": P["08"]["노원"]["클릭%"], "서울경기밖비용%": P["08"]["서울경기밖비용%"], "모바일비중": P["05"]["모바일비중"],
            "카드순위": {g: v["순위"] for g, v in P["06"]["카드"].items()}, "심야노출%": P["09"]["심야"]["노출%"], "심야클릭%": P["09"]["심야"]["클릭%"],
            "최고일": P["03"]["최고일"]}


# ---------------------------------------------------------------- 서술 25자리
def blocks(R, prev, meta):
    """11-list · 11-verdict · 12-3… · 고정 5 를 뺀 서술 자리 25개. meta = 그 회차에만 있는 사실(promo_group · excl · comp_line · round ·
    prev_actions · carry_lines). 모르는 상태면 NarrateStop(글 0)."""
    T = {}
    last = R["01"]["표5"][-1]
    lab, md = last["날짜"], md_of(last["날짜"])
    # 01
    T["01-desc"] = f"{lab} 노출 {last['노출']}회·클릭 {last['클릭']}건·CTR {last['CTR']:.2f}% — {trend(R['01']['노출'])}"   # 판 J(결정 19) — 누적 CTR 뺌
    T["01-rank"] = f"{md}까지 누적 가중평균은 {prev['가중순위']:.2f} → {R['01']['플레이스누적가중순위']:.2f}위(작을수록 상단)"   # 판 J(결정 19) · 날짜(G1)
    up, dn = R["01"]["상향후"], R["01"]["상향전"]
    need(up["클릭"] > dn["클릭"] and up["CPC"] < 1600, "01 '상향 유지 결론' 전제(상향 뒤 하루 클릭 더 많고 CPC 1,600원 아래)가 바뀜 — 글을 사람이 정할 것")
    sg = R["01"]["검색지면"]
    paren = (f"({R['01']['콘텐츠첫날']}~{R['01']['콘텐츠끝날']} 콘텐츠 지면 노출 {c(R['01']['콘텐츠누적노출'])}회 포함 — 빼면 <b>{sg['CTR']:.2f}%</b>)"
             if R["01"]["콘텐츠누적노출"] else "")   # 판 I — 콘텐츠 노출 합 0 이면 괄호 없음
    T["01-mint"] = (f"→ 누적 CTR <b>{R['KPI']['CTR']:.2f}%</b>{paren}. 상향 뒤 하루 평균은 {c(up['광고비'])}원·클릭 {up['클릭']}건·"
                    f"CPC {c(up['CPC'])}원으로, 상향 전 9/1~9/16(하루 평균 {c(dn['광고비'])}원·{dn['클릭']}건·CPC {c(dn['CPC'])}원)보다 "
                    f"하루 클릭이 많고 CPC는 1,600원 아래라 <b>상향 유지 결론 그대로</b>(재상정 조건 미달).")
    # 03
    T["03-desc"] = f"최고치 {R['03']['최고일']} {c(R['03']['최고액'])}원"   # 판 J(결정 20) — 고정 표지(compare 가 최고일 · 최고액 둘 다 읽음)
    # 04
    rows4 = R["04"]["rows"]
    pl, pwr = rows4[0], rows4[1]
    gap = R["04"]["CPC격차"]
    # 총비용 1위 파워링크 그룹이 지난 회차와 같을 때만 방향어 — 바뀐 날은 격차의 비교 대상이 달라 "비교 그룹 바뀜"(10-21 · 12-8 n 스크립트 꼴)
    if prev["파워링크1위"] == pwr["그룹"]:
        gw = "그대로" if gap == prev["CPC격차"] else ("벌어짐" if gap > prev["CPC격차"] else "줄어듦")
    else:
        gw = "비교 그룹 바뀜"
    # 판 J(결정 21) — 04-foot 는 고정 글(keep_fixed) · 민트 줄 = 격차 기준 한 구(compare "04 격차 기준") · 회색 = 성격 차이 + 비중 + 현행 유지
    T["04-mint"] = f'→ {md}까지 격차 기준 = 파워링크 총비용 1위 "{pwr["그룹"]}" CPC {c(pwr["CPC"])}원 vs 플레이스 {c(pl["CPC"])}원'
    T["04-note"] = (f"두 광고는 성격이 달라 CPC만으로 우열을 가리기 어려움 — 플레이스는 매장명·지도 검색, 파워링크는 저렴하지만 클릭이 적음. "
                    f"{md}까지 파워링크 비중은 {prev['파워링크비중']} → {R['04']['파워링크비중']}%. 예산은 현행 유지(사용자 결정).")
    # 06
    d6, a6 = R["06"]["직접"], R["06"]["자동"]
    need(a6["클릭"] > d6["클릭"] and a6["노출"] > d6["노출"], "06 '자동매칭이 노출·클릭 모두 앞섬' 전제가 바뀜 — 글을 사람이 정할 것")
    T["06-arrow"] = f"→ 자동매칭이 노출·클릭 모두 앞섬(첫 리포트부터 같음) — {md} 직접 {R['06']['마지막날']['직접']}·자동 {R['06']['마지막날']['자동']}회"   # 판 J(결정 22)
    g = meta["promo_group"]
    cards = list(R["06"]["카드"])
    need(cards == [g], f"06 카드 그룹이 {cards} — 틀은 승격 판정 그룹 [{g}] 하나만 앎(새 그룹 카드 글은 사람이 정할 것)")
    days30 = R["06"]["카드30회이상일"][g]
    need(len(days30) >= 2, f'"{g}" 하루 노출 30회 이상인 날 {len(days30)}일 — 틀은 "조건 도달"(2일 이상) 갈래만 앎(조건 미달 글은 사람이 정할 것)')
    d30, nd30 = "·".join(days30), ndays(len(days30))
    # 조건 도달(11-25 뒤 n 스크립트 꼴) — 판 J(결정 22·5): 'N일차 · 평균순위' 는 머리 · 큰 숫자에 있어 뺌 · 앞에 'M/D까지'(G1)
    T[f"06-card-{g}"] = (f"{md}까지 하루 노출 30회 이상인 날 {d30} {nd30}로 승격 조건에 닿아 있음 → 이번 회차도 카드 그대로(11번 2번). "
                         "(노출·클릭·비용은 04번 표 참고)")
    # 07 — 07-src · 07-legend 는 고정 글(keep_fixed)
    e = meta["excl"]
    e_line = f"{e['head']}({e['judge']}부터 판정) · {e['rest']}."
    c0 = R["07"]["클릭0전체"]
    T["07-notes"] = (f"② 제외 검색어: {e_line}<br>"   # 판 J(결정 10) — ③ 앞 절만
                     f"③ 클릭 0인 검색어 전체는 {c0['개수']}개·노출 {c(c0['노출'])}회(경쟁사 포함 · 클릭이 없어 비용 0원).")
    top = {r["검색어"]: r["클릭"] for r in R["07"]["정식표"]}
    t1, t2 = R["07"]["상위2"]
    T["07-right"] = (f"확장매칭·인접 지역 검색으로 이미 클릭이 발생 중인 검색어들(관찰용 — 추가 등록 안 함, 사용자 결정). {md}까지 "
                     f'"{t1}"({top[t1]}건)·"{t2}"({top[t2]}건)가 전체 클릭 {R["KPI"]["클릭"]}건의 {R["07"]["상위2비중"]}%'
                     f"(지난 회차 {prev['상위2비중']}%) · 경쟁사명 검색 클릭은 비교 검토 유입일 수 있어 참고만(아래 표).")
    comp = R["07"]["경쟁사표"]
    zero = sum(1 for r in comp if r["클릭"] == 0 and r["총비용"] == 0)
    need(zero * 2 > len(comp), "07 '표 안 경쟁사는 대부분 클릭 0·비용 0원' 전제가 바뀜 — 글을 사람이 정할 것")
    T["07-comp"] = (f"① 경쟁사 판정({meta['round']}): {meta['comp_line']}(표 {prev['경쟁사행']} → {len(comp)}행).<br>"
                    f"경쟁사·타 스튜디오 브랜드명으로 추정되는 검색어(노원·도봉구 인근 실제 업체 확인분). {comp[0]['검색어']} {comp[0]['노출']}회가 가장 크고 "
                    f"표 안 경쟁사는 대부분 클릭 0·비용 0원 — 채택·제외·종결 이력은 스킬 기록(경쟁사 판정 이력 표)에 둠.")
    # 08
    r8 = R["08"]
    need(sum(r["클릭"] for r in r8["top10"]) + r8["컴팩트클릭"] == R["KPI"]["클릭"], "08 'TOP 10 + 목록 = 전체 클릭' 전제가 바뀜")
    T["08-note"] = (f"이 외 클릭 0인 {r8['클릭0']['개수']}개 지역에서 노출 {c(r8['클릭0']['노출'])}회 발생.<br>"   # 판 J(결정 12) — 고정 표지(숫자 전부 compare)
                    f"※ 이 섹션의 노출 합계는 {c(r8['각주']['전체'])}회로 상단 KPI({c(r8['각주']['KPI'])}회)와 "
                    f"{r8['각주']['차이']}회 차이 — 상세지역 보고서에는 광고그룹 구분이 없어 OFF 그룹이 섞임(비중 계산도 {c(r8['각주']['전체'])} 기준).")
    u, so = r8["확인불가"], r8["타겟밖서울"]
    need(r8["서울경기밖비용%"] < 5, "08 '서울·경기 밖 비용 비중 5% 미달(지역 설정 전국 유지)' 전제가 바뀜 — 글을 사람이 정할 것")
    # 판 J(결정 11·23) — 앞에 'M/D까지'(G1)
    T["08-mint"] = (f"→ {md}까지 노원구 단독으로 전체 노출의 {r8['노원']['노출%']}%·클릭의 {r8['노원']['클릭%']}% 차지 · "
                    f'"국내 - 상세 위치 확인불가" 비용 비중 {u["비용%"]}%. '
                    f"지역 설정 전국 유지 결론 그대로 — 타겟 밖 서울(노출 {c(so['노출'])}·클릭 {so['클릭']})의 "
                    f"CTR {so['CTR']:.2f}%는 타겟 5개 구({r8['타겟']['CTR']:.2f}%)보다 {'높고' if so['CTR'] > r8['타겟']['CTR'] else '낮지만'}, "
                    f"재상정 조건인 서울·경기 밖 비용 비중 5%는 {prev['서울경기밖비용%']} → {r8['서울경기밖비용%']}%로 미달.")
    # 09
    n9, m9, s9 = R["09"]["심야"], R["09"]["최다"], R["09"]["2위"]
    need(abs(n9["노출%"] - n9["클릭%"]) <= 3, "09 '심야도 낮 시간대와 비슷한 효율' 전제가 바뀜 — 글을 사람이 정할 것")
    T["09-desc"] = f"{m9['시']}시대 클릭 최다({m9['클릭']}건)"   # 판 J(결정 24·37) — 고정 표지(compare 가 시 · 건 읽음)
    ties = [h for h in s9["동률"] if h != s9["시"]]
    T["09-call"] = (f"→ 심야(22시~09시) 노출 {c(n9['노출'])}회({n9['노출%']}%)·클릭 {n9['클릭']}건({n9['클릭%']}%)·비용 {c(n9['비용'])}원 — 낮 시간대와 비슷한 효율. "
                    f"2위는 {s9['시']}시 {s9['클릭']}건" + (f"으로 {'·'.join(f'{h}시' for h in ties)}와 같음" if ties else "") +
                    ". 매장 운영시간 외에도 카카오톡·네이버톡톡으로 상시 문의 대응이 가능해, 늦은 밤 클릭까지 놓치지 않는 전략과 맞아떨어짐.")
    # compare 가 숫자를 대조하는 한 줄(고정 표지 — 04-desc 만 지난 회차 값 · 방향어가 있어 매회차)
    need(all(r["CPC"] * 2 <= pl["CPC"] for r in rows4[1:]),
         "04 '파워링크 CPC가 플레이스의 절반 이하' 전제(파워링크 그룹 전부)가 깨짐 — 틀은 '절반 이하' 갈래만 앎(글을 사람이 정할 것)")
    T["02-desc"] = f"플레이스 광고가 예산의 {R['02']['플레이스비중']}% 사용"
    T["04-desc"] = f"파워링크 CPC가 플레이스의 절반 이하 — {md}까지 격차 {prev['CPC격차']:.2f} → {gap:.2f}배, {gw}"   # 10-21 뒤 n 스크립트 꼴
    T["05-desc"] = f"모바일이 노출의 {R['05']['모바일비중']}% 차지"
    T["06-desc"] = f"노원역필라테스 평균 {R['06']['노원역순위']:.2f}위 · 낮을수록 상단 노출"
    T["07-desc"] = f"'{t1}'·'{t2}'가 클릭의 {R['07']['상위2비중']}% 차지"
    T["08-desc"] = f"타겟 지역(노원·도봉·강북·중랑·성북) 노출 비중 {r8['타겟']['노출%']}%·클릭 {r8['타겟']['클릭%']}%"
    f9 = R["09"]["각주"]
    T["09-foot"] = (f"※ 이 섹션의 노출 합계는 {c(f9['전체'])}회로 상단 KPI({c(f9['KPI'])}회)와 {f9['차이']}회 차이가 있음 — 시간대별 보고서에는 "
                    '광고그룹 구분이 없어 OFF 상태인 "노원필라테스" 그룹이 분리되지 않기 때문.')
    # 12(화면 11) — 12-desc · 12-basis 는 고정 글(keep_fixed)
    T["12-1"] = ('<span class="tag tag-mint">상시</span> '
                 f"<b>제외 검색어 정기 점검 — {e_line.rstrip('.')}</b>"
                 f'<div class="note" style="margin-top:4px;">다음 회차 판정: {e["next"]}</div>')
    T["12-2"] = (f'<span class="tag tag-mint">조건 도달</span> <b>"{g}" 그래프 승격 — {md}까지 하루 노출 30회 이상인 날 {d30} {nd30}(조건 이틀) → '
                 "이번 회차도 카드 그대로, 독립 라인 차트 전환은 별도 작업(사장님 결정)</b> — 비용 영향 0(표시 방식 문제)"
                 '<div class="note" style="margin-top:4px;">다음 회차 판정: 사장님이 전환을 고르면 별도 작업으로 차트를 만들고, 아니면 요약 카드 유지</div>')
    # 판 J(결정 15 (d)) — 이월 = 철회 · 빠짐 · 플레이스 이월 줄이 있을 때만 그 내용(앞에 M/D까지), 모두 이어 가면 한 줄 · 신규 없음 = 한 구
    carry = meta.get("carry_lines") or []
    n_prev = meta.get("prev_actions", 2)
    T["12-note"] = ((f"· <b>{md}까지 이월 판정</b>: " + " · ".join(carry)) if carry else f"· {md}까지 지난 항목 {n_prev}개 모두 이어감") + "<br>\n        · 신규 없음"
    return T


def ledger_rows(R):
    """11번 장부 행(표지 12-3 — leads.row_html 그대로). 플레이스 행이 있으면 멈춤(그 뒤 <tr> 을 다시 짜는 일은 틀 밖 — report-structure.md 11번 작성 기준 6)."""
    import leads   # 부를 때만 — narrate import 에 부작용 0
    import place
    rows = place.rows_html(R)
    need(rows == [], f"11번 플레이스 행 {len(rows)}개 — 틀은 장부 행 하나(12-3)만 앎(행 배치는 사람이 정할 것)")
    return {"12-3": leads.row_html(R)}


# ---------------------------------------------------------------- 10번(표지 11-list) — 판단은 세션
def ul(items):
    return "<ul>\n" + "\n".join(f"          <li>{x}</li>" for x in items) + "\n        </ul>"


def items_j(R, meta, flips, same):
    """판 J(결정 14) 10번 — 뒤집힘(flips: [(굵은 결론, 그 구역에 없는 말 + '(N번)')]) + (07 ② 에 실패 · 재노출 · 미확인이 있는 날만) 제외 검색어 한 줄 +
    변화 없음 한 줄(same = (움직이지 않은 자리 이름 목록, '구역 번호') — 숫자 없이 · 앞에 'M/D까지'). 유지 항목(굵은 결론 + 근거)은 세션이 그 사이에 끼운다."""
    md = md_of(R["01"]["표5"][-1]["날짜"])
    it = [f"<b>지난 회차 관찰이 뒤집힘 — {b}</b>({ev})" for b, ev in flips]
    if meta.get("excl_event"):
        e = meta["excl"]
        it.append(f"<b>제외 검색어 — {e['head']}</b>({meta['excl_event']}, 07번 ②·11번 1번)")
    names_, refs = same
    it.append(f"<b>{md}까지 변화 없음</b> — {'·'.join(names_)}({refs})")
    return it
