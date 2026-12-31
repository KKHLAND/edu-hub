import json, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'REF'
B = f'https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_09g3/'
def img(n, lab=None):
    lab = lab or f'{n}번'
    return (f'<img src="{B}q{n}.png" alt="2026년 9월 고3 영어 모의고사(모평) {lab} 발문 지문 선택지 해석 어휘">\n'
            '<p class="cap">발문·지문·선택지·해석·어휘</p>\n')
S = {}
S['21'] = '<h2>21번 · 함축 의미 추론 [3점]</h2>\n' + img(21) + '''<h3>① 지문 구조</h3>
<p><b>현상</b> 소셜 미디어와 검색 엔진은 개인화로 관련성을 극대화한다(뉴욕과 파리의 bakery 검색 결과가 다름) → 자동 완성도 다듬은 검색어를 제안한다(cats → cats movie) → <b>원리</b> 출력은 개인화되지만 데이터는 방대하고, 플랫폼은 수많은 사용자 정보에서 유사성을 캔다 → 나와 가깝거나 비슷한 사용자들이 많이 완성한 검색어를 제안한다 → <b>결론</b> 그래서 자동 완성은 사회를 비추는 거울을 들고 있다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">the platforms are <b>mining for similarities</b> across vast quantities of user information … <b>Since the results are derived from data related to millions of searches</b></span><br>수백만 명의 검색에서 나온 결과 = 사람들이 공통으로 궁금해하는 것. 거울은 '사회의 모습'을 비춘다는 뜻이므로 <b>② 사용자들의 공통점과 공유된 관심사를 드러낸다</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 사회적으로 영향력 있는 사람에게 유리하게 검색 결과를 조작한다 <span class="x">— 조작이나 영향력 있는 사람 이야기는 없습니다.</span></li>
<li class="ans">② 사용자들의 공통점과 공유된 관심사를 드러낸다 <span class="o">— 정답.</span> mining for similarities, millions of searches</li>
<li>③ 알고리즘으로 개인 데이터를 검열한다 <span class="x">— 검열은 나오지 않습니다.</span></li>
<li>④ 사용자 네트워크 구축에 유용한 정보를 수집한다 <span class="x">— 데이터 수집은 맞지만 목적이 '네트워크 구축'은 아닙니다.</span></li>
<li>⑤ 겉보기에 무작위인 데이터에서 규칙성을 찾는다 <span class="x">— 그럴듯하지만 거울의 핵심은 '규칙성'이 아니라 '사회(사람들)의 모습'을 반영하는 것입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">If a whole lot of users near you or similar to you complete the search that you’ve begun with specific words, the autocomplete algorithm <b>takes that into account</b></span><br>take A into account: 'A를 고려하다'. 여기서 that은 앞의 '다른 사용자들이 검색을 완성한 방식' 전체를 받습니다.</div>
<div class="tip"><b>함축 의미 공략법</b> 밑줄 바로 앞 <b>Since</b> 이유절(수백만 건의 검색 데이터)이 비유를 풀어 줍니다. 거울 = '많은 사람의 모습을 그대로 비춤'이라는 핵심을 담은 선택지를 고르세요.</div>'''

S['29'] = '<h2>29번 · 어법 [2점]</h2>\n' + img(29) + '''<h3>① 지문 구조</h3>
<p><b>주제</b> 성공적인 지도자의 공통점은 공감 능력이다 → 유능한 지도자는 타인의 감정에 연결되도록 공감을 개발한다 → 공감은 단순한 친절 이상이며, 직원의 필요에 귀 기울이면 무엇이 그들을 존중받는다고 느끼게 하는지 알 수 있다 → 공감은 직원 만족도 유지의 핵심이다 → 유능한 직원에게 공감하지 못하면 그들이 떠나고, 조직은 대체 인력에 시간과 비용을 써야 한다.</p>
<h3>② 정답: ③ enable → enables</h3>
<div class="key"><span class="en"><b>Listening to the needs of employees</b> ③ <b>enable</b> leaders to clearly identify what makes them feel heard.</span><br>주어는 동명사구 Listening to …(단수)입니다. 바로 앞 employees(복수)는 전치사 of의 목적어일 뿐이므로 동사는 <b>enables</b>가 되어야 합니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① to connect <span class="x">— '연결하기 위해' 목적의 to부정사. 맞습니다.</span></li>
<li>② simply <span class="x">— 동명사 being을 꾸미는 부사. 맞습니다.</span></li>
<li class="ans">③ enable <span class="o">— 정답(틀린 것).</span> 동명사구 주어 → 단수 enables</li>
<li>④ maintaining <span class="x">— 전치사 of 뒤 동명사, 목적어 employee satisfaction을 받습니다. 맞습니다.</span></li>
<li>⑤ competent <span class="x">— 명사 employees를 꾸미는 형용사 '유능한'. 맞습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Utilized in this way</b>, empathy can be considered a crucial part of maintaining employee satisfaction.</span><br>수동 분사구문: 공감이 '활용되는' 것이므로 과거분사 Utilized로 시작합니다(= When it is utilized in this way).</div>
<div class="tip"><b>어법 공략법</b> 동사 밑줄은 <b>진짜 주어</b>부터 찾으세요. 동명사·to부정사·명사절 주어는 단수 취급하며, 주어 끝에 붙은 복수 명사는 수식어입니다.</div>'''

S['30'] = '<h2>30번 · 문맥상 낱말의 쓰임 [3점]</h2>\n' + img(30) + '''<h3>① 지문 구조</h3>
<p><b>좋은 소식</b> 대부분의 허브는 해충을 쫓거나 익충을 끌어들인다 → 허브를 많이 기를수록 꽃가루 매개자와 좋은 벌레가 많아진다 → <b>주의</b> 정원을 만드는 것은 원래 있던 생태계를 바꾸는 일이라 처음 몇 년은 해충이 몰려온다(정상) → 목표는 환경과 협력해 식물·매개자·해충이 균형을 이루게 하는 것 → 새 해충을 즉시 없애려 하면 초기 불균형만 심해지고 정원이 스스로 자라는 과정을 (⑤)한다.</p>
<h3>② 정답: ⑤ shorten → lengthen</h3>
<div class="key"><span class="en">Immediately attempting to remove a new pest entirely from your garden <b>will only further these initial imbalances</b> and ⑤ <b>shorten</b> the process of helping your garden grow better on its own.</span><br>'불균형을 심화시킬 뿐'과 and로 이어지는 결과도 부정적이어야 합니다. 과정을 '단축'하는 것은 좋은 일이므로, 여기서는 과정을 <b>길게 만든다(lengthen)</b>가 맞습니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① destructive <span class="x">— 좋은 벌레가 잡아먹는 것은 더 '파괴적인' 해충. 적절합니다.</span></li>
<li>② altering <span class="x">— 원래 스스로 존재하던 생태계를 '바꾸고' 있다. 적절합니다.</span></li>
<li>③ overtaking <span class="x">— 해충의 물결이 식물을 '덮친다'(처음 몇 년). 적절합니다.</span></li>
<li>④ allow <span class="x">— 식물·매개자·해충이 균형을 이루도록 '허용하다'. 적절합니다.</span></li>
<li class="ans">⑤ shorten <span class="o">— 정답(부적절).</span> only further these initial imbalances와 같은 부정적 방향 → lengthen</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>the more</b> herbs you grow, <b>the more</b> you will attract pollinators and “good” bugs</span><br>the 비교급 ~, the 비교급 …: '~할수록 더 …하다'. 허브의 긍정적 효과를 강조하는 구문입니다.</div>
<div class="tip"><b>어휘 공략법</b> and로 나란히 이어진 두 동사(further these initial imbalances and shorten)는 <b>같은 방향</b>이어야 합니다. 한쪽만 긍정적인 단어가 정답입니다.</div>'''

S['42'] = '<h2>42번 · 장문 어휘 [3점] (41번 제목 포함)</h2>\n' + img('41-42', '41~42번') + '''<h3>① 지문 구조</h3>
<p><b>주장</b> Maloney: 과장된 제품 주장에 대한 불신은 종종 자연스러운 호기심에 압도된다 → 불일치를 해결하려고 메시지를 받아들이고 제품을 써 본다 → <b>실험</b> 광고를 믿은 집단 / 확신에 차서 불신한 집단 / '호기심 어린 불신' 집단 → 시험 구매 의향: 확신 불신 18%, 믿은 집단 34%, 호기심 어린 불신 44% → <b>결론</b> 주장을 믿지는 않게 하되 (d)___하게 만드는 광고가 가장 효과적이다.</p>
<h3>② 정답: ④ (d) indifferent → curious</h3>
<div class="key"><span class="en">advertising that causes consumers not to believe the message claims but makes them (d) <b>indifferent</b> may be the most effective form of new product advertising.</span><br>가장 많이 시험 구매한 집단은 '호기심 어린 불신(curious nonbelief)' 집단입니다. 효과적인 광고는 소비자를 '무관심하게'가 아니라 <b>호기심을 갖게(curious)</b> 만드는 광고입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>(a) yielding <span class="x">— 메시지에 '굴복하고(받아들이고)' 제품을 써 본다. 적절합니다.</span></li>
<li>(b) confidently <span class="x">— 주장을 '확신에 차서' 불신한 사람들(18%). 적절합니다.</span></li>
<li>(c) necessary <span class="x">— 주장을 판단하려면 실제 제품 경험이 '필요하다'는 믿음. 적절합니다.</span></li>
<li class="ans">(d) indifferent <span class="o">— 정답(부적절).</span> curious nonbelief 44% → curious</li>
<li>(e) create <span class="x">— 주장이 사실이라고 설득하는 것이 시험 사용에 대한 관심을 '만드는' 데 필수는 아니다. 적절합니다.</span></li>
</ul>
<h3>④ 41번 제목도 함께</h3>
<div class="key">믿음보다 호기심이 시험 구매를 이끈다 → <b>③ Curiosity over Truth: How to Attract Consumers</b>. ②(정확한 주장이 신뢰에 중요)는 결론과 반대이고, ④는 '과장된 주장에 대처하는 법'으로 소비자 입장의 다른 주제입니다.</div>
<div class="tip"><b>장문 어휘 공략법</b> 결론 문장의 밑줄은 <b>실험 수치</b>와 맞춰 보세요. 가장 높은 수치(44%)를 낸 집단의 특징(curious)과 다른 단어가 정답입니다.</div>'''

S['31'] = '<h2>31번 · 빈칸 추론(단어) [2점]</h2>\n' + img(31) + '''<h3>① 빈칸 문장의 역할</h3>
<p>발표가 가장 큰 스트레스인 이유 → 진화 과정 대부분에서 집단에서 배제되지 않는 것이 극도로 중요했기 때문 → 평가받고 창피당해 소외될까 봐 뇌가 스트레스 체계를 가동한다 → 현대에는 발표를 망쳐도 굶어 죽지 않지만, 옛날에는 집단에서의 배제가 생사의 문제였다 → <b>빈칸 문장</b>: ______은 안전뿐 아니라 생존의 문제였다. 혼자서는 해낼 수 없었다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">it’s been extremely important <b>not to be excluded from the group</b> … exclusion from the group could be a matter of life and death … You simply <b>couldn’t make it on your own</b>.</span><br>배제되지 않는 것 = 집단에 속하는 것 → <b>① Belonging(소속)</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① Belonging <span class="o">— 정답.</span> not excluded, group, on your own의 반대</li>
<li>② Confidence <span class="x">— 발표 불안 소재에서 떠올리기 쉬운 함정. 글은 자신감이 아니라 집단 소속을 말합니다.</span></li>
<li>③ Endurance <span class="x">— 인내는 나오지 않습니다.</span></li>
<li>④ Learning <span class="x">— 학습은 나오지 않습니다.</span></li>
<li>⑤ Competition <span class="x">— 경쟁이 아니라 함께 있는 것이 생존 조건이었습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">______ was <b>not merely</b> a matter of safety <b>but also</b> of survival.</span><br>not merely A but also B: 'A뿐만 아니라 B도'. 뒤 문장(혼자서는 해낼 수 없었다)이 B(생존)를 설명합니다.</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸이 글 끝에 있으면 앞에서 반복된 핵심 개념(excluded, alienated, group)을 <b>반대말로 뒤집은 명사</b>가 정답인 경우가 많습니다.</div>'''

S['32'] = '<h2>32번 · 빈칸 추론(구) [2점]</h2>\n' + img(32) + '''<h3>① 빈칸 문장의 역할</h3>
<p>감각 체계는 변화, 특히 예상치 못한 자극에 맞춰져 있다 → 내가 만든 촉각(다리 꼬기)보다 남이 만든 촉각이 더 잘 느껴진다 → 눈을 감고 있을 때 고양이가 뛰어오르면 반응이 더 크다 → 그래서 스스로 간질이는 것보다 남이 간질일 때 반응이 크다 → 간질임의 즐거움은 나이가 들수록 줄어든다 → <b>빈칸 문장</b>: 어른이 아이보다 ______이고, 따라서 놀라게 하기 더 어렵기 때문이다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">they are most tuned to stimuli that are <b>unexpected and surprising</b> … and hence are <b>more difficult to surprise</b></span><br>놀라게 하기 어렵다 = 자극을 미리 예상한다 → <b>⑤ better at anticipating stimuli(자극을 예측하는 데 더 능숙한)</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 즉시 행동하는 것에 더 신중한 <span class="x">— 행동의 신중함은 놀람과 관련이 없습니다.</span></li>
<li>② 다른 사람의 반응에 덜 민감한 <span class="x">— 문제는 남의 '반응'이 아니라 들어오는 '자극'의 예측입니다.</span></li>
<li>③ 집중하는 능력이 더 강한 <span class="x">— 집중력은 나오지 않습니다.</span></li>
<li>④ 변화에 적응하는 것이 더 느린 <span class="x">— change(변화)라는 단어를 이용한 함정. 느리다면 오히려 더 잘 놀랄 것입니다.</span></li>
<li class="ans">⑤ 자극을 예측하는 데 더 능숙한 <span class="o">— 정답.</span> and hence are more difficult to surprise</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Not only are</b> our sensory systems organized to detect change, <b>but</b> they are most tuned to stimuli that are unexpected</span><br>부정어 Not only가 문두에 나와 be동사와 주어가 도치되었습니다(are our sensory systems).</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸 뒤 <b>and hence</b>(그래서)가 결과를 알려 줍니다. '놀라게 하기 어렵다'는 결과를 낳는 원인을 고르세요.</div>'''

S['33'] = '<h2>33번 · 빈칸 추론(구) [3점]</h2>\n' + img(33) + '''<h3>① 빈칸 문장의 역할</h3>
<p>그림은 관객을 즉시 풍경으로 데려가지만, 언어는 세부 하나하나를 천천히 묘사할 수밖에 없다 → <b>질문</b> 묘사의 숲에서 독자를 잃지 않고 장소의 느낌을 어떻게 담을까? → <b>빈칸 문장</b>: 발자크가 제안한 해결책은 ______하는 것 → 발자크는 정확한 경로를 따라 묘사하므로 독자가 방향을 잃지 않는다 → 화자가 거리에서 집에 다가가 정원·정면을 보고 정문으로 들어가 방에서 방으로 걷는다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">they <b>trace a precise path</b> through the fictional world … <b>approaching</b> it from the street, examining the garden …, entering through the main door, and <b>walking from room to room</b></span><br>묘사를 화자가 '움직이는 경로'에 따라 배치 → <b>③ tie description to a moving body(묘사를 움직이는 신체에 결부시키다)</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 독자의 마음을 추상적 이미지로 채운다 <span class="x">— 오히려 평면도까지 그려질 만큼 구체적입니다.</span></li>
<li>② 작은 사물을 자세히 제시한다 <span class="x">— detailed portrayals를 이용한 함정. 핵심은 세부가 아니라 '경로'입니다.</span></li>
<li class="ans">③ 묘사를 움직이는 신체에 결부시킨다 <span class="o">— 정답.</span> approaching, entering, walking</li>
<li>④ 독자를 장면에서 멀어지게 한다 <span class="x">— 독자를 집 안으로 데려가므로 반대입니다.</span></li>
<li>⑤ 풍경을 위쪽 각도에서 그린다 <span class="x">— 위에서 내려다보는 시점은 나오지 않습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">the narrator inspects the building in a systematic manner, … <b>as would a real estate agent or a prospective resident</b>.</span><br>as + 조동사 + 주어: '~가 그러하듯이'(도치). as a real estate agent would (inspect it)의 의미입니다.</div>
<div class="tip"><b>빈칸 공략법</b> '해결책' 빈칸은 <b>바로 뒤 예시의 동사들</b>(approaching, entering, walking)을 한 구절로 요약한 것입니다.</div>'''

S['34'] = '<h2>34번 · 빈칸 추론(절) [3점]</h2>\n' + img(34) + '''<h3>① 빈칸 문장의 역할</h3>
<p>의외성은 농담의 기본 원리다(세 번째로 들으면 재미없는 이유) → 농담하는 사람은 청중이 받아들일 의외성의 양을 판단해야 한다 → Jerry Seinfeld: 농담은 청중과 함께 협곡을 뛰어넘는 것 → 설정과 펀치라인이 너무 멀면 건너편에 못 가고, 너무 가까우면 그냥 걸어서 건너 스릴이 없다 → <b>빈칸 문장</b>: 듣는 사람은 ______일 때 훨씬 더 즐거워한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">If they’re too far apart, the listeners don’t make it … if they are too close together, the audience just steps across the gap and <b>doesn’t experience a thrilling leap</b></span><br>너무 쉬워도 너무 어려워도 안 되고, 적당히 '뛰어야' 즐겁다 → <b>④ if they have to do a little work(약간의 노력을 해야 할 때)</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① 웃을 만큼 편안하다고 느낄 때 <span class="x">— how relaxed they appear를 이용한 함정. 편안함은 판단 요소일 뿐 즐거움의 원천이 아닙니다.</span></li>
<li>② 기대와 일치할 때 <span class="x">— 의외성(surprise)이 원리이므로 정반대입니다.</span></li>
<li>③ 다른 사람에 관한 것일 때 <span class="x">— 농담의 대상은 다루지 않습니다.</span></li>
<li class="ans">④ 약간의 노력을 해야 할 때 <span class="o">— 정답.</span> thrilling leap ↔ not too close</li>
<li>⑤ 완전히 이해하지 못할 때 <span class="x">— 너무 멀어서 건너편에 못 간 경우입니다. 즐거움이 아니라 실패입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Jerry Seinfeld once <b>compared</b> telling a joke <b>to</b> attempting to leap a metaphorical canyon</span><br>compare A to B: 'A를 B에 비유하다'. 이후 설정 = 이쪽 절벽, 펀치라인 = 건너편으로 비유가 이어집니다.</div>
<div class="tip"><b>빈칸 공략법</b> '너무 ~도 안 되고 너무 …도 안 된다'는 양극단 비교 뒤의 빈칸은 <b>적당한 중간</b>(a little work)이 정답입니다. 한쪽 극단(⑤)을 고르지 마세요.</div>'''

S['36'] = '<h2>36번 · 글의 순서 [2점]</h2>\n' + img(36) + '''<h3>① 단서 정리</h3>
<table>
<tr><th>단락</th><th>첫머리 단서</th><th>무엇을 받나</th></tr>
<tr><td>주어진 글</td><td class="l">선택과 행동은 가치관에 대한 메시지를 보낸다 → "고객 관리가 가장 중요하다"고 말하는 관리자</td><td class="l">→ 관리자의 말을 받는 단락</td></tr>
<tr><td>(B)</td><td class="l"><b>That</b>'s a signal … 이제 전화 응대 수로 급여를 준다고 상상해 보라</td><td class="l">That = 관리자의 말 → 바로 뒤</td></tr>
<tr><td>(C)</td><td class="l"><b>Such mixed signals</b> leave the employees confused … 무엇을 보상해야 하는가?</td><td class="l">(B)의 말(관리)과 인센티브(속도)의 엇갈림 → (B) 뒤</td></tr>
<tr><td>(A)</td><td class="l">성과는 다차원적이지만 보상은 측정하기 쉬운 한 측면에만</td><td class="l">(C)의 질문(무엇을 보상할까)에 대한 설명 → 맨 끝</td></tr>
</table>
<h3>② 정답: ③ (B)-(C)-(A)</h3>
<div class="key">고객 관리가 중요하다는 관리자 → (B) 그것은 신호, 그런데 전화 수로 급여를 주면 '빨리'라는 다른 신호 → (C) 그런 엇갈린 신호가 혼란을 주고, 무엇을 보상할지의 문제가 된다 → (A) 보상은 측정하기 쉬운 한 측면에만 주어져 나머지는 무시하라는 메시지를 보낸다.</div>
<h3>③ 오답 순서가 안 되는 이유</h3>
<ul class="ch">
<li>(A)로 시작(①) <span class="x">— 성과·보상 이야기가 '고객 관리' 발언 바로 뒤에 오면 연결 고리가 없습니다.</span></li>
<li>(B)-(A)-(C)(②) <span class="x">— (C)의 mixed signals는 (B)의 두 신호 바로 뒤에 와야 합니다.</span></li>
<li>(C)로 시작(④, ⑤) <span class="x">— 엇갈린 신호가 아직 하나(말)뿐입니다. 인센티브 신호가 (B)에서 먼저 나와야 합니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>Such + 명사</b>(Such mixed signals)는 앞 단락에 그 명사의 구체적 내용(서로 다른 두 신호)이 있어야 합니다.</div>'''

S['37'] = '<h2>37번 · 글의 순서 [3점]</h2>\n' + img(37) + '''<h3>① 단서 정리</h3>
<table>
<tr><th>단락</th><th>첫머리 단서</th><th>무엇을 받나</th></tr>
<tr><td>주어진 글</td><td class="l">양식 대서양 연어의 초기 선별은 <b>40개의 서로 다른 강</b>에서 잡은 물고기로 이루어졌다</td><td class="l">→ 강마다 다른 점이 이어질 차례</td></tr>
<tr><td>(C)</td><td class="l"><b>Every salmon river</b> has its own unique set of challenges … 유콘강, 북쪽 강</td><td class="l">40개 강의 차이를 구체화 → 바로 뒤</td></tr>
<tr><td>(A)</td><td class="l"><b>But whatever the manifestation of difference</b> … 교배하면 더 빨리 자랐다</td><td class="l">(C)의 차이를 받아 반전 → (C) 뒤</td></tr>
<tr><td>(B)</td><td class="l"><b>And because</b> salmon … can produce many thousands of offspring … 빠르게 새 품종</td><td class="l">(A)의 교배에 이유·결과를 더함 → 맨 끝</td></tr>
</table>
<h3>② 정답: ④ (C)-(A)-(B)</h3>
<div class="key">40개 강의 연어로 선별 → (C) 강마다 다른 환경에 적응한 물고기(지방 비축, 빠른 성장) → (A) 그러나 차이가 무엇이든 특정 계통을 교배하면 더 빨리 자랐다 → (B) 그리고 연어는 자손이 수천 마리라 소수의 개체로 새로운 고생산 품종을 빠르게 만들 수 있었다.</div>
<h3>③ 오답 순서가 안 되는 이유</h3>
<ul class="ch">
<li>(A)로 시작(①) <span class="x">— the manifestation of difference가 가리킬 '차이'가 아직 나오지 않았습니다.</span></li>
<li>(B)로 시작(②, ③) <span class="x">— And because로 시작해 앞에 이어질 내용(교배)이 필요합니다.</span></li>
<li>(C)-(B)-(A)(⑤) <span class="x">— (B)의 favorable individuals(유리한 개체)는 (A)의 교배 결과가 먼저 나와야 자연스럽습니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>But whatever + 명사</b>(그 차이가 무엇이든)는 앞에 '차이'의 예들이 나열된 단락 뒤에 옵니다. 추상 명사(difference)가 받는 구체적 내용을 찾으세요.</div>'''

S['38'] = '<h2>38번 · 문장 삽입 [2점]</h2>\n' + img(38) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<p><b>Citizen engagement</b> involves people helping <b>governments, rather than scientists</b>, to improve public services and policies in their communities.<br>→ 앞에는 '과학자를 돕는' 시민 과학 설명이, 뒤에는 정부·공공 서비스를 돕는 시민 참여의 예가 와야 합니다.</p>
<h3>② 위치별 점검</h3>
<table>
<tr><th>위치</th><th>앞 / 뒤</th><th>판단</th></tr>
<tr><td>①·②</td><td class="l">인터넷·모바일 기술이 시민 과학과 시민 참여의 성장을 가능하게 했다</td><td class="l">× 시민 과학 정의가 아직 안 나옴</td></tr>
<tr><td>③·④</td><td class="l">시민 과학은 과학자를 도움, 수천 개의 프로젝트(생물 다양성, 대기 질, 천문학)</td><td class="l">× 시민 과학 설명이 진행 중</td></tr>
<tr><td>⑤</td><td class="l">앞: 식물 관찰, 표본 수집, 은하 분류, DNA 분석(과학 활동) / 뒤: <b>Examples include</b> 재난 서비스 웹사이트, 비상 대응팀</td><td class="l">○ 과학 활동 → 시민 참여 정의 → 공공 서비스 예</td></tr>
</table>
<h3>③ 정답: ⑤</h3>
<div class="key">시민 과학 자원봉사자들은 관찰·표본 수집·분석 등 과학 활동에 참여한다 → <b>[주어진 문장] 시민 참여는 과학자가 아닌 정부를 도와 공공 서비스와 정책을 개선하는 것이다</b> → 그 예로 재난 대응 웹사이트와 비상 대응팀이 있다.</div>
<div class="tip"><b>삽입 공략법</b> ⑤ 뒤의 Examples(재난 웹사이트)는 과학 활동이 아닙니다. 앞뒤 내용이 <b>갑자기 바뀌는 지점</b>이 새 개념(시민 참여)을 정의하는 주어진 문장의 자리입니다.</div>'''

S['39'] = '<h2>39번 · 문장 삽입 [3점]</h2>\n' + img(39) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<p><b>However</b>, <b>melody alone</b> would not normally keep the listener’s attention for long because a piece of music needs <b>some variety and contrasting elements</b> from time to time.<br>→ 앞에는 '선율에 집중하라(다른 요소는 줄여라)'는 내용이, 뒤에는 반복과 다양성의 균형이 와야 합니다.</p>
<h3>② 위치별 점검</h3>
<table>
<tr><th>위치</th><th>앞 / 뒤</th><th>판단</th></tr>
<tr><td>①·②</td><td class="l">한 요소에 집중하면 다른 요소는 줄여야 한다, 인간의 주의력 한계</td><td class="l">× 선율 이야기가 아직 없음</td></tr>
<tr><td>③</td><td class="l">앞: 선율에 집중하려면 <b>음색 변화를 피하라</b> / 뒤: 작곡에서 가장 어려운 것은 <b>반복과 다양성의 균형</b></td><td class="l">○ 선율 집중 → However 선율만으론 부족(다양성 필요) → 균형</td></tr>
<tr><td>④·⑤</td><td class="l">대조가 일어나는 관계망, 대조 전의 준비 단계</td><td class="l">× 이미 다양성 논의가 진행 중</td></tr>
</table>
<h3>③ 정답: ③</h3>
<div class="key">선율에 집중하려면 대조적인 음색 변화를 피해야 한다 → <b>[주어진 문장] 그러나 선율만으로는 주의를 오래 끌지 못한다, 다양성과 대조가 필요하다</b> → 그래서 작곡의 어려움은 반복과 다양성의 균형을 찾는 것이다.</div>
<div class="tip"><b>삽입 공략법</b> 주어진 문장의 <b>melody alone</b>은 앞 문장의 melodic lines를, <b>variety</b>는 뒤 문장의 diversity를 연결합니다. 앞뒤 키워드가 동시에 맞는 자리를 찾으세요.</div>'''

S['40'] = '<h2>40번 · 요약문 완성 [2점]</h2>\n' + img(40) + '''<h3>① 요약문 구조</h3>
<p>While stage lighting designs in the early days focused on <b>(A)</b> visibility, they later shifted to <b>(B)</b> illumination to enhance dramatic effect.<br>→ 초기 무대 조명은 가시성을 (A)하는 데 집중했지만, 이후 극적 효과를 높이려고 (B)한 조명으로 바뀌었다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">this philosophy of lighting was based on the premise that <b>more was better</b> … <b>selective visibility</b>, which simply refers to revealing to an audience <b>only what needs to be seen</b></span><br>(A) 많을수록 좋다 = 가시성을 <b>maximizing(극대화)</b>. (B) 보여야 할 것만 선택적으로 = <b>strategic(전략적인)</b> 조명. 정답은 <b>① maximizing …… strategic</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① maximizing …… strategic <span class="o">— 정답.</span> more was better ↔ maximizing, selective ↔ strategic</li>
<li>② increasing …… uniform <span class="x">— (A)는 맞지만 (B) '균일한' 조명은 선택적 가시성과 반대입니다.</span></li>
<li>③ controlling …… minimal <span class="x">— (A) 초기에는 '통제'가 아니라 '많이' 비추는 것이 목표였습니다.</span></li>
<li>④ reducing …… targeted <span class="x">— (B)는 그럴듯하지만 (A) '줄이는'은 정반대입니다.</span></li>
<li>⑤ limiting …… purposeful <span class="x">— (B)는 그럴듯하지만 (A) '제한하는'이 틀립니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>the more</b> footcandles or lumens placed on a stage or in a room, <b>the better</b> visibility that you had</span><br>the 비교급 ~, the 비교급 …: '~할수록 더 …'. '더 많을수록 좋다'는 초기 철학(A)을 그대로 보여 주는 구문입니다.</div>
<div class="tip"><b>요약문 공략법</b> While로 대조되는 요약문은 (A)와 (B)가 <b>반대 방향</b>입니다. (A)를 먼저 확정(maximizing·increasing)하고 (B)에서 '선택적'과 같은 말을 고르세요.</div>'''

json.dump(S, open('secs_09g3.json', 'w'), ensure_ascii=False)
print(len(S))
