# 근거 방 · 노화(/aging/) 생성기 — 노화 시리즈(의사·노부부 문답) 편마다 의사의 판정, 근거 숫자, 원 논문(DOI), 연구 방식·대상, 한계.
# 원본 기획 = OneDrive\쇼핑쇼츠_판매전용\_기획\노화\기획_인간노화_정해드림_2026-10-05.md
# 숫자는 논문 초록(Europe PMC·Cochrane·학술지)에서 확인한 값만. DOI는 Crossref에서 확인(2026-10-05).
# 사용: python _src/build_aging.py  → aging/index.html
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "aging", "index.html")
E = html.escape

def S(cite, doi, kind, who):
    return dict(cite=cite, doi=doi, kind=kind, who=who)

EPS = [  # yt = 유튜브 쇼츠 ID(공개 후 채움), pub = 공개 시각 KST
 dict(n=1, q="갑자기 확 늙는 나이가 있어요?", v="있습니다. 40대 중반과 60세 무렵에 몸속 분자가 크게 바뀝니다.",
  pts=["108명(25~75세)을 길게는 6.8년 추적한 결과, 노화와 관련된 분자 변화가 약 44세와 60세 두 시기에 몰렸습니다.",
       "44세 무렵에는 심혈관·지질·알코올 대사, 60세 무렵에는 면역 조절·탄수화물 대사와 관련된 변화가 컸습니다.",
       "4,263명(18~95세)의 혈액 단백질 2,925종을 본 다른 연구에서도 변화가 30대·60대·70대에 물결처럼 몰렸습니다."],
  st=[S("Shen X 외, Nature Aging 2024", "10.1038/s43587-024-00692-2", "추적 관찰(다중 오믹스)", "미국 캘리포니아 108명"),
      S("Lehallier B 외, Nature Medicine 2019", "10.1038/s41591-019-0673-2", "단면 비교(혈액 단백질)", "4,263명")],
  lim="첫 연구는 108명·한 지역이라 규모가 작습니다. 두 연구 모두 '이 나이에 변화가 몰린다'는 관찰이며, 그 나이에 반드시 병이 생긴다는 뜻은 아닙니다."),
 dict(n=2, q="만 보 꼭 걸어야 해요?", v="60세가 넘으면 하루 6천~8천 보면 됩니다.",
  pts=["15개 코호트 47,471명을 평균 7년 추적했습니다.",
       "가장 적게 걸은 무리(하루 약 3,500보)에 비해 사망 위험은 약 5,800보 무리 0.60배, 약 7,800보 0.55배, 약 10,900보 0.47배였습니다.",
       "걸음이 늘수록 위험은 줄었지만, 60세 이상은 하루 6,000~8,000보, 60세 미만은 8,000~10,000보에서 더 줄지 않고 평평해졌습니다."],
  st=[S("Paluch AE 외, Lancet Public Health 2022", "10.1016/S2468-2667(21)00302-9", "개인 자료 메타분석(15개 코호트)", "47,471명")],
  lim="관찰 연구라서 '많이 걷는 사람이 덜 죽었다'는 관련성이지, 걸음만으로 수명이 늘어난다는 증명은 아닙니다. 무릎·심장 질환이 있으면 걷는 양을 의사와 정하세요."),
 dict(n=3, q="항산화제 먹을까요?", v="알약 항산화제는 권하지 않습니다. 채소·과일로 드세요.",
  pts=["노화의 원인으로 활성산소(자유라디칼)가 오래 지목돼 왔습니다(Harman 1981).",
       "그러나 항산화 보충제 무작위 임상시험 78건·296,707명을 모은 결과, 사망을 줄인다는 근거는 없었습니다.",
       "치우침이 적은 시험만 보면 베타카로틴(위험비 1.05)과 비타민 E(1.03)는 사망 위험을 오히려 조금 높였습니다. 비타민 C·셀레늄은 차이가 없었습니다.",
       "반면 혈중 카로티노이드(채소·과일을 먹으면 오르는 색소)가 높은 사람은 DNA로 잰 몸 나이가 덜 빨랐습니다(4,575명)."],
  st=[S("Harman D, PNAS 1981", "10.1073/pnas.78.11.7124", "이론·종설", "—"),
      S("Bjelakovic G 외, Cochrane 2012", "10.1002/14651858.CD007176.pub2", "무작위 임상시험 메타분석", "78건 296,707명"),
      S("Quach A 외, Aging 2017", "10.18632/aging.101168", "단면 관찰(후성유전 시계)", "4,575명")],
  lim="결핍 진단을 받아 처방받은 영양제는 이 판정과 다릅니다. 드시던 약·영양제를 끊기 전에 담당 의사와 상의하세요."),
 dict(n=4, q="늙으면 다 당뇨 오죠?", v="아닙니다. 근육을 쓰는 사람은 다릅니다.",
  pts=["나이가 들수록 식후 혈당이 오르지만, 같은 나이 안에서도 차이가 크고 젊은 사람만큼 혈당을 처리하는 노인도 많습니다.",
       "22~73세 공장 노동자를 본 연구에서 운동·식사·약의 영향을 빼자 나이와 혈당의 관련이 크게 약해졌습니다.",
       "운동을 꾸준히 한 노인 남성의 당부하 검사 결과는 젊은 운동선수와 같았고, 운동하지 않은 노인보다 좋았습니다.",
       "건강한 노인은 쉴 때 심박수와 심장 크기가 젊은이와 거의 같고, 차이는 힘을 쓸 때 드러납니다."],
  st=[S("Rowe JW, Kahn RL, Science 1987", "10.1126/science.3299702", "종설(여러 연구 정리)", "—"),
      S("Geokas MC 외, Annals of Internal Medicine 1990", "10.7326/0003-4819-113-6-455", "학술회의 종설", "—")],
  lim="1987·1990년 종설이 인용한 개별 연구는 규모가 작습니다. 이미 당뇨가 있으면 운동 강도는 의사와 정하세요."),
 dict(n=5, q="손힘이 약해졌는데 괜찮아요?", v="한번 재 보세요. 손힘은 몸 전체 근력의 신호입니다.",
  pts=["17개국 139,691명을 약 4년 추적했습니다.",
       "악력(손으로 쥐는 힘)이 5kg 낮을수록 사망 위험이 16% 높았습니다(위험비 1.16).",
       "이 관련은 소득 수준이 다른 나라들에서 비슷하게 나타났습니다."],
  st=[S("Leong DP 외, Lancet 2015 (PURE 연구)", "10.1016/S0140-6736(14)62000-6", "다국가 추적 관찰", "139,691명")],
  lim="관찰 연구입니다. 저자들도 '근력을 키우면 사망이 줄어드는지는 더 연구가 필요하다'고 밝혔습니다."),
 dict(n=6, q="혼자 사는 게 편한데요?", v="편해도 일주일에 한 번은 사람을 만나세요.",
  pts=["70편·약 340만 명을 모은 분석에서 사회적 고립은 사망 가능성 29%, 외로움 26%, 혼자 사는 것 32% 높았습니다.",
       "148편·308,849명 분석에서는 사회적 관계가 강한 사람의 생존 가능성이 50% 높았고, 이는 흡연 같은 이미 알려진 위험 요인과 견줄 만했습니다.",
       "55세 이상 홀아비 4,486명 추적에서 사별 후 첫 6개월의 사망이 40% 많았습니다(Rowe & Kahn 1987이 인용)."],
  st=[S("Holt-Lunstad J 외, Perspectives on Psychological Science 2015", "10.1177/1745691614568352", "메타분석", "70편 약 340만 명"),
      S("Holt-Lunstad J 외, PLoS Medicine 2010", "10.1371/journal.pmed.1000316", "메타분석", "148편 308,849명"),
      S("Rowe JW, Kahn RL, Science 1987", "10.1126/science.3299702", "종설", "—")],
  lim="관찰 연구들의 종합이라 원인과 결과를 단정할 수는 없습니다. '일주일에 한 번'은 연구가 정한 횟수가 아니라 시작하기 쉬운 첫걸음으로 정한 것입니다."),
 dict(n=7, q="자식이 다 해 주니 편하죠?", v="할 수 있는 일은 직접 하세요. 스스로 정하는 힘이 건강을 지킵니다.",
  pts=["요양원 실험: 한 층 입주자에게는 '스스로 정할 수 있는 일'을 강조하고 다른 층에는 '직원이 해 드린다'고 강조했더니, 앞 층이 더 활발하고 행복했으며 그 차이가 18개월 동안 커졌습니다.",
       "평균 78세 72명의 퍼즐 실험: 말로 격려한 무리는 실력이 늘었고, 대신 해 준 무리는 오히려 떨어졌습니다.",
       "저자들은 '대신 해 주는 도움'이 무력감을 배우게 한다고 보았습니다."],
  st=[S("Rowe JW, Kahn RL, Science 1987 (Langer·Rodin, Avorn·Langer 실험 인용)", "10.1126/science.3299702", "종설(현장 실험 인용)", "요양원 입주자, 72명")],
  lim="1970~80년대 요양원 중심의 작은 실험입니다. 위험한 일(높은 곳, 무거운 짐)까지 혼자 하라는 뜻은 아닙니다."),
 dict(n=8, q="잠은 많이 잘수록 좋죠?", v="아닙니다. 너무 짧아도, 너무 길어도 좋지 않습니다.",
  pts=["16편·27개 코호트, 1,382,999명을 4~25년 추적한 연구를 모았습니다.",
       "짧게 자는 사람의 사망 위험은 1.12배, 길게 자는 사람은 1.30배였습니다."],
  st=[S("Cappuccio FP 외, Sleep 2010", "10.1093/sleep/33.5.585", "추적 연구 메타분석", "1,382,999명")],
  lim="'짧은 잠·긴 잠'의 기준은 연구마다 다릅니다. 오래 자는 것은 원인이라기보다 다른 병의 신호일 수 있어, 갑자기 잠이 늘었다면 진료를 받으세요."),
 dict(n=9, q="장수는 결국 유전이죠?", v="유전도 있지만, 내 몫도 큽니다. 학자들도 아직 비율을 다투는 중입니다.",
  pts=["족보 자료(수억 명)를 본 2018년 연구는 수명의 유전 비율을 10% 미만으로 봤습니다. 부부가 비슷한 환경을 고르는 효과를 빼면 유전 몫이 작아진다는 것입니다.",
       "2026년 연구는 사고·감염처럼 바깥 원인의 죽음을 빼고 계산하면 유전 비율이 50%를 넘는다고 봤습니다.",
       "유전자가 같은 일란성 쌍둥이도 나이가 들수록 DNA 메틸화(유전자 스위치)가 서로 달라집니다."],
  st=[S("Ruby JG 외, Genetics 2018", "10.1534/genetics.118.301613", "족보 자료 분석", "수억 명 가계도"),
      S("Shenhar B 외, Science 2026", "10.1126/science.adz1187", "수학 모형·쌍둥이 자료", "쌍둥이 코호트"),
      S("Jones MJ 외, Aging Cell 2015", "10.1111/acel.12349", "종설", "—")],
  lim="두 연구는 '유전 비율'을 정의하고 계산하는 방법이 달라 결과가 갈립니다. 어느 쪽이든 생활 습관이 바꿀 수 있는 부분은 남아 있습니다."),
 dict(n=10, q="몸 나이를 늦출 수 있어요?", v="조금은 됩니다. 다만 노인은 굶는 방식이 아니라 잘 먹고 움직이는 방식으로요.",
  pts=["혈액의 DNA 메틸화로 '몸 나이'를 재는 방법(후성유전 시계)이 있습니다.",
       "21~50세 비만이 아닌 220명을 2년간 무작위로 나눈 시험에서, 섭취 열량을 줄인 무리(실제 약 12% 감소)의 노화 속도 지표가 2~3% 느려졌습니다. 다만 다른 몸 나이 지표들에는 뚜렷한 변화가 없었고, 효과는 작았습니다.",
       "생선·채소·과일, 적당한 운동, 교육, 적정 체중이 몸 나이가 덜 빠른 것과 관련이 있었습니다."],
  st=[S("Jones MJ 외, Aging Cell 2015", "10.1111/acel.12349", "종설", "—"),
      S("Belsky DW 외, Nature Aging 2023 (CALERIE)", "10.1038/s43587-022-00357-y", "무작위 임상시험", "220명"),
      S("Quach A 외, Aging 2017", "10.18632/aging.101168", "단면 관찰", "4,575명")],
  lim="열량 제한 시험은 젊은·중년 성인 대상입니다. 노인에게 열량 제한을 권하는 근거가 아니며, 노인은 근육을 지키는 단백질과 충분한 식사가 먼저입니다."),
 dict(n=11, q="깜빡깜빡하는데 치매인가요?", v="대부분은 아닙니다. 그래도 한 번은 검사를 받으세요.",
  pts=["건강한 노인 약 80%는 가벼운 건망증이 정신 기능 변화의 전부이고, 신경세포가 크게 줄어드는 것은 정상 노화가 아니라 병의 특징입니다(1990년 종설).",
       "우리나라 65세 이상 치매 유병률은 9.15%로 추정됩니다(2024).",
       "약·감염 등 원인을 고치면 낫는 '되돌릴 수 있는 치매'는 원인상 가능한 경우가 9%, 실제로 나은 경우는 0.6%였습니다(39편 메타분석)."],
  st=[S("Geokas MC 외, Annals of Internal Medicine 1990", "10.7326/0003-4819-113-6-455", "학술회의 종설", "—"),
      S("Clarfield AM, Archives of Internal Medicine 2003", "10.1001/archinte.163.18.2219", "메타분석", "39편 7,042명"),
      S("중앙치매센터 2024 추정(보도)", "", "국가 추정치", "65세 이상")],
  lim="건망증과 치매는 혼자 구별하기 어렵습니다. 길을 잃거나 돈 계산이 갑자기 어려워지면 보건소 치매안심센터나 병원에서 검사받으세요."),
 dict(n=12, q="늙으면 혈관이 다 굳죠?", v="나이만 탓할 일이 아닙니다. 짜게 먹으면 더 빨리 굳습니다.",
  pts=["고혈압이 적은 중국 시골(광저우) 524명은 고혈압이 많은 도시(베이징) 주민보다 혈관 굳기(맥파 속도)가 낮고, 나이에 따라 덜 증가했습니다.",
       "1990년 종설은 이 도시 주민이 소금을 약 6배 더 먹었다고 요약했습니다.",
       "한국인의 하루 나트륨 섭취는 3,136mg으로 세계보건기구 권고(2,000mg)의 약 1.6배입니다(2023)."],
  st=[S("Avolio AP 외, Circulation 1985", "10.1161/01.cir.71.2.202", "두 지역 비교 관찰", "524명(+ 도시 비교군)"),
      S("Geokas MC 외, Annals of Internal Medicine 1990", "10.7326/0003-4819-113-6-455", "학술회의 종설", "—"),
      S("질병관리청 국민건강영양조사 2023(보도)", "", "국가 조사", "전 국민 표본")],
  lim="'소금 6배'는 1990년 종설의 요약 표현이며 원 논문 본문 수치는 확인 중입니다. 두 지역은 소금 말고도 생활이 달라, 차이를 모두 소금 탓으로 볼 수는 없습니다.",
  chk="본문 확인 필요"),
]

KIND_HELP = [("무작위 임상시험", "사람을 무작위로 나눠 한쪽에만 처방한 시험. 원인과 결과를 가장 잘 가립니다."),
             ("메타분석", "여러 연구를 모아 한 번에 계산한 것. 모은 연구가 관찰 연구면 결론도 '관련성'입니다."),
             ("추적·단면 관찰", "있는 그대로 지켜본 연구. '이런 사람이 덜 아팠다'는 관련성이지 원인 증명은 아닙니다."),
             ("종설", "여러 연구를 전문가가 정리한 글. 개별 숫자는 원래 연구에서 나옵니다.")]

cards = []
for e in EPS:
    pts = "".join(f"<li>{E(p)}</li>" for p in e["pts"])
    sts = []
    for s in e["st"]:
        link = f' <a href="https://doi.org/{E(s["doi"])}" target="_blank" rel="noopener">원문(DOI)</a>' if s["doi"] else ""
        sts.append(f'<li><b>{E(s["cite"])}</b>{link}<br><span class="k">{E(s["kind"])} · {E(s["who"])}</span></li>')
    chk = e.get("chk", "초록 확인")
    yt = f'<a class="yt" href="https://youtube.com/shorts/{e["yt"]}" target="_blank" rel="noopener">영상 보기</a>' if e.get("yt") else '<span class="soon">영상 준비 중</span>'
    cards.append(f'''<article class="ep" id="a{e["n"]}">
  <header><span class="g">{e["n"]}편</span><span class="d">확인: {E(chk)}</span></header>
  <h2>{E(e["q"])}</h2>
  <p class="v"><b>정해드림</b> {E(e["v"])}</p>
  <ol class="five">{pts}</ol>
  <p class="st"><b>한계</b> {E(e["lim"])}</p>
  <details><summary>원 논문 {len(e["st"])}편</summary><ul class="src">{"".join(sts)}</ul></details>
  {yt}
</article>''')

kinds = "".join(f"<li><b>{E(k)}</b> — {E(t)}</li>" for k, t in KIND_HELP)

page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>노화 근거 방 · 무엇이든 정해드림</title>
<meta name="description" content="영상 속 의사의 판정, 논문 원문까지. 노화 시리즈 편마다 근거 숫자와 원 논문(DOI), 연구 방식, 한계를 모았습니다.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700&display=swap">
<style>
:root{{ --bg:#fbf7ef; --ink:#1d1a16; --muted:#6b645a; --line:#e6ded0; --accent:#e8b400; --card:#ffffff; --red:#e0453a; --soft:#fff6d6; --blue:#2b7fd1; }}
@media (prefers-color-scheme: dark){{ :root{{ color-scheme:dark; --bg:#17150f; --ink:#f3ede2; --muted:#a79f92; --line:#33302a; --card:#221f19; --soft:#2c2614; }} }}
[hidden]{{display:none!important}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Sans KR",system-ui,sans-serif;padding:24px 16px 40px;display:flex;flex-direction:column;align-items:center;gap:18px;line-height:1.6}}
a{{color:inherit}}
.top{{width:min(100%,640px);display:flex;justify-content:space-between;align-items:center;font-size:15px}}
.top a{{color:var(--muted);text-decoration:none}}
h1{{font-family:"Black Han Sans","Noto Sans KR",sans-serif;font-weight:400;font-size:clamp(34px,10vw,50px);line-height:1.1;margin:4px 0 0;text-align:center}}
.lead{{margin:0;text-align:center;font-size:17px;font-weight:700}}
.lead b{{color:var(--red)}}
.warn{{width:min(100%,640px);box-sizing:border-box;border:2px solid var(--red);border-radius:14px;padding:12px 16px;font-size:15px}}
.warn b{{color:var(--red)}}
.how{{width:min(100%,640px);box-sizing:border-box;background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:12px 16px;font-size:15px}}
.how ul{{margin:6px 0 0;padding-left:20px}}
.list{{width:min(100%,640px);display:flex;flex-direction:column;gap:14px}}
.ep{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 18px;box-sizing:border-box}}
.ep header{{display:flex;gap:8px;align-items:center;font-size:13px;color:var(--muted)}}
.ep .g{{background:var(--ink);color:var(--bg);border-radius:999px;padding:2px 10px;font-weight:700}}
.ep h2{{font-size:20px;line-height:1.35;margin:8px 0 6px}}
.v{{margin:0 0 10px;font-size:16.5px;font-weight:700}}
.v b{{display:inline-block;background:var(--accent);color:#1d1a16;border-radius:6px;padding:0 8px;margin-right:6px}}
.five{{margin:0;padding-left:0;list-style:none;display:flex;flex-direction:column;gap:8px;font-size:15.5px}}
.five li{{padding:8px 10px;border-radius:10px;background:var(--bg);border:1px solid var(--line);overflow-wrap:anywhere}}
.st{{margin:10px 0 0;font-size:14.5px;padding:8px 10px;border-left:4px solid var(--accent);background:var(--soft);border-radius:6px}}
.st b{{margin-right:6px}}
details{{margin-top:10px;font-size:14.5px}}
summary{{cursor:pointer;font-weight:700}}
.src{{margin:6px 0 0;padding-left:20px;overflow-wrap:anywhere;display:flex;flex-direction:column;gap:6px}}
.src a{{color:var(--blue);font-weight:700}}
.src .k{{color:var(--muted);font-size:13.5px}}
.yt{{display:inline-block;margin-top:12px;font-weight:700;font-size:15px;padding:9px 16px;border-radius:10px;background:var(--red);color:#fff;text-decoration:none}}
.soon{{display:inline-block;margin-top:12px;font-size:14px;color:var(--muted)}}
footer{{width:min(100%,640px);font-size:13px;color:var(--muted);text-align:center}}
a:focus-visible,summary:focus-visible{{outline:3px solid var(--accent);outline-offset:2px}}
</style>
</head>
<body>
<nav class="top"><a href="../">← 무엇이든 정해드림</a><a href="../news/">시사 근거 방 →</a></nav>
<h1>노화 근거 방</h1>
<p class="lead">의사의 판정, <b>논문 원문</b>까지.</p>
<div class="warn">
  <b>먼저 읽어 주세요.</b> 영상 속 의사와 노부부는 <b>AI로 만든 연출 인물</b>이며 실제 의사가 아닙니다.
  이 방은 연구 결과를 옮긴 것이고 진료를 대신하지 않습니다. 드시는 약·치료는 담당 의사와 상의하세요.
</div>
<div class="how">
  편마다 영상에서 의사가 정해 준 한 마디, 그 근거 숫자, 원 논문, 그리고 <b>한계</b>를 함께 적었습니다.
  <ul>{kinds}</ul>
  <ul>
    <li>숫자는 논문 초록·학술지 원문에서 확인한 값만 씁니다. 확인이 덜 된 것은 「확인: 본문 확인 필요」로 표시합니다.</li>
    <li>틀린 곳이나 더 새로운 연구가 있으면 영상 댓글로 알려 주세요. 고치면 아래 「고친 기록」에 남깁니다.</li>
  </ul>
</div>
<main class="list">
{"".join(cards)}
</main>
<footer>
  <p><b>고친 기록</b><br>2026.10.05 노화 근거 방 열림(12편 근거).</p>
  <p>무엇이든 정해드림 · 마지막 갱신 2026-10-05</p>
</footer>
</body>
</html>
'''
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(EPS), "편", sum(len(e["st"]) for e in EPS), "논문 인용")
