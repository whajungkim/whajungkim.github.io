# 노화 근거 방 참고문헌 받기 — Crossref에서 서지(저자·제목·학술지·권호·쪽·연도)를 받아 _src/aging_refs.json 으로 저장.
# 한 번 받아 두고 build_aging.py 는 이 파일만 읽는다(빌드 때 인터넷 불필요). 논문을 더하면 REFS 에 키·DOI 를 넣고 다시 실행.
import json, os, re, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "aging_refs.json")
REFS = {
    "rowe1987": "10.1126/science.3299702", "harman1981": "10.1073/pnas.78.11.7124", "jones2015": "10.1111/acel.12349",
    "geokas1990": "10.7326/0003-4819-113-6-455", "ruby2018": "10.1534/genetics.118.301613",
    "bjelakovic2012": "10.1002/14651858.CD007176.pub2", "shen2024": "10.1038/s43587-024-00692-2",
    "lehallier2019": "10.1038/s41591-019-0673-2", "paluch2022": "10.1016/S2468-2667(21)00302-9",
    "quach2017": "10.18632/aging.101168", "leong2015": "10.1016/S0140-6736(14)62000-6",
    "holt2015": "10.1177/1745691614568352", "holt2010": "10.1371/journal.pmed.1000316",
    "cappuccio2010": "10.1093/sleep/33.5.585", "waziry2023": "10.1038/s43587-022-00357-y",
    "shenhar2026": "10.1126/science.adz1187", "clarfield2003": "10.1001/archinte.163.18.2219",
    "avolio1985": "10.1161/01.cir.71.2.202", "langer1976": "10.1037/0022-3514.34.2.191",
    "avorn1982": "10.1111/j.1532-5415.1982.tb02839.x", "parkes1969": "10.1136/bmj.1.5646.740",
    "seals1984": "10.1152/jappl.1984.56.6.1521", "zavaroni1986": "10.1111/j.1532-5415.1986.tb04223.x",
}
H = {"User-Agent": "jeonghaedeurim-refs (mailto:none@example.com)"}


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def vancouver(m, doi):
    au = []
    for a in m.get("author", []):
        fam, giv = a.get("family", ""), a.get("given", "")
        if fam.isupper(): fam = fam.title()  # 예: AVORN → Avorn
        ini = "".join(p[0] for p in re.split(r"[\s\-.]+", giv) if p)
        au.append(f"{fam} {ini}".strip() if fam else clean(a.get("name", "")))
    if len(au) > 6:
        au = au[:6] + ["et al"]
    title = clean((m.get("title") or [""])[0]).rstrip(".")
    jour = clean((m.get("short-container-title") or m.get("container-title") or [""])[0]).rstrip(".")
    y = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    vol, iss, pg = m.get("volume"), m.get("issue"), (m.get("page") or "").replace("-", "–")
    loc = f"{y}"
    if vol: loc += f";{vol}"
    if iss: loc += f"({iss})"
    if pg: loc += f":{pg}"
    return f"{', '.join(au)}. {title}. {jour}. {loc}. doi:{doi}", y


out = {}
for k, d in REFS.items():
    m = json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + d, headers=H), timeout=40))["message"]
    s, y = vancouver(m, d)
    out[k] = {"doi": d, "year": y, "text": s}
    print(k, "|", s[:150])
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", len(out))
