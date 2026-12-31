import json, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'REF'
B = f'https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_07g3/'
def img(n, lab=None):
    lab = lab or f'{n}번'
    return (f'<img src="{B}q{n}.png" alt="2026년 7월 고3 영어 모의고사 {lab} 발문 지문 선택지 해석 어휘">\n'
            '<p class="cap">발문·지문·선택지·해석·어휘</p>\n')
S = {}
S['21'] = '<h2>21번 · 함축 의미 추론 [2점]</h2>\n' + img(21) + '''<h3>① 지문 구조</h3>
<p><b>현상</b> 자기 어려움은 잘 알면서 남의 어려움은 못 보면, 성공한 사람에게 특별한 비결이 있다고 착각한다 → <b>문제</b> 누군가를 실제보다 비범하게 보면, 그가 특별한 재능이 없는 분야의 의견까지 과대평가한다(헤지펀드 매니저의 정치관, 정치인의 투자 조언) → <b>결론</b> 재능을 인정받아야 할 사람과 생각이 결코 의심받아선 안 될 사람은 다르다 → 밑줄: 오렌지는 먹고 껍질은 버려라.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">There’s an important difference between someone whose specific talent should be <b>celebrated</b> versus someone whose ideas should <b>never be questioned</b>.</span><br>알맹이(그 사람의 특정 재능)는 취하고, 껍질(전문 분야 밖의 의견)은 버리라는 뜻입니다. → <b>⑤ 누군가의 재능에 대한 감탄과 그 사람이 하는 모든 말의 수용을 구분하라</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 명성과 부보다 진정한 성취를 추구하라 <span class="x">— 성공의 '목표'가 아니라 성공한 사람을 '바라보는 태도'에 관한 글입니다.</span></li>
<li>② 갈등이 상황을 악화시키면 전문가의 의견을 믿어라 <span class="x">— 오히려 전문 분야 밖의 말은 믿지 말라는 글입니다.</span></li>
<li>③ 조언의 요점에 집중하고 세부 사항은 버려라 <span class="x">— 오렌지·껍질을 '요점·세부'로 바꾼 그럴듯한 함정. 기준은 요점이 아니라 '그 사람이 전문가인 분야인가'입니다.</span></li>
<li>④ 남의 성공을 깎아내리지 말고 자신이 잘하는 것을 소중히 하라 <span class="x">— 글에 나오는 단어(expert, unskilled)를 섞었지만 초점이 다릅니다.</span></li>
<li class="ans">⑤ 재능에 대한 감탄과 그 사람의 모든 말을 받아들이는 것을 구분하라 <span class="o">— 정답.</span> celebrated ↔ admiration, never be questioned ↔ acceptance of everything</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Only when</b> you get to know someone well <b>do you realize</b> the best you can do in life is to become an expert at some things while remaining unskilled at others</span><br>Only when ~이 문두에 오면 주절이 '조동사 + 주어 + 동사'로 도치됩니다(do you realize). '~하고 나서야 비로소 …을 깨닫는다'.</div>
<div class="tip"><b>함축 의미 공략법</b> 비유적 밑줄(오렌지/껍질)은 바로 앞 문장의 대조(celebrated vs never questioned)를 그대로 옮긴 것입니다. 대조쌍 두 개를 모두 담은 선택지를 고르세요. ③처럼 비유를 '글자 그대로' 다른 말로 바꾼 선택지가 가장 흔한 함정입니다.</div>'''

S['29'] = '<h2>29번 · 어법 [2점]</h2>\n' + img(29) + '''<h3>① 지문 구조</h3>
<p><b>현황</b> 의학 연구는 주로 질병 과정에, 마음-몸 연구도 스트레스·트라우마 같은 부정적 결과에 집중해 왔다 → <b>전환</b> 웰빙과 질병은 부분적으로만 겹치는 원인을 가질 수 있고, 건강한 상태의 몸을 이해하려는 시도는 패러다임 전환이다 → <b>예</b> 웰빙이 호르몬 분비에 미치는 영향은 스트레스의 영향과 단순히 반대가 아니다.</p>
<h3>② 정답: ⑤ those → that</h3>
<div class="key"><span class="en"><b>the impact</b> of well-being on secretion patterns … is not just the opposite to ⑤ <b>those</b> of stress and distress.</span><br>비교 대상은 the impact(단수)입니다. '스트레스와 고통의 영향'을 받는 대명사이므로 단수 <b>that</b>이 와야 합니다(that of stress = the impact of stress).</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① has <span class="x">— 주어는 the focus(단수), of much of the research …는 수식어. 단수 동사 has가 맞습니다.</span></li>
<li>② detailing <span class="x">— a large body of research (that details) …: 연구가 관계를 '상세히 설명하는' 능동이므로 현재분사가 맞습니다.</span></li>
<li>③ attempting <span class="x">— and 뒤 새 절의 주어 자리. 동명사구 attempting to understand … 가 주어, 동사는 is입니다.</span></li>
<li>④ that <span class="x">— the intriguing possibility <b>that</b> + 완전한 절: 동격의 that이 맞습니다.</span></li>
<li class="ans">⑤ those <span class="o">— 정답(틀린 것).</span> 단수 the impact를 받는 that</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">… may not merely mirror <b>those</b> underlying disease and illness.</span><br>여기서는 앞의 the physiological mechanisms(복수)를 받으므로 those가 맞습니다. 같은 글 안에서 those가 맞는 곳(④ 뒤)과 틀린 곳(⑤)을 대비해 보세요.</div>
<div class="tip"><b>어법 공략법</b> that/those 밑줄은 <b>무엇을 받는지</b> 앞에서 찾아 수를 맞추세요. 비교 구문(the opposite to, than, as)에서 자주 나옵니다.</div>'''

S['30'] = '<h2>30번 · 문맥상 낱말의 쓰임 [2점]</h2>\n' + img(30) + '''<h3>① 지문 구조</h3>
<p><b>주제</b> 구별(distinction)은 정체성을 정의해 준다 → <b>예</b> 12~13세까지 아이들은 부모의 연장선(부모가 입히는 대로 입고, 해 주는 대로 먹음) → 부모의 복제품은 아니지만 스스로를 구별하려고 한 것은 별로 없다 → <b>전환</b> 어른이 되는 것은 고유한 자아를 정의하는 것 → 그래서 10대는 반항한다 → 정체성의 경계를 만든다.</p>
<h3>② 정답: ③ much → little</h3>
<div class="key"><span class="en">They’re not clones of their parents (children certainly talk back …), but they’ve done ③ <b>much</b> to differentiate themselves. Part of becoming an adult, <b>though</b>, is about defining a unique self.</span><br>but 앞이 '복제품은 아니다'(어느 정도 차이 인정)이므로 but 뒤는 '그래도 스스로를 구별하려고 한 건 <b>별로 없다(little)</b>'가 되어야 합니다. 뒤 문장의 though(그러나 어른이 되는 건 …)와도 이어집니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① identical <span class="x">— 모두가 '똑같다면' 자아 감각을 갖기 어렵다. 적절합니다.</span></li>
<li>② extensions <span class="x">— 부모가 입히고 먹이는 대로 사는 아이들은 부모의 '연장선'. 적절합니다.</span></li>
<li class="ans">③ much <span class="o">— 정답(부적절).</span> but 앞뒤 흐름 → little</li>
<li>④ rebel <span class="x">— 고유한 자아를 정의하려고 10대는 '반항한다'(비건, 나쁜 친구, 지루한 표정). 적절합니다.</span></li>
<li>⑤ boundary <span class="x">— 자기 정체성이 시작되고 부모의 것이 끝나는 '경계'. 적절합니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>If</b> everyone <b>were</b> identical, it <b>would be</b> hard to have any sense of self.</span><br>가정법 과거: 현재 사실(모두가 똑같지 않다)의 반대를 가정합니다.</div>
<div class="tip"><b>어휘 공략법</b> much/little처럼 '정도'를 나타내는 말이 밑줄이면 <b>but·though 같은 역접어 앞뒤</b>를 확인하세요. 역접 앞(어느 정도 인정) → 역접 뒤(그래도 부족하다)의 흐름이 맞아야 합니다.</div>'''

S['42'] = '<h2>42번 · 장문 어휘 [2점] (41번 제목 포함, 41번 3점)</h2>\n' + img('41-42', '41~42번') + '''<h3>① 지문 구조</h3>
<p><b>도입</b> 주화의 도입은 중요한 기술 발전(기원전 7세기 리디아) → <b>장점</b> 무게와 순도가 균일해서 상인이 직접 감정할 필요가 없었다 → <b>추정</b> 초기 주조자 상당수는 민간인(상인·금속 세공인) → 주화는 상인의 편의를 위해 정치 권력보다 먼저 쓰였을 것 → <b>질문</b> 그럼 왜 왕들이 직접 주조소를 운영하고 민간 경쟁자를 (e)___했나? → 독점 주조료와 변조에서 나오는 수익 때문.</p>
<h3>② 정답: ⑤ (e) legalize → outlaw</h3>
<div class="key"><span class="en">Why then would ancient kings operate their own mints and (e) <b>legalize</b> private competitors? … to have a fruitful source of revenue from <b>monopoly</b> minting fees</span><br>'독점' 주조료로 수익을 얻으려면 민간 경쟁자를 '합법화'하는 것이 아니라 <b>불법화(outlaw)</b>해야 합니다. monopoly가 결정적 단서입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>(a) advantage <span class="x">— 무게·순도가 균일하다는 큰 '장점'. 적절합니다.</span></li>
<li>(b) negligible <span class="x">— 기준에 맞는 주화라서 감정하지 않아도 위험이 '무시할 만했다'. 적절합니다.</span></li>
<li>(c) private <span class="x">— 상인·금속 세공인이었을 것이라는 뒤 문장과 맞는 '민간' 주조자. 적절합니다.</span></li>
<li>(d) convenience <span class="x">— 주화는 상인의 '편의'에 도움이 되어 국가 주조소보다 먼저 쓰였다. 적절합니다.</span></li>
<li class="ans">(e) legalize <span class="o">— 정답(부적절).</span> monopoly minting fees → outlaw</li>
</ul>
<h3>④ 41번 제목도 함께 [3점]</h3>
<div class="key">주화는 상인들의 실용적 필요에서 시작되었고, 왕들은 수익을 위해 주조를 독점했다(얼굴까지 새김) → <b>① Coinage: How It Evolved from Practical Necessity to Royal Power</b>. ③(주화가 신뢰를 보장하지 못했다)은 오히려 균일한 주화가 신뢰를 주었다는 내용과 반대이고, ⑤는 너무 넓은 제목입니다.</div>
<div class="tip"><b>장문 어휘 공략법</b> 의문문 속 밑줄(Why then would ancient kings … (e) …?)은 <b>바로 뒤 답변 문장</b>(monopoly)과 맞춰 보세요. 독점과 경쟁자 합법화는 함께 갈 수 없습니다.</div>'''

S['31'] = '<h2>31번 · 빈칸 추론(단어) [2점]</h2>\n' + img(31) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>빈칸 문장(주제)</b> 정치와 경제는 ______을 다루는 방식이 근본적으로 다르다 → 예: 시내버스 요금이 너무 낮아 낡은 버스를 교체할 수 없으면, 경제 논리로는 장기적으로 요금을 올려야 한다 → 그러나 요금 인상에 반대하는 정치인은 다음 선거에서 표를 얻는다 → 결과는 한꺼번에가 아니라 시간에 걸쳐 퍼져서, 몇 년 뒤에야 승객이 배차 간격이 길어진 것을 알아챈다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">the logical economic conclusion <b>for the long run</b> … the votes of bus riders <b>at the next election</b> … the consequences … will be <b>spread out over time</b>. It may be <b>some years</b> before …</span><br>경제는 장기(long run)를, 정치는 다음 선거(단기)를 봅니다. 두 영역이 다르게 다루는 것은 <b>③ time(시간)</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① faith <span class="x">— 신념·믿음은 나오지 않습니다.</span></li>
<li>② space <span class="x">— 버스 '노선'이 떠오르는 함정. 공간 이야기는 없습니다.</span></li>
<li class="ans">③ time <span class="o">— 정답.</span> long run, next election, over time, some years</li>
<li>④ news <span class="x">— 언론 보도는 나오지 않습니다.</span></li>
<li>⑤ ownership <span class="x">— 시(市)가 버스를 소유한다는 점(municipal)을 이용한 함정입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">It may be some years <b>before</b> enough buses start breaking down …, <b>for</b> the bus riders <b>to notice</b> that …</span><br>It is[may be] + 시간 + before ~: '~하기까지 시간이 걸린다'. for the bus riders는 to notice의 의미상 주어입니다.</div>
<div class="tip"><b>빈칸 공략법</b> 첫 문장 빈칸은 글 전체의 주제입니다. 예시에서 <b>반복되는 공통 개념</b>(long run, next election, over time, years)을 한 단어로 묶으세요.</div>'''

S['32'] = '<h2>32번 · 빈칸 추론(구) [3점]</h2>\n' + img(32) + '''<h3>① 빈칸 문장의 역할</h3>
<p>건축은 아이디어를 탐구하는 전통이 가장 풍부하다 → 사회적 의제를 가진 비전 건축 vs 지어질 의도가 거의 없는 페이퍼 건축 → 아이디어에서 현실로 넘어온 예: Eisenman의 House VI(실용성보다 형식을 극단적으로 우선) → 의뢰인은 실용적 문제가 많았지만 그런 '개념적인 건물'에 사는 것을 좋아했다 → House VI는 사람이 거의 살 수 있는 타협 없는 건축 예술 작품 → <b>빈칸 문장</b>: 마치 주인이 ______ 것 같았다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">still loved living in such a <b>conceptual building</b> … an uncompromising piece of <b>architectural art</b> someone could nearly live in.</span><br>집이라기보다 '개념(아이디어)' 그 자체에 산 셈입니다 → <b>② 건물이 아니라 하나의 아이디어 속에서 살았다</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 건축 예술을 존중하지 않았다 <span class="x">— 오히려 개념적 건물에 사는 것을 좋아했습니다.</span></li>
<li class="ans">② 건물이 아니라 아이디어 속에서 살았다 <span class="o">— 정답.</span> conceptual building, idea → reality</li>
<li>③ 생활 공간을 경제적 자산으로 여겼다 <span class="x">— economic reasons라는 단어를 이용한 함정입니다(다른 건물이 지어지지 못한 이유).</span></li>
<li>④ 실용성에 최적화된 건물을 원했다 <span class="x">— 정반대입니다. House VI는 실용성보다 형식을 우선했습니다.</span></li>
<li>⑤ 건축가의 원래 개념을 베꼈다 <span class="x">— 주인이 개념을 베꼈다는 내용은 없습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">House VI is unusual because it was intentionally an uncompromising piece of architectural art someone <b>could nearly live in</b>.</span><br>art (that) someone could nearly live in: 목적격 관계대명사가 생략되고 전치사 in이 끝에 남았습니다. '사람이 거의 살 수 있을 정도의 예술 작품'.</div>
<div class="tip"><b>빈칸 공략법</b> It was as though ~(마치 ~인 것 같았다)는 앞 내용을 <b>비유적으로 요약</b>합니다. 앞의 핵심어(idea, conceptual, art)를 담은 선택지를 고르세요.</div>'''

S['33'] = '<h2>33번 · 빈칸 추론(구) [3점]</h2>\n' + img(33) + '''<h3>① 빈칸 문장의 역할</h3>
<p>행동과 기대는 상호 이익으로 맞춰질 수 있다 → 예: 초기 자동차 시대, 모두가 다른 사람이 오른쪽(또는 왼쪽)으로 달릴 거라 예상하는 규범 → 어느 쪽인지보다 '맞추는 것'이 중요, 벗어나면 대가가 커서 규범은 스스로 강화된다 → 다른 사람들이 어떻게 할지에 대한 기대가 어느 쪽으로 달릴지 결정했다 → <b>빈칸 문장</b>: 동시에 그 기대 자체도 ______ 였다 → 그래서 인과관계는 양방향으로 흘렀다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">empirical expectations about what other people would do played a crucial causal role … At the same time, those expectations were themselves ______. Hence <b>causality flowed in both directions</b>.</span><br>기대 → 행동(첫 번째 방향), 그리고 행동 → 기대(두 번째 방향)가 있어야 '양방향'입니다. 기대는 <b>④ 다른 사람들이 선택한 행동의 산물</b>이었습니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 공익을 우선하는 규범 <span class="x">— 상호 '이익(self-interest)'이 출발점이지 공익 우선이 아닙니다.</span></li>
<li>② 지리적 요인에 따른 사회적 제약 <span class="x">— 지역마다 규범이 다르다는 말을 이용한 함정. 지리가 원인이라고 하지 않았습니다.</span></li>
<li>③ 법과 제도로 강화된 패턴 <span class="x">— 규범은 스스로 강화된다(self-enforcing)고 했습니다.</span></li>
<li class="ans">④ 다른 개인들이 선택한 행동의 산물 <span class="o">— 정답.</span> 행동 → 기대 방향</li>
<li>⑤ 개인적 선호로 일관되게 형성된 믿음 <span class="x">— 기대는 '경험적(empirical)', 즉 남의 행동을 보고 생긴 것입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">deviations from the expected behavior are extremely costly, …, so there are strong incentives to adopt a norm and follow it, <b>making it self-enforcing</b>.</span><br>, making ~: 앞 내용 전체의 결과를 나타내는 분사구문. make + 목적어 + 형용사(self-enforcing).</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸 바로 뒤 <b>Hence(그러므로)</b> 문장이 빈칸의 결론입니다. 'both directions'가 되려면 앞 문장(기대→행동)의 <b>역방향</b>이 빈칸에 와야 합니다.</div>'''

S['34'] = '<h2>34번 · 빈칸 추론(절) [3점]</h2>\n' + img(34) + '''<h3>① 빈칸 문장의 역할</h3>
<p>포식자-먹잇감의 상호작용은 결국 죽음으로 끝난다 → 반면 같은 종끼리의 경쟁은 싸움이 커지기 전에 누가 더 강한지 신호로 확인한다(이긴 쪽도 다치니까) → 누가 이길지 판단되면 질 쪽이 즉시 복종하거나 도망 → <b>빈칸 문장</b>: ______일 때만 실제 몸싸움으로 번진다 → 인간의 잦은 전쟁은 양측이 누가 이길지 합의하지 못하는 경우가 많다는 증거다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">it is in both parties’ interests to <b>determine who would win</b> … the fact that warfare is so common testifies to the frequency with which the two sides are <b>unable to agree on who would win</b> a fight.</span><br>누가 이길지 판단이 안 서는 경우 = 경쟁자들이 <b>④ 대등해 보일 때(equally matched)</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 양측이 큰 비용을 치를 때 <span class="x">— 비용이 크면 오히려 싸움을 피합니다. 결과와 원인을 뒤바꾼 함정입니다.</span></li>
<li>② 한쪽이 다른 쪽을 위협하려 할 때 <span class="x">— 위협(신호)은 싸움을 막는 장치라고 했습니다.</span></li>
<li>③ 자원이 완전히 없어질 때 <span class="x">— 자원의 고갈은 나오지 않습니다.</span></li>
<li class="ans">④ 경쟁자들이 대등해 보일 때 <span class="o">— 정답.</span> unable to agree on who would win</li>
<li>⑤ 분명한 신호가 한 개체의 우위를 확립할 때 <span class="x">— 정반대입니다. 우위가 분명하면 질 쪽이 물러나 싸움이 없습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Only when</b> ______ <b>does a conflict</b> over resources <b>escalate</b> into actual physical combat.</span><br>Only when 절이 앞으로 나와 주절이 does + 주어 + escalate로 도치되었습니다. '~할 때에만 비로소 …한다'.</div>
<div class="tip"><b>빈칸 공략법</b> Only when ~ 빈칸은 <b>예외 조건</b>입니다. '보통은 신호로 해결된다'의 반대 상황, 즉 신호로 승부가 안 나는 경우를 찾으세요. 마지막 문장(unable to agree on who would win)이 답을 확인해 줍니다.</div>'''

S['36'] = '<h2>36번 · 글의 순서 [2점]</h2>\n' + img(36) + '''<h3>① 단서 정리</h3>
<table>
<tr><th>단락</th><th>첫머리 단서</th><th>무엇을 받나</th></tr>
<tr><td>주어진 글</td><td class="l">동물 생리학에서 <b>size matters</b>. 쥐 같은 작은 동물과 코끼리 같은 큰 동물의 환경 스트레스는 다르다</td><td class="l">→ 왜 다른지 설명이 이어질 차례</td></tr>
<tr><td>(C)</td><td class="l"><b>It all comes down to a little math</b> ― 표면적 대 부피 비율</td><td class="l">It = 크기에 따른 차이 → 주어진 글 바로 뒤</td></tr>
<tr><td>(B)</td><td class="l">배설 습관도 <b>surface-to-volume ratio</b>의 영향, 큰 동물은 노폐물을 더 오래 저장</td><td class="l">(C)의 비율 개념을 배설에 적용 → (C) 뒤</td></tr>
<tr><td>(A)</td><td class="l"><b>Their plumbing</b>은 물을 아끼도록 진화 … On the other hand, smaller animals …</td><td class="l">Their = (B)의 large animals like elephants → (B) 뒤</td></tr>
</table>
<h3>② 정답: ⑤ (C)-(B)-(A)</h3>
<div class="key">크기가 중요하다 → (C) 표면적 대 부피 비율이라는 간단한 수학 → (B) 배설 습관도 이 비율의 영향, 큰 동물은 노폐물을 오래 저장 → (A) 그들(큰 동물)의 소화관은 물을 아끼도록 효율적, 반면 작은 동물은 속도 중심.</div>
<h3>③ 오답 순서가 안 되는 이유</h3>
<ul class="ch">
<li>(A)로 시작(①) <span class="x">— Their plumbing의 Their가 쥐와 코끼리 중 누구인지 알 수 없습니다. 큰 동물만 따로 언급한 (B)가 먼저 와야 합니다.</span></li>
<li>(B)로 시작(②, ③) <span class="x">— (B)가 쓰는 surface-to-volume ratio는 (C)에서 먼저 설명되어야 합니다.</span></li>
<li>(C)-(A)-(B)(④) <span class="x">— (C)는 '작은 친구들'로 끝나는데 (A)의 Their plumbing이 물을 아낀다는 건 큰 동물 이야기라 어긋납니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>Their·They</b> 같은 대명사가 단락 첫머리에 있으면, 그 대상이 바로 앞 단락의 '마지막 주인공'인지 확인하세요. (B)의 마지막 주인공은 large animals입니다.</div>'''

S['37'] = '<h2>37번 · 글의 순서 [3점]</h2>\n' + img(37) + '''<h3>① 단서 정리</h3>
<table>
<tr><th>단락</th><th>첫머리 단서</th><th>무엇을 받나</th></tr>
<tr><td>주어진 글</td><td class="l">숲이 파괴되면 서식지 손실, 기후 변화, 탄소 흡수원 감소, 생태계 균형 파괴</td><td class="l">→ 문제의 심각성 제시</td></tr>
<tr><td>(B)</td><td class="l"><b>Recognizing the severity of deforestation</b>, 다양한 기술을 쓰는 것이 필수 … 기술 발전이 새 방법을 제공</td><td class="l">주어진 글의 피해를 '심각성'으로 받음 → 주어진 글 바로 뒤</td></tr>
<tr><td>(A)</td><td class="l">From satellite imaging to machine learning algorithms, <b>these tools</b> … 핵심 기술은 <b>remote sensing</b></td><td class="l">these tools = (B)의 technologies → (B) 뒤</td></tr>
<tr><td>(C)</td><td class="l"><b>Satellites</b> equipped with high-resolution sensors … 실시간 탐지</td><td class="l">(A) 끝 remote sensing을 구체화 → 맨 끝</td></tr>
</table>
<h3>② 정답: ② (B)-(A)-(C)</h3>
<div class="key">산림 파괴의 피해 → (B) 심각성을 인식해 다양한 기술 활용이 필수 → (A) 이 도구들이 감시·관리를 가능하게 했고, 핵심은 원격 탐사 → (C) 고해상도 센서를 단 위성이 실시간으로 불법 벌목 등을 탐지.</div>
<h3>③ 오답 순서가 안 되는 이유</h3>
<ul class="ch">
<li>(A)로 시작(①) <span class="x">— these tools가 가리킬 기술이 아직 나오지 않았습니다.</span></li>
<li>(B)-(C)-(A)(③) <span class="x">— (C)의 Satellites는 (A) 끝의 remote sensing이 먼저 나와야 '그 예'로 읽힙니다.</span></li>
<li>(C)로 시작(④, ⑤) <span class="x">— 기술 이야기 없이 위성이 갑자기 등장합니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> 일반 → 구체로 내려가는 흐름입니다. technologies(일반) → these tools, remote sensing(범주) → satellites(구체적 예). 단락 끝에 등장한 새 개념이 다음 단락의 첫 단어가 되는지 보세요.</div>'''

S['38'] = '<h2>38번 · 문장 삽입 [2점]</h2>\n' + img(38) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<p><b>But</b> solving the total dependency ratio by having fewer children is clearly <b>the worst way</b> of addressing the problem.<br>→ But으로 시작하므로 앞에는 '아이가 줄면 좋은 점'이 있어야 하고, 뒤에는 '왜 최악인지' 근거가 와야 합니다.</p>
<h3>② 위치별 점검</h3>
<table>
<tr><th>위치</th><th>앞 / 뒤</th><th>판단</th></tr>
<tr><td>①</td><td class="l">앞: 양로원은 늘지만 보육원·학교 자원은 덜 든다 / 뒤: 기저귀 공장을 성인용으로 전환</td><td class="l">× 긍정적 효과 설명이 계속됨</td></tr>
<tr><td>②</td><td class="l">앞: 기저귀 공장 전환(긍정적 효과의 마지막 예) / 뒤: 아이는 자원을 쓰고 당장 돌려주지 않는다</td><td class="l">○ 긍정 → But 최악 → 근거 시작</td></tr>
<tr><td>③</td><td class="l">앞: 아이는 자원을 쓴다 / 뒤: <b>But</b> 그들은 미래의 일꾼</td><td class="l">× But이 연달아 나와 흐름이 꼬임</td></tr>
<tr><td>④·⑤</td><td class="l">미래의 일꾼 → 노인 돌봄은 도덕적, 청소년 교육은 미래의 씨앗</td><td class="l">× 이미 근거가 진행 중</td></tr>
</table>
<h3>③ 정답: ②</h3>
<div class="key">아이가 줄면 부양비가 약간 좋아지고, 공장도 성인용 기저귀로 전환할 수 있다 → <b>[주어진 문장] 하지만 아이를 덜 낳아 부양비를 해결하는 건 최악의 방법이다</b> → 아이는 자원을 쓰고 당장 돌려주지 않지만 → 미래의 일꾼이다 → 청소년에 대한 투자는 미래의 씨앗을 강화하는 것.</div>
<div class="tip"><b>삽입 공략법</b> 주어진 문장이 But으로 시작하면 <b>앞 내용과 반대 방향으로 꺾이는 지점</b>을 찾으세요. ③ 뒤에 원래 있던 But과 겹치지 않는 자리인지도 함께 확인합니다.</div>'''

S['39'] = '<h2>39번 · 문장 삽입 [3점]</h2>\n' + img(39) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<p>Most of us do <b>not</b> have access to have <b>such extensive cultural memory banks</b>: we are dependent upon <b>the short attention spans</b> of our contemporary knowledge-making technologies.<br>→ 앞에는 '그런 광범위한 문화적 기억 저장소'(원주민 공동체의 예)가, 뒤에는 '짧은 주의 지속 시간'을 받는 말이 와야 합니다.</p>
<h3>② 위치별 점검</h3>
<table>
<tr><th>위치</th><th>앞 / 뒤</th><th>판단</th></tr>
<tr><td>①</td><td class="l">자연의 변화는 문화적 기억에 기록된다 / Snowchange 협동조합 소개</td><td class="l">× 예시가 아직 시작 전</td></tr>
<tr><td>②·③</td><td class="l">원주민 공동체의 기후 변화 기록(소나무 호수가 자작나무로)</td><td class="l">× 예시 진행 중</td></tr>
<tr><td>④</td><td class="l">앞: 이렇게 환경 변화 인식이 원주민 역사·지식에 담긴다 / 뒤: All too often, <b>this blinds us</b> to deeper, longer changes</td><td class="l">○ such extensive cultural memory banks ← 앞, this(짧은 주의) → 뒤</td></tr>
<tr><td>⑤</td><td class="l">앞: this blinds us … / 뒤: 기후 변화가 그 예</td><td class="l">× this가 가리킬 말이 앞에 없음</td></tr>
</table>
<h3>③ 정답: ④</h3>
<div class="key">원주민은 환경 변화를 문화적 기억에 담는다 → <b>[주어진 문장] 우리 대부분은 그런 기억 저장소가 없고, 현대 기술의 짧은 주의 지속 시간에 의존한다</b> → 이것(짧은 주의)이 우리를 더 깊고 긴 변화에 눈멀게 한다 → 기후 변화가 그 예.</div>
<div class="tip"><b>삽입 공략법</b> 주어진 문장의 <b>such</b>(그런)는 앞 내용을, ④ 뒤 문장의 <b>this</b>는 주어진 문장을 가리킵니다. 지시어 두 개가 앞뒤로 동시에 맞는 자리가 정답입니다.</div>'''

S['40'] = '<h2>40번 · 요약문 완성 [2점]</h2>\n' + img(40) + '''<h3>① 요약문 구조</h3>
<p>Unlike earlier forms of media, where audience feedback was not direct enough to indicate genuine <b>(A)</b>, digital media allows an interactive environment in which audiences can respond <b>(B)</b> and have their responses reflected in the media content itself.<br>→ 예전 미디어는 피드백이 직접적이지 않아 진정한 (A)를 알 수 없었지만, 디지털 미디어에서는 청중이 (B) 반응하고 그것이 콘텐츠에 반영된다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">media communicators had no immediate way of knowing whether the audience was <b>truly involved</b> … the interactive feature of digital media gives audience members the opportunity to respond <b>immediately</b></span><br>(A) truly involved = <b>engagement</b>(몰입·참여). (B) immediately = <b>instantly</b>(즉시). 정답은 <b>② engagement …… instantly</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① demand …… voluntarily <span class="x">— (A) '수요'는 시청률 같은 숫자로도 알 수 있습니다. 글은 '몰입' 여부를 알 수 없다고 했습니다.</span></li>
<li class="ans">② engagement …… instantly <span class="o">— 정답.</span> truly involved ↔ engagement, immediately ↔ instantly</li>
<li>③ frustration …… instinctively <span class="x">— 시청자의 '좌절'을 알아야 한다는 내용은 없습니다.</span></li>
<li>④ participation …… selectively <span class="x">— (A)는 그럴듯하지만 (B) '선택적으로'는 immediately와 다릅니다.</span></li>
<li>⑤ disappointment …… simultaneously <span class="x">— (B)는 비슷해 보여도 (A) '실망'이 틀립니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">although ratings systems present numerical information about how many people watch a particular program, these ratings <b>cannot measure whether</b> the audience actually enjoy the program.</span><br>시청률(얼마나 많이)과 실제 즐김(얼마나 몰입) 사이의 대조가 (A) 자리를 결정합니다. whether ~: '~인지 아닌지'.</div>
<div class="tip"><b>요약문 공략법</b> (A)와 (B)를 하나씩 따로 판단하세요. 이 문항은 (A)·(B) 한쪽만 맞는 선택지(④·⑤)가 함정입니다. 본문 단어를 바꿔 쓴 짝(immediately → instantly)을 먼저 확정하면 빠릅니다.</div>'''

json.dump(S, open('secs_07g3.json', 'w'), ensure_ascii=False)
print(len(S))
