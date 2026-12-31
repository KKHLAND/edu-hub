import json, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'REF'
B = f'https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g1/'
def img(n, lab=None):
    lab = lab or f'{n}번'
    return (f'<img src="{B}q{n}.png" alt="2026년 10월 고1 영어 모의고사 {lab} 발문 지문 선택지 해석 어휘">\n'
            '<p class="cap">발문·지문·선택지·해석·어휘</p>\n')
S = {}
S['21'] = '<h2>21번 · 함축 의미 추론 [3점]</h2>\n' + img(21) + '''<h3>① 지문 구조</h3>
<p><b>현상</b> 불만족한 직장인들은 '언젠가 기적처럼 완벽한 일자리를 만날 것'이라 믿으며 현재 상황은 거의 바꾸지 않는다 → <b>행동</b> 일이 싫으면 비슷한 직함의 자리를 검색하고 다른 부서·회사에서 '새로 고침'만 누른다 → <b>결과</b> 무언가 하고 있다고 느끼지만 새 자리에서도 금세 똑같이 실망한다 → 밑줄: 타이타닉호의 갑판 의자를 재배치하는 것과 같다 → <b>결론</b> 접근법을 완전히 바꿔야 한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">Efforts like this make professionals <b>feel like they are doing something</b>, when really they’re just setting themselves up to … quickly become just as disenchanted as they were before.</span><br>가라앉는 배에서 의자 위치만 바꾸는 것 = 겉으로는 무언가 하는 것 같지만 근본 문제는 그대로인 행동. 즉 <b>① 불만족스러운 경력을 개선하지 못하는 쓸모없는 행동</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① making useless actions that fail to improve an unsatisfactory career <span class="o">— 정답.</span> feel like they are doing something ↔ useless actions, just as disenchanted ↔ fail to improve</li>
<li>② pushing oneself to stay competent in a changing job market <span class="x">— 역량을 키우려는 노력은 글에 없습니다. 오히려 노력이 없다는 글입니다.</span></li>
<li>③ keeping the current satisfactory office environment as it is <span class="x">— 현재 환경은 '만족스럽지 않다(unsatisfied)'가 전제입니다.</span></li>
<li>④ following others instead of pursuing the career they want <span class="x">— 남을 따라 한다는 내용은 나오지 않습니다.</span></li>
<li>⑤ maintaining career stability despite workplace challenges <span class="x">— 안정 유지를 긍정적으로 말한 선택지로, 밑줄의 부정적 의미와 반대입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>If</b> you keep playing the same game, you’ll win the same prizes.</span><br>조건문으로 결론을 다시 강조합니다. 같은 방식을 반복하면 같은 결과(실망)를 얻는다 = 밑줄의 의미를 한 번 더 풀어 준 문장입니다.</div>
<div class="tip"><b>함축 의미 공략법</b> 비유(타이타닉호의 의자)는 앞의 사례와 바로 뒤 결론(switch up your approach)으로 풀립니다. 비유 속 물건(deck chairs·office)을 그대로 살린 선택지(③)를 의심하세요.</div>'''

S['29'] = '<h2>29번 · 어법 [3점]</h2>\n' + img(29) + '''<h3>① 지문 구조</h3>
<p><b>소개</b> 히드라와 불멸의 해파리는 노화 징후가 없어 '생물학적으로 불멸'이라 불린다(죽지 않는다는 뜻은 아님) → <b>기대</b> 노화를 물리칠 단서를 줄 수 있어 노화학자들을 흥분시킨다 → <b>한계</b> 몸 전체를 재생하는 특성은 이들을 우리보다 나무에 더 가깝게 만든다 → 쥐 연구조차 인간에 적용하기 어렵다 → 유용해지기까지 오래 걸릴 수 있다.</p>
<h3>② 정답: ② making → makes</h3>
<div class="key"><span class="en">But <b>their property</b> of being able to regenerate entire body parts, or even a whole organism, ② <b>making</b> them more similar to trees than to us.</span><br>주어 their property 뒤로 of 수식어가 길게 이어지고 본동사가 없습니다. 문장이 되려면 <b>makes</b>(단수 주어 property)가 필요합니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① mean <span class="x">— Nor does it even mean …: 부정어 Nor가 앞으로 나와 도치된 구조라 does 뒤 동사원형이 맞습니다.</span></li>
<li class="ans">② making <span class="o">— 정답(틀린 것).</span> 본동사 자리 → makes</li>
<li>③ relevant <span class="x">— how relevant those findings will be: be동사의 보어이므로 형용사가 맞습니다(how + 형용사 + 주어 + 동사).</span></li>
<li>④ which <span class="x">— 콤마 뒤 계속적 용법으로 rats or mice를 받고, 뒤가 주어 없는 불완전한 절이라 맞습니다.</span></li>
<li>⑤ are <span class="x">— 주어 any findings(복수) gained from hydra or jellyfish → are. 맞습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Nor does it</b> even mean that they cannot die of biological causes.</span><br>Nor + 조동사 + 주어: '~도 아니다'. 앞 문장(This doesn’t mean they don’t die)에 이어 부정을 한 번 더 덧붙인 도치 구문입니다.</div>
<div class="tip"><b>어법 공략법</b> 주어 뒤에 of + 동명사구처럼 긴 수식어가 오면 <b>본동사가 있는지</b>부터 확인하세요. 문장에 동사가 없으면 -ing 자리가 정답입니다.</div>'''

S['30'] = '<h2>30번 · 문맥상 낱말의 쓰임 [3점]</h2>\n' + img(30) + '''<h3>① 지문 구조</h3>
<p><b>전제</b> 보조금·세금·규제 모두 발전소가 석탄을 줄이게 할 수 있다 → 발전소는 규제·세금보다 <b>보조금</b>을 선호한다(돈을 받는 편이 낫다) → <b>문제 1</b> 발전소의 기회 '확대'는 다른 사람들의 기회 '축소'와 맞물린다: 회사의 자유는 일반 개인의 희생으로 (③) → <b>문제 2</b> 보조금은 경제를 왜곡해 전기 가격이 낮아지고 소비가 늘어 지구 온난화를 악화시킨다.</p>
<h3>② 정답: ③ decreased → increased</h3>
<div class="key"><span class="en">The electricity companies’ “freedom” is ③ <b>decreased</b> at the expense of the ordinary individual, who must suffer from increased taxation to pay for the subsidy.</span><br>앞 문장이 보조금으로 회사의 기회가 <b>확대(expansion)</b>된다고 했고, at the expense of(~을 희생하여)는 '한쪽이 얻고 다른 쪽이 잃는다'는 뜻입니다. 회사의 자유는 <b>증가(increased)</b>해야 합니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① higher <span class="x">— 비용을 고려해도 전환으로 이윤이 '더 높을' 수 있다. 적절합니다.</span></li>
<li>② obvious <span class="x">— 보조금을 선호하는 이유는 '분명하다'(돈을 받는 편이 낫다). 적절합니다.</span></li>
<li class="ans">③ decreased <span class="o">— 정답(부적절).</span> expansion of their opportunity set + at the expense of → increased</li>
<li>④ distorts <span class="x">— 회사가 비용 전부를 부담하지 않으므로 보조금은 경제를 '왜곡한다'. 적절합니다.</span></li>
<li>⑤ lower <span class="x">— 그 결과 전기 가격은 마땅한 수준보다 '낮아지고' 소비는 늘어난다. 적절합니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">the “expansion” of their opportunity set through subsidies <b>has to be matched by</b> the contraction of the opportunity set of others</span><br>A has to be matched by B: 'A는 B와 짝을 이룰 수밖에 없다'. expansion ↔ contraction의 대조가 ③의 방향을 정해 줍니다.</div>
<div class="tip"><b>어휘 공략법</b> at the expense of, instead of, rather than처럼 <b>득실·대조</b>를 나타내는 표현이 있으면 양쪽의 방향(얻는 쪽 ↑, 잃는 쪽 ↓)을 화살표로 표시해 보세요.</div>'''

S['42'] = '<h2>42번 · 장문 어휘 [2점] (41번 제목 [3점] 포함)</h2>\n' + img('41-42', '41~42번') + '''<h3>① 지문 구조</h3>
<p><b>문제</b> 무한 스크롤·자동 재생·구매용 계정 요구는 사용자의 통제를 방해하고 데이터와 주의력의 (a) 과잉 소비를 부추긴다 → <b>예</b> 음악 스트리밍 앱이 앨범 표지를 짧은 영상 반복으로 바꾸고 끄는 옵션은 설정 (c) 깊숙이 숨겼다 → <b>기준</b> 웹 디자인은 늘 행동을 유도한다. 윤리적 기준은 투명하고 되돌릴 수 있으며 사용자 이익에 맞는가이다 → <b>해결</b> 영향이 적은 선택지를 기본값으로 하는 것이 가장 (d) 책임 있는 방법 → 기본값은 (e)___하며 사용자 주체성을 없애지 않고도 환경 영향을 줄인다.</p>
<h3>② 정답: ⑤ (e) powerless → powerful</h3>
<div class="key"><span class="en">Defaults are (e) <b>powerless</b>, and when chosen carefully, they can reduce environmental impact without removing user agency.</span><br>and 뒤에서 기본값이 환경 영향을 '줄일 수 있다'고 했으므로 기본값은 무력한 것이 아니라 <b>영향력이 큰(powerful)</b> 것입니다. 앞에서 기본값 하나 때문에 대부분의 사용자가 자원을 더 쓴다는 예도 나왔습니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>(a) overconsumption <span class="x">— 무한 스크롤·자동 재생은 데이터와 주의력의 '과잉 소비'를 부추긴다. 적절합니다.</span></li>
<li>(b) forces <span class="x">— 자동 재생은 보지 않을 사람에게도 매체를 로딩·재생하도록 '강요한다'. 적절합니다.</span></li>
<li>(c) deep <span class="x">— 끄는 옵션은 설정 '깊숙이' 숨겨져 있어 사용자가 찾지 않으면 자원을 더 쓴다. 적절합니다.</span></li>
<li>(d) responsible <span class="x">— 영향이 적은 쪽을 기본값으로 하는 것이 가장 '책임 있는' 접근. 적절합니다.</span></li>
<li class="ans">(e) powerless <span class="o">— 정답(부적절).</span> can reduce environmental impact → powerful</li>
</ul>
<h3>④ 41번 제목도 함께 [3점]</h3>
<div class="key">사용자의 통제를 존중하고(투명·되돌릴 수 있음·사용자 이익) 환경 영향도 줄이는 기본값 설계 → <b>① Creating Web Design That Respects Users and the Environment</b>. ②(좋은 디자인일수록 데이터를 더 쓴다)는 글의 주장과 반대이고, ③은 '기기 제조'라는 다른 소재, ④·⑤는 autoplay·purchase 단어만 빌린 오답입니다.</div>
<div class="tip"><b>장문 어휘 공략법</b> 마지막 문장의 밑줄은 <b>같은 문장 안의 결과(they can reduce …)</b>와 맞는지 먼저 확인하세요. 주어의 성질과 그 결과가 어긋나는 단어가 정답입니다.</div>'''

S['31'] = '<h2>31번 · 빈칸 추론(단어) [2점]</h2>\n' + img(31) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>도입</b> Star Trek 세계를 경제학의 눈으로 보면 곧 올지도 모를 세상이 보인다 → <b>고전 경제학의 전제</b> 모두에게 원하는 것을 다 줄 만큼 충분하지 않다 → 그래서 시장과 가격으로 배분한다 → <b>빈칸 문장(대조)</b> However, Star Trek에는 ______이 별로 없다 → 기술로 어떤 음식이든 만들고 순간 이동하며, 모두가 교육받아 번영에 참여한다 → 생성형 AI가 우리 사회도 풍요롭게 만들 수 있다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">All of classical economics is based on the notion that <b>there isn’t usually enough of anything</b> … In Star Trek, <b>however</b>, there isn’t much ______.</span><br>'충분하지 않음'을 한 단어로 하면 <b>② scarcity(희소성)</b>. however가 고전 경제학의 전제를 뒤집으므로 Star Trek에는 희소성이 없습니다. 마지막 문장의 highly <b>abundant</b>가 확인해 줍니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① bias <span class="x">— 편견에 대한 언급은 없습니다.</span></li>
<li class="ans">② scarcity <span class="o">— 정답.</span> isn’t usually enough of anything ↔ scarcity, abundant의 반의어</li>
<li>③ pollution <span class="x">— 환경 이야기는 나오지 않습니다.</span></li>
<li>④ diversity <span class="x">— 모두가 다양한 직업(explorer, artist …)을 갖는다는 문장에서 떠올리기 쉬운 함정입니다.</span></li>
<li>⑤ efficiency <span class="x">— 시장과 가격이 '효율적 배분'을 위한 것이라 헷갈리지만, 효율이 없다는 글이 아닙니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Technology has allowed that society <b>to reproduce</b> any food they want, <b>transport</b> themselves …, <b>communicate</b> …, and <b>travel</b> among the stars.</span><br>allow + 목적어 + to부정사에서 to reproduce, (to) transport, (to) communicate, (to) travel이 병렬로 이어집니다.</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸 문장에 <b>however</b>가 있으면 바로 앞 문장의 핵심어(isn’t usually enough)의 반대 상황을 만드세요. 글 끝의 요약 단어(abundant)로 답을 검증합니다.</div>'''

S['32'] = '<h2>32번 · 빈칸 추론(구) [2점]</h2>\n' + img(32) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주제</b> 사람들은 '들어 준다'고 느끼고 싶어 한다 → 그러려면 세 가지가 필요하다 → 첫째, 상대가 주의를 기울였다 / 둘째, 상대가 이해했다 / <b>셋째(빈칸)</b> 상대가 ______ → This last part is key → 반응이 없는 사람을 상상해 보라: 다 들었더라도 <b>밖으로 드러나는 신호</b>가 없으면 들었는지 알 수 없다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">But without some sort of <b>outward signal that indicates they listened</b>, it’s impossible to know whether or not they actually did.</span><br>세 번째 조건 = 들었다는 것을 밖으로 보여 주기 → <b>② demonstrate that they listened</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① avoid showing their feelings <span class="x">— 오히려 무언가를 '보여 줘야' 한다는 글이라 반대입니다.</span></li>
<li class="ans">② demonstrate that they listened <span class="o">— 정답.</span> outward signal that indicates they listened</li>
<li>③ figure out their hidden intention <span class="x">— 숨은 의도 파악은 둘째 조건(이해)에 가깝고, 근거 문장과 무관합니다.</span></li>
<li>④ collect enough information before deciding <span class="x">— 결정에 관한 내용은 없습니다.</span></li>
<li>⑤ consider whether their concern makes sense <span class="x">— 우려가 타당한지 판단하라는 말은 없습니다. concerns라는 단어만 빌렸습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">they want to feel like someone <b>is listening</b> to their concerns <b>and going to address</b> them</span><br>is listening과 (is) going to address가 and로 병렬 연결되었습니다. be going to의 be가 생략된 형태입니다.</div>
<div class="tip"><b>빈칸 공략법</b> First·Second·<b>third</b>처럼 나열 중 하나가 빈칸이면, 앞의 두 항목과 겹치지 않는 '새 조건'을 찾으세요. This last part is key 뒤가 바로 그 조건의 설명입니다.</div>'''

S['33'] = '<h2>33번 · 빈칸 추론(구) [3점]</h2>\n' + img(33) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>근거</b> 모든 경험은 물리적 공간에서 '일어나므로(take place)' 공간은 그 사건과 분리될 수 없다 → 나무와 그 아래 땅은 거기서 일어난 일과 분리될 수 없다 → <b>빈칸 문장(결론)</b> 공간·장소·경험의 이러한 얽힘은 ______ → 공간적 틀은 모든 경험의 매개체이지 <b>(흔히 생각하듯) 경험 밖의 배경이 아니다</b> → Poulet: 장소 없이 존재는 추상에 불과하다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">the spatial framework is the medium of all experiences … <b>not merely a background or context exterior to experience (as commonly supposed)</b></span><br>'흔히 생각하는 것'(장소 = 배경)을 반박한다 → <b>⑤ challenges the idea of place as passive backdrop</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① limits our ability to recall past events <span class="x">— memories가 나오지만 기억 능력을 제한한다는 내용은 없습니다.</span></li>
<li>② explains how actions influence thoughts <span class="x">— actions, thoughts는 경험의 예로 나열된 단어일 뿐입니다.</span></li>
<li>③ shows how time settings work in literature <span class="x">— 문학(Proust)이 인용되지만 '시간적 배경'이 아니라 '장소'가 주제입니다.</span></li>
<li>④ makes it difficult for us to define our feelings <span class="x">— feelings도 나열된 단어를 빌린 함정입니다.</span></li>
<li class="ans">⑤ challenges the idea of place as passive backdrop <span class="o">— 정답.</span> not merely a background (as commonly supposed)</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">If place and space are central to the very heart of experience, we must accept the possibility <b>that</b> the spatial framework is the medium of all experiences</span><br>the possibility that …: 동격의 that절이 possibility의 내용을 설명합니다.</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸 뒤에 <b>(as commonly supposed)</b>, not merely … 같은 통념 반박이 나오면, 빈칸은 '그 통념에 도전한다/뒤집는다'는 말이 됩니다.</div>'''

S['34'] = '<h2>34번 · 빈칸 추론(구) [3점]</h2>\n' + img(34) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주장</b> 어떤 진화 체계(예: 휴대전화)를 모델로 만들든 그냥 주어진 것으로 받아들여야 하는 것이 있다 → 모든 모델은 단순화 가정을 한다 → <b>예1</b> Wallace와 Darwin은 변이와 유전의 원리를 몰랐지만 일어난다고 가정했다 → <b>예2</b> 물리학자는 입자의 질량과 전하를 설명하지 않고 측정값을 받아들인다 → <b>빈칸 문장(결론)</b> The key point is that 한 수준에서 유용한 모델을 ______ 만들 수 있다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">physicists <b>don’t attempt to explain</b> why electrons have their particular mass and charge, they <b>just accept the measured values and move on</b>.</span><br>다른 수준(입자의 질량이 왜 그런지)을 설명하지 않고도 원자 결합 모델을 만든다 → <b>⑤ without a complete accounting of what’s happening at all other levels</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① with enough financial support for quality studies <span class="x">— 연구비 이야기는 없습니다.</span></li>
<li>② even in the absence of acceptance by other scientists <span class="x">— accept는 '값을 받아들인다'는 뜻으로 쓰였지, 다른 과학자의 인정이 아닙니다.</span></li>
<li>③ by tracing how science has developed throughout history <span class="x">— Darwin이 나와 과학사처럼 보이지만 예시일 뿐입니다.</span></li>
<li>④ through a detailed examination of higher-level phenomena <span class="x">— 다른 수준을 '자세히 검토'하는 것은 정답과 정반대 방향입니다.</span></li>
<li class="ans">⑤ without a complete accounting of what’s happening at all other levels <span class="o">— 정답.</span> take as a given, simplifying assumptions, just accept and move on</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">there will be some things that your model just needs to <b>take as a given</b></span><br>take A as a given: 'A를 주어진 것(전제)으로 받아들이다'. 글 전체에서 세 번 반복되는 핵심 표현입니다.</div>
<div class="tip"><b>빈칸 공략법</b> The key point is that … 빈칸은 앞 예시들의 공통점입니다. 반복 표현(take as a given, simplifying assumptions)을 '~ 없이도'로 바꾼 선택지를 찾으세요.</div>'''

S['36'] = '<h2>36번 · 글의 순서 [2점]</h2>\n' + img(36) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l"><b>that disturbance</b>, but until it hits a brain</td><td class="l">분자의 '교란'이 먼저 나와야 함 → (B) 끝 the disturbance of molecules</td></tr>
<tr><td>(B)</td><td class="l"><b>The same is true of sound</b></td><td class="l">소리 말고 다른 감각의 예 → 주어진 글의 빛과 색</td></tr>
<tr><td>(C)</td><td class="l"><b>No</b>, because sound is a psychological concept</td><td class="l">'No'로 답할 질문 → (A) 끝 나무 수수께끼</td></tr></table>
<h3>② 정답 흐름: (B) - (A) - (C) ②</h3>
<div class="key">주어진 글: 소리는 움직임에서 시작, Newton: 빛의 색은 뇌에서만 생긴다 → (B) 소리도 마찬가지, 고막에 닿기 전에는 분자의 교란일 뿐 → (A) 그 교란은 측정할 수 있지만 뇌에 닿기 전에는 소리가 아니다, “숲에서 나무가 쓰러지면 소리가 날까?” → (C) 아니다, 소리는 심리적 개념이다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>① (A)-(C)-(B) <span class="x">— 주어진 글 끝이 빛의 색이라 바로 '그 교란'(A)으로 가기 어렵고, (B)의 The same is true가 맨 끝에 올 수 없습니다.</span></li>
<li>④·⑤ (C) 먼저 <span class="x">— (C)의 No는 질문이 앞에 있어야 하는데, 주어진 글에는 질문이 없습니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>The same is true of ~</b>는 앞에 '다른 대상의 같은 원리'가 나와야 하고, <b>No / Yes</b>로 시작하는 단락 앞에는 반드시 질문이 있습니다.</div>'''

S['37'] = '<h2>37번 · 글의 순서 [3점]</h2>\n' + img(37) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l"><b>So</b>, there is an artificial seam</td><td class="l">과업 공간과 소통 공간이 분리되는 구체적 상황 → (C)</td></tr>
<tr><td>(B)</td><td class="l">Ishii … describes <b>this</b> as seamless communication</td><td class="l">'이음매 없는' 상황 = 주어진 글의 대면 협업</td></tr>
<tr><td>(C)</td><td class="l"><b>For example</b>, when video conferencing</td><td class="l">원격 작업에서 공간이 분리된다는 일반 진술 → (B) 끝 However 문장</td></tr></table>
<h3>② 정답 흐름: (B) - (C) - (A) ③</h3>
<div class="key">주어진 글: 대면 협업에서는 과업 공간이 소통 공간 안에 있다 → (B) Ishii는 이것을 이음매 없는 소통이라 한다, <b>However</b> 원격에서는 과업 공간이 소통 공간과 분리된다 → (C) 예: 화상 회의에서 상대 얼굴과 공유 문서를 다른 화면에서 본다 → (A) 그래서 인위적인 이음매가 생기며, 이런 영향은 소통 모델로 예측해야 한다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>② (B)-(A)-(C) <span class="x">— (A)의 So(결론)가 예시(C)보다 먼저 오면, 예시가 결론 뒤에 혼자 남습니다.</span></li>
<li>④·⑤ (C) 먼저 <span class="x">— 주어진 글은 대면 협업(이음매 없음)인데, (C)는 원격 화상 회의 예시라 연결 고리(However)가 빠집니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> 일반 진술(However 원격에서는 분리) → <b>For example</b> 구체적 예 → <b>So</b> 결론. 이 3단 흐름은 순서 문항의 가장 흔한 뼈대입니다.</div>'''

S['38'] = '<h2>38번 · 문장 삽입 [2점]</h2>\n' + img(38) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en">Regardless of whether the statement was true or false, belief in the truth of the claim <b>went up as a function of repetition</b>.</span><br>참·거짓과 상관없이 <b>반복될수록</b> 그 주장이 참이라는 믿음이 커졌다 = 실험의 <b>결과</b>입니다. 앞에는 결과를 예고하는 말, 뒤에는 그 결과를 풀어 쓰는 말이 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 60개 문장을 2주 간격으로 세 번 평가 / 뒤: 20개만 반복(실험 설계). 설계 설명이 이어져야 합니다.</span></li>
<li>② <span class="x">— 앞: 20개만 반복 / 뒤: 반복·비반복 문장의 점수를 비교. 아직 결과가 나오기 전입니다.</span></li>
<li>③ <span class="x">— 앞: 점수를 비교했다 / 뒤: What they found was astonishing. 결과 예고 문장이 먼저 와야 합니다.</span></li>
<li class="ans">④ <span class="o">— 정답.</span> 앞: What they found was astonishing(놀라운 발견) / 뒤: <b>In other words</b>, 자주 들을수록 더 '참'으로 들린다 = 주어진 문장을 바꿔 말한 것</li>
<li>⑤ <span class="x">— 앞: In other words 문장 / 뒤: 이것이 착각적 진실 효과로 알려졌다. 이미 결과가 정리된 뒤입니다.</span></li>
</ul>
<div class="tip"><b>삽입 공략법</b> <b>In other words</b>는 바로 앞 문장을 쉽게 다시 말합니다. In other words 문장의 내용과 똑같은 문장이 그 앞에 없으면, 그 자리가 정답입니다.</div>'''

S['39'] = '<h2>39번 · 문장 삽입 [2점]</h2>\n' + img(39) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en">When submerged underwater, to avoid feeling the pressure of the surrounding environment, it is <b>necessary to maintain the condition of equal external and internal pressure</b>.</span><br>물속에서 압력을 느끼지 않으려면 <b>안팎의 압력을 같게</b> 유지해야 한다 = '필요 조건'. 뒤에는 그 조건을 '어떻게 이루는지'가 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 지상에서는 몸 안의 압력이 바깥 압력과 균형을 이뤄 느끼지 못한다 / 뒤: 잠수 중에는 수압도 작용한다. 물속 상황이 아직 소개되지 않았습니다.</span></li>
<li class="ans">② <span class="o">— 정답.</span> 앞: 잠수 중에는 수압도 몸에 작용한다 / 뒤: <b>To achieve this</b>, 주변 수압과 같은 압력으로 공기를 공급한다. this = 안팎 압력을 같게 유지하는 것</li>
<li>③ <span class="x">— 앞: 공기를 공급한다(방법) / 뒤: 수압은 깊이에 비례한다. 방법 뒤에 조건이 다시 나오면 순서가 뒤집힙니다.</span></li>
<li>④ <span class="x">— 앞: 수압은 깊이에 비례 / 뒤: It increases by 1 bar(It = water pressure). 연결이 끊기면 It이 가리킬 대상이 사라집니다.</span></li>
<li>⑤ <span class="x">— 앞: 10m마다 1bar / 뒤: 그러므로 10m에서는 2bar. 계산이 이어지는 자리입니다.</span></li>
</ul>
<div class="tip"><b>삽입 공략법</b> <b>To achieve this, Instead, However</b>처럼 앞 문장을 받는 말이 있는데, 그 앞 문장에 받을 대상이 없으면 그 바로 앞이 빈자리입니다.</div>'''

S['40'] = '<h2>40번 · 요약문 완성 [2점]</h2>\n' + img(40) + '''<h3>① 요약문 구조</h3>
<p>Compared to those in peaceful areas, goldenrods in more hostile environments send more <b>(A)</b> understandable chemical messages, thereby <b>(B)</b> both the senders and the receivers.<br>→ 평화로운 지역의 미역취에 비해, 더 적대적인 환경의 미역취는 더 (A) 이해할 수 있는 화학 메시지를 보내 보내는 쪽과 받는 쪽 모두를 (B)한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">chemical phrases <b>easily understood by all</b> the goldenrod in the area, not just their biological kin … these chemical communications are <b>beneficial</b> not only to the plant receiving them but also to the sender.</span><br>(A) 친족만이 아니라 모두가 이해 = <b>broadly</b>. (B) 받는 쪽·보내는 쪽 모두에게 이롭다 = <b>benefiting</b>. 정답은 <b>① broadly …… benefiting</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① broadly …… benefiting <span class="o">— 정답.</span> understood by all ↔ broadly, beneficial ↔ benefiting</li>
<li>② easily …… harming <span class="x">— (A)는 그럴듯하지만, 서로 돕는다는 글이라 (B) harming은 반대입니다.</span></li>
<li>③ narrowly …… protecting <span class="x">— narrowly(좁게)는 평화로운 지역 미역취의 특징(close kin만 이해)입니다.</span></li>
<li>④ accidentally …… profiting <span class="x">— '우연히' 보낸다는 내용은 없습니다.</span></li>
<li>⑤ specifically …… endangering <span class="x">— specific은 평화로운 지역의 신호이고, (B)도 반대입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Instead of using coded whisper networks, these goldenrod <b>broadcast the threat over loudspeaker</b>, so to speak.</span><br>'암호화된 속삭임'(친족만) ↔ '확성기 방송'(모두) 비유가 (A) broadly의 결정적 근거입니다.</div>
<div class="tip"><b>요약문 공략법</b> 비교 대상이 있는 요약문(Compared to ~)은 두 집단의 특징을 표로 나눠 보세요. 반대 집단의 특징(specific·narrow)을 담은 선택지가 가장 흔한 함정입니다.</div>'''

json.dump(S, open('secs_10g1.json', 'w'), ensure_ascii=False)
print(len(S))
