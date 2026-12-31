import json, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'REF'
B = f'https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g3/'
def img(n, lab=None):
    lab = lab or f'{n}번'
    return (f'<img src="{B}q{n}.png" alt="2026년 10월 고3 영어 모의고사 {lab} 발문 지문 선택지 해석 어휘">\n'
            '<p class="cap">발문·지문·선택지·해석·어휘</p>\n')
S = {}
S['21'] = '<h2>21번 · 함축 의미 추론 [3점]</h2>\n' + img(21) + '''<h3>① 지문 구조</h3>
<p><b>문제 제기</b> 번역이 원문을 '반영'하는지 '변형'하는지라는 철학적 딜레마는 치워야 한다 → <b>근거</b> Merleau-Ponty의 지각론: 우리는 대상을 '보는' 것도 '구성하는' 것도 아니다 → 지각은 세계를 찾지도 만들지도 않고 <b>드러낸다(reveal)</b> = 암실의 현상액(révélateur) → <b>적용</b> 마찬가지로 번역은 원문을 '현상한다' → 번역가는 원문을 단순히 인식하지도, 원래 아닌 것으로 바꾸지도 않는다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">Translators don’t simply “recognize” what’s there, but nor are we “changing” it into anything <b>it isn’t already</b></span><br>사진 현상은 필름에 이미 있는 상을 눈에 보이게 하는 과정입니다. 즉 <b>① 새로운 것을 지어내지 않고 이미 있는 것을 보이게 한다</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① brings into view what already exists without inventing anything new <span class="o">— 정답.</span> reveals ↔ brings into view, nor are we changing it into anything it isn’t already ↔ without inventing</li>
<li>② invents ideologically driven values that are not grounded in the original <span class="x">— '지어낸다(invent)'는 글이 부정한 '변형'입니다.</span></li>
<li>③ provides detailed background information … to enhance reader comprehension <span class="x">— 배경 정보 제공은 글에 없습니다.</span></li>
<li>④ introduces a completely new interpretation that appeals to the target readers <span class="x">— '완전히 새로운 해석'은 changing it into anything it isn’t already와 반대입니다.</span></li>
<li>⑤ exploits a work of art in order to convey the translator’s perspectives <span class="x">— 번역가의 관점을 전달하는 도구로 쓴다는 말은 없습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">perception <b>neither</b> finds the world <b>nor</b> creates it: it reveals it</span><br>neither A nor B: 'A도 B도 아니다'. 두 극단(찾기·만들기)을 모두 부정하고 제3의 길(드러내기)을 제시하는 구조가 밑줄의 뜻을 정합니다.</div>
<div class="tip"><b>함축 의미 공략법</b> 비유가 <b>neither A nor B</b>로 두 극단을 부정하면, 정답은 둘 다 아닌 제3의 의미입니다. 한쪽 극단(새로 만들기 ②·④)을 담은 선택지를 지우세요.</div>'''

S['29'] = '<h2>29번 · 어법 [2점]</h2>\n' + img(29) + '''<h3>① 지문 구조</h3>
<p><b>주장</b> 연역은 안전하다고 느끼게 한다: 문제 상황의 모든 요소와 관계를 알면 결과를 확신을 갖고 연역할 수 있다 → 실무에서는 '논리적' 전략, '모범 사례'를 믿는 형태로 나타난다 → <b>한계</b> 이런 순수 논리는 모든 요소를 완전히 아는 <b>닫힌 세계</b>에서만 가능하다 → 현실에서는 결코 일어나지 않으며, 일어난다면 기계적이고 재미없는 추론일 뿐 → 그래도 연역을 썼다고 주장하고 싶은 유혹은 강하다.</p>
<h3>② 정답: ③ which → in which</h3>
<div class="key"><span class="en">a closed world, ③ <b>which</b> we are absolutely sure we know all the elements of the problem situation …</span><br>which 뒤가 주어(we)와 목적어(all the elements)를 모두 갖춘 <b>완전한 절</b>입니다. 관계대명사 which는 불완전한 절을 이끌어야 하므로, 장소(world)를 받는 <b>in which</b>(= where)가 맞습니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① confidently <span class="x">— 동사 deduce를 꾸미는 부사 자리라 맞습니다.</span></li>
<li>② that <span class="x">— the belief that …: belief의 내용을 설명하는 동격 접속사로, 뒤가 완전한 절이라 맞습니다.</span></li>
<li class="ans">③ which <span class="o">— 정답(틀린 것).</span> 완전한 절 → in which</li>
<li>④ does <span class="x">— when it does = when it happens. 앞의 동사 happens를 대신하는 대동사입니다.</span></li>
<li>⑤ to claim <span class="x">— it is tempting to claim: 가주어 it의 진주어 to부정사가 맞습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">this claim to pure rationality is <b>so</b> strong <b>that</b> we don’t even have to defend the result</span><br>so ~ that …: '너무 ~해서 …하다'. 연역에 대한 믿음이 얼마나 강한지 보여 주는 결론 문장입니다.</div>
<div class="tip"><b>어법 공략법</b> 관계사 자리가 나오면 <b>뒤 절이 완전한지</b>부터 보세요. 완전하면 관계부사·전치사 + 관계대명사(where, in which), 불완전하면 관계대명사(which, that)입니다.</div>'''

S['30'] = '<h2>30번 · 문맥상 낱말의 쓰임 [3점]</h2>\n' + img(30) + '''<h3>① 지문 구조</h3>
<p><b>통념</b> 커버 밴드는 연주자 서열의 맨 아래로, 예술적 비중을 거의 인정받지 못한다 → <b>반론(However)</b> 커버 연주는 미학적·교육적·경제적 역할을 (①) 수행한다 → 신인 밴드는 학습 과정으로 커버를 (②) 익힌다 → '오리지널' 연주자도 커버를 몇 곡 한다 → 경력 상승이 독창성과 직결되므로 커버와 오리지널의 구분은 (③) ___하다 → 커버는 음악 전통에 (④) 참여하며 음악성을 얻는 수습 과정 → 펍 매니저에게 커버는 (⑤) 검증된 상품이다.</p>
<h3>② 정답: ③ absent → important</h3>
<div class="key"><span class="en">The distinction between ‘cover’ and ‘original’ is ③ <b>absent</b> since upward career mobility is directly tied to notions of originality.</span><br>since 뒤의 이유: 경력 상승이 '독창성'과 직결된다 → 그렇다면 커버와 오리지널의 구분은 '없는' 것이 아니라 <b>중요한(important)</b> 것입니다. 첫 문장의 '서열(status hierarchy)'도 같은 방향입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① fulfil <span class="x">— However 뒤에서 커버 연주가 여러 역할을 '수행한다'. 적절합니다.</span></li>
<li>② mastering <span class="x">— 신인 밴드가 학습 과정의 일부로 커버를 '익힌다'. 적절합니다.</span></li>
<li class="ans">③ absent <span class="o">— 정답(부적절).</span> since 이유(독창성과 직결)와 어긋남 → important</li>
<li>④ engaging <span class="x">— 음악 전통에 '참여하며' 음악성을 얻는다. 적절합니다.</span></li>
<li>⑤ proven <span class="x">— 펍 매니저에게 커버는 관객이 공감하는 '검증된' 상품이다. 적절합니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Reliance on someone else’s material <b>concedes that</b> you have nothing of your own to say.</span><br>concede that …: '~임을 인정하다'. 남의 곡에 의존하면 할 말이 없다고 인정하는 셈이라는 통념이 '구분이 중요하다'는 근거가 됩니다.</div>
<div class="tip"><b>어휘 공략법</b> 밑줄이 <b>since·because</b> 절의 결과 자리에 있으면, 이유와 결과가 논리적으로 맞는지 확인하세요. '독창성과 직결 → 구분이 없다'처럼 어긋나면 그 낱말이 정답입니다.</div>'''

S['42'] = '<h2>42번 · 장문 어휘 [2점] (41번 제목 포함)</h2>\n' + img('41-42', '41~42번') + '''<h3>① 지문 구조</h3>
<p><b>주장</b> 인간만이 집단에서 외부 박자에 맞춰 움직임을 유연하게 동기화할 수 있다 → 이 능력이 인간을 동물과 (a) 구분한다 → 함께 음악하기는 사회적 유대의 강력한 유발 요인 → <b>비교</b> Dunbar의 음성 그루밍 가설처럼 음악이 손 그루밍을 (b) 대체했을 수 있다 → 집단이 커지면 유지할 관계 수가 (c) 늘어나 촉각만으로는 부족해지고, 자연 선택은 여러 명과 동시에 말하기 같은 대안을 (d) ___할 것 → 음악은 더 많은 사람이 함께할 수 있어 (e) 더 분명한 후보다.</p>
<h3>② 정답: ④ (d) reject → favor</h3>
<div class="key"><span class="en">an individual can no longer maintain its social networks with tactile interactions alone, and selection will (d) <b>reject</b> alternative mechanisms such as talking to several individuals at the same time.</span><br>촉각만으로 관계를 유지할 수 없으니, 자연 선택은 대안(여러 명과 동시에 말하기)을 '거부'하는 것이 아니라 <b>선호할(favor)</b> 것입니다. 이것이 언어(음성 그루밍)가 생긴 이유라는 가설입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>(a) separates <span class="x">— 집단 동기화 능력이 인간을 동물과 '구분한다'. 적절합니다.</span></li>
<li>(b) replaced <span class="x">— 음악이 손 그루밍을 유대의 주된 수단으로 '대체했을' 수 있다. 적절합니다.</span></li>
<li>(c) increases <span class="x">— 집단 크기가 커지면 유지할 관계 수가 '늘어난다'. 적절합니다.</span></li>
<li class="ans">(d) reject <span class="o">— 정답(부적절).</span> 촉각만으로 부족 → 대안을 favor</li>
<li>(e) more obvious <span class="x">— 더 많은 사람이 함께 음악할 수 있어 '더 분명한' 후보. 적절합니다.</span></li>
</ul>
<h3>④ 41번 제목도 함께 [2점]</h3>
<div class="key">집단 동기화 능력은 인간 고유의 것이고, 함께 음악하기가 사회적 유대를 만든다 → <b>⑤ Making Music Collectively: What Binds Humans Together</b>. ②(큰 집단으로 사는 이유)는 원인과 결과를 뒤집었고, ③은 동물 이야기, ①·④는 언어 학습·의도 전달로 소재가 다릅니다.</div>
<div class="tip"><b>장문 어휘 공략법</b> '~할 수 없게 되면(can no longer …) 대안이 필요하다'는 흐름에서 대안을 '거부'하는 낱말이 나오면 의심하세요. 문제 → 대안 선호가 자연스러운 방향입니다.</div>'''

S['31'] = '<h2>31번 · 빈칸 추론(단어) [2점]</h2>\n' + img(31) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주장</b> 정치 철학자들이 인간 본성에 대해 내린 일반화는 거의 다 틀렸다 → 역사·예술·과학을 통틀어 아는 것이 있다면 <b>특성이 다양하다(traits vary)</b>는 것 → <b>빈칸 문장</b> 극단적 이기심부터 극단적 자기희생까지 분포를 그리면 ______을 얻는다 → 지능·합리성·공격성도 마찬가지로 범위가 나오고 대부분은 중간에 있다 → 범주적으로 보편적인 특성은 거의 없다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">it is that <b>traits vary</b> … Do the same with intelligence … and you will <b>find a range</b></span><br>빈칸 바로 앞 traits vary와 뒤 Do the same … find a range가 같은 결과를 말합니다 → <b>④ variation(변이, 다양성)</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① bias <span class="x">— 일반화가 '틀렸다'에서 떠올릴 수 있지만, 분포 그래프의 결과는 편향이 아닙니다.</span></li>
<li>② progress <span class="x">— 진보는 다루지 않습니다.</span></li>
<li>③ uniformity <span class="x">— '균일성'은 정답과 정반대입니다. 범주적 보편성이 없다는 결론과 충돌합니다.</span></li>
<li class="ans">④ variation <span class="o">— 정답.</span> traits vary, a range, a spectrum</li>
<li>⑤ distortion <span class="x">— 왜곡에 관한 내용은 없습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">We are <b>no more</b> selfish <b>than</b> we are selfless</span><br>no more A than B: 'B가 아닌 것처럼 A도 아니다', 즉 둘 다 아니고 중간이다. 스펙트럼의 중간이라는 결론을 반복하는 구문입니다.</div>
<div class="tip"><b>빈칸 공략법</b> <b>명령문 + and you will ~</b>(그래프를 그려 보면 ~을 얻는다)의 빈칸은 바로 다음 문장의 Do the same … and you will find ~와 같은 결과입니다.</div>'''

S['32'] = '<h2>32번 · 빈칸 추론(구) [2점]</h2>\n' + img(32) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주제</b> 성찰형 고객 서비스 챗봇은 자기 평가로 응답을 계속 개선한다 → 과거 대화를 자기 분석해 패턴·강점·약점을 찾는다 → <b>빈칸 문장</b> 자기 평가의 핵심은 ______하는 능력이다 → 사용자 피드백·감정 분석·대화 지표로 응답의 성공과 실패를 측정한다 → 불만족 대화와 만족 대화를 각각 분석해 개선한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">Chatbots can review user feedback, sentiment analysis, and conversation metrics to <b>measure the success or failure of their responses</b>.</span><br>빈칸 바로 뒤 문장이 빈칸을 풀어 씁니다 → <b>⑤ 과거 대화의 결과를 분석하는 능력</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① to provide scripted responses to users <span class="x">— 정해진 대본 응답은 '성찰'과 반대입니다.</span></li>
<li>② to find more cost-effective communication channels <span class="x">— 비용 효율은 나오지 않습니다.</span></li>
<li>③ to keep users from noticing previous conversation errors <span class="x">— 오류를 숨기는 것이 아니라 찾아서 고치는 글입니다.</span></li>
<li>④ to enhance the speed of the system’s responses <span class="x">— 속도는 언급되지 않습니다.</span></li>
<li class="ans">⑤ to analyze the outcomes of past conversations <span class="o">— 정답.</span> introspecting on past conversations, measure the success or failure</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>By studying</b> the characteristics of these successful interactions, the chatbot can reinforce effective response strategies</span><br>By -ing: '~함으로써'. 실패 사례(By reflecting on these instances)와 성공 사례(By studying …) 분석이 대구를 이룹니다.</div>
<div class="tip"><b>빈칸 공략법</b> 'One key aspect … is ______' 다음 문장은 대부분 빈칸의 구체적 설명입니다. 다음 문장의 동사(review, measure)를 요약한 선택지를 고르세요.</div>'''

S['33'] = '<h2>33번 · 빈칸 추론(구) [3점]</h2>\n' + img(33) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>문제</b> AI의 가장 큰 장애물은 인간의 과업 대부분이 규칙과 경계가 깔끔하지 않다는 것 → '회색 지대'(붐비는 도로 운전)에서 AI가 흔들린다 → 자율 주행 택시의 혼란 사례 → 실패가 영구적 손실인 열린 세계에서는 아직 믿을 수 없다 → <b>빈칸 문장(결론)</b> 모델이 커지고 데이터가 늘면 나아질 수 있지만, 우리가 ______한 세상에 대처하며 보이는 지적 수행의 패턴을 더 많이 모방해야만 나아진다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">most human tasks <b>aren’t nearly as tidy</b> in their rules and boundaries … open-world environments</span><br>규칙과 경계가 깔끔하지 않은 열린 세계 = 데이터로 완전히 담을 수 없는 세계 → <b>⑤ 어떤 데이터 세트도 결코 담을 수 없는</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① data sets can easily predict <span class="x">— 데이터로 쉽게 예측된다면 AI가 흔들릴 이유가 없습니다.</span></li>
<li>② clear rules and boundaries dominate <span class="x">— aren’t nearly as tidy와 정반대입니다.</span></li>
<li>③ humans cannot influence in any way <span class="x">— 인간의 영향력은 글의 초점이 아닙니다.</span></li>
<li>④ we have under control owing to AI <span class="x">— AI가 아직 믿을 수 없다는 글과 반대입니다.</span></li>
<li class="ans">⑤ no data set can ever contain <span class="o">— 정답.</span> gray areas, open-world, aren’t nearly as tidy</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">they will improve <b>only by</b> mirroring more of the patterns found in our intelligent performances</span><br>only by -ing: '~해야만'. 데이터 증가만으로는 부족하고 인간 지능의 패턴을 모방해야 한다는 조건을 강조합니다.</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸이 'a world that ______'처럼 배경을 묘사하면, 글이 반복한 세계의 성격(aren’t nearly as tidy, gray areas, open-world)을 한 구로 바꾼 선택지를 찾으세요.</div>'''

S['34'] = '<h2>34번 · 빈칸 추론(구) [3점]</h2>\n' + img(34) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>배경</b> 상업 문화가 민속 문화 관행을 지하로 밀어냈지만, 사람들은 여전히 노래를 짓고 시를 썼으며, 대중 매체에 반응하는 풀뿌리 팬 공동체가 생겼다 → <b>구분</b> 대량 문화(생산의 범주) vs 대중문화(소비의 범주) → 대중문화는 대량 문화의 재료가 소비자 손에 들어가 '우리 노래'가 되거나 팬 소설을 낳을 때 생긴다 → <b>빈칸 문장</b> 다시 말해 대중문화는 ______할 때 일어난다 → 이 대안적 문화 경제는 닫힌 문 뒤, 작은 친구·이웃 사이에서만 돌았다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">pushed <b>folk culture</b> practices underground … its products circulated only among a <b>small circle of friends and neighbors</b></span><br>소비자가 대량 생산물을 자기 것으로 만들어 작은 공동체 안에서 나누는 것 = 민속 문화의 방식 → <b>② 대량 문화가 다시 민속 문화로 끌려 들어간다</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① fans react to media content as its producers intended <span class="x">— '우리 노래', 팬 소설은 제작자 의도를 넘어선 재창조입니다.</span></li>
<li class="ans">② mass culture gets pulled back into folk culture <span class="o">— 정답.</span> folk culture practices underground → grassroots → small circle</li>
<li>③ the market blocks otherwise accessible content <span class="x">— 시장의 차단은 나오지 않습니다.</span></li>
<li>④ culture industries import unknown folk practices <span class="x">— 산업은 이 경제를 마주할 필요조차 없었다고 했습니다.</span></li>
<li>⑤ the industry popularizes overlooked cultural practices <span class="x">— 주체가 산업이 아니라 소비자입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">popular culture is <b>what happens to</b> the materials of mass culture <b>when</b> they get into the hands of consumers</span><br>what happens to A when …: '…할 때 A에 일어나는 일'. 빈칸 문장 popular culture is what happens as ______가 이 정의를 그대로 바꿔 말합니다.</div>
<div class="tip"><b>빈칸 공략법</b> <b>In other words</b> 빈칸은 앞 정의의 재진술인데, 이 문항은 글 첫 부분의 개념(folk culture)까지 끌어와야 풀립니다. 첫 문장과 마지막 문장을 함께 보세요.</div>'''

S['36'] = '<h2>36번 · 글의 순서 [3점]</h2>\n' + img(36) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l">We can observe whether the person is hitting someone … infer aggressiveness</td><td class="l">'공격성은 직접 관찰할 수 없다' → (C) 끝 예시</td></tr>
<tr><td>(B)</td><td class="l">One may argue that even basic perceptions such as colour and size …</td><td class="l">사물(색·크기) 판단과의 비교 → (A) 끝 judging inanimate objects</td></tr>
<tr><td>(C)</td><td class="l">no sensory receptors for <b>these attributes</b></td><td class="l">속성 목록 → 주어진 글의 intelligence, aggressiveness …</td></tr></table>
<h3>② 정답 흐름: (C) - (A) - (B) ④</h3>
<div class="key">주어진 글: 사회 인지는 지능·신뢰성·공격성 같은 속성에 관심 → (C) 이런 속성을 감지하는 감각 수용체가 없다, 예: 공격성은 직접 볼 수 없다 → (A) 때리는 행동은 관찰해 공격성을 추론할 수 있다, 사물 판단보다 훨씬 많은 구성적 처리 필요 → (B) 색·크기도 추론이 필요하다는 반론에 However, 사회적 판단이 훨씬 많은 추론을 요구해 사회 인지를 독특하게 만든다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>⑤ (C)-(B)-(A) <span class="x">— (B)의 colour and size 반론은 (A)에서 사물 판단과 비교한 뒤에야 나올 수 있습니다.</span></li>
<li>①·②·③ (A)·(B) 먼저 <span class="x">— these attributes를 받는 (C)가 먼저 와야 '공격성 관찰'(A)이 이어집니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>One may argue … However</b>(예상 반론 → 재반박)는 글의 마지막 단계에 오는 경우가 많습니다. 반론이 가리키는 비교 대상(색·크기 = 사물 판단)이 처음 나오는 단락 뒤에 두세요.</div>'''

S['37'] = '<h2>37번 · 글의 순서 [2점]</h2>\n' + img(37) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l"><b>Moreover</b>, everything we experience has already happened</td><td class="l">뇌의 첫 번째 '속임수' 설명이 끝난 뒤 → (B)</td></tr>
<tr><td>(B)</td><td class="l"><b>The fact that a pistol is used</b> isn’t about tradition</td><td class="l">출발 총 이야기 → (C) 끝 starting pistol</td></tr>
<tr><td>(C)</td><td class="l"><b>For instance</b>, it has to compensate for discrepancies</td><td class="l">뇌의 속임수라는 일반 진술 → 주어진 글</td></tr></table>
<h3>② 정답 흐름: (C) - (B) - (A) ⑤</h3>
<div class="key">주어진 글: 감각을 하나로 통합하려고 뇌는 약간의 속임수를 쓴다 → (C) 예: 감각마다 처리 시간이 달라 시각이 더 느리다, 그래서 단거리 결승은 신호등이 아니라 총으로 시작한다 → (B) 총을 쓰는 이유는 빛보다 소리에 빨리 반응하기 때문, 뇌가 감각에 지연을 걸어 맞춘다 → (A) 게다가 경험은 이미 지나간 일이라 뇌가 움직임을 예측해야 한다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>④ (C)-(A)-(B) <span class="x">— (C) 끝의 출발 총 이야기를 (B)가 바로 받아야 합니다. (A)가 끼면 총 이야기가 끊깁니다.</span></li>
<li>①·②·③ (A)·(B) 먼저 <span class="x">— Moreover(A)는 첫 단락이 될 수 없고, (B)의 a pistol은 앞에 총이 나와야 합니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>For instance → The fact that + 앞 단락 끝 소재 → Moreover(추가)</b>. 앞 단락 마지막 단어(starting pistol)를 다음 단락 첫머리가 받는지 확인하세요.</div>'''

S['38'] = '<h2>38번 · 문장 삽입 [3점]</h2>\n' + img(38) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en"><b>Some</b> may be better adapted to a particular ecological niche, while <b>most</b> are either neutral or do worse.</span><br>Some과 most가 가리킬 복수 대상(변이를 가진 자손)이 앞에 있어야 하고, 뒤에는 '더 잘 적응한 쪽'과 '더 못한 쪽'을 받는 말이 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 호모 사피엔스는 게놈으로 정의된다 / 뒤: 게놈은 돌연변이와 복제 오류를 겪는다. 아직 변이 개체가 나오지 않았습니다.</span></li>
<li>② <span class="x">— 앞: 복제 오류 / 뒤: This comes on top of the genetic lottery. This가 복제 오류를 받으므로 끊으면 안 됩니다.</span></li>
<li>③ <span class="x">— 앞: 유전자 복권 / 뒤: 우리는 모두 변이를 지닌다. 설명이 이어집니다.</span></li>
<li>④ <span class="x">— 앞: 천 개 중 하나꼴로 다르다 / 뒤: 이 '복제 오류'는 결함이 아니라 특징이다. 자연스럽게 이어집니다.</span></li>
<li class="ans">⑤ <span class="o">— 정답.</span> 앞: 다양한 게놈을 가진 자손(offspring)은 자연 선택의 원재료 / 뒤: <b>The former</b>는 생존 가능성이 높고 <b>the latter</b>는 낮다 = 주어진 문장의 better adapted / do worse</li>
</ul>
<div class="tip"><b>삽입 공략법</b> <b>the former / the latter</b>는 바로 앞 문장에 두 대상이 나란히 있어야 합니다. 그 두 대상을 처음 제시하는 문장이 주어진 문장이면, 그 바로 앞이 빈자리입니다.</div>'''

S['39'] = '<h2>39번 · 문장 삽입 [2점]</h2>\n' + img(39) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en"><b>But</b> it would be a mistake to say that scientific truths are the <b>only ones</b> we can ever know for certain.</span><br>But으로 앞 내용(과학의 강점·경계)과 대조하며, '과학적 진리만 확실히 알 수 있다'는 생각을 부정합니다. 뒤에는 '그럼 과학적 진리는 무엇인가'(Rather, …)가 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 과학적 방법이 현실 이해를 발전시킨다 / 뒤: Metaphysics, on the other hand. 과학과 형이상학의 정의가 이어지는 자리입니다.</span></li>
<li>② <span class="x">— 앞: 형이상학의 정의 / 뒤: 두 분야의 경계는 흐릿하다. 연결이 자연스럽습니다.</span></li>
<li class="ans">③ <span class="o">— 정답.</span> 앞: 경계는 흐릿하고 과학이 옛 수수께끼를 푼다 / 뒤: <b>Rather, they are the only ones we can prove</b> — they = scientific truths, '알 수 있는 유일한 것'이 아니라 '증명할 수 있는 유일한 것'</li>
<li>④ <span class="x">— 앞: Rather 문장 / 뒤: In point of fact, 아는 것 대부분은 과학적으로 증명할 수 없다. 이미 이어집니다.</span></li>
<li>⑤ <span class="x">— 앞: 대부분은 증명 불가 / 뒤: 기자 격언 예시. 예시 자리입니다.</span></li>
</ul>
<div class="tip"><b>삽입 공략법</b> <b>Rather</b>로 시작하는 문장은 바로 앞의 부정문(it would be a mistake to say …)을 바로잡습니다. Rather 앞에 부정 진술이 없으면 그 자리가 빈자리입니다.</div>'''

S['40'] = '<h2>40번 · 요약문 완성 [3점]</h2>\n' + img(40) + '''<h3>① 요약문 구조</h3>
<p>While social norms are often practiced <b>(A)</b> in daily interactions, these negotiated rules act as a mechanism that ultimately <b>(B)</b> social ties.<br>→ 사회 규범은 일상 상호작용에서 흔히 (A) 실천되지만, 이렇게 협상된 규칙은 궁극적으로 사회적 유대를 (B)하는 메커니즘으로 작동한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">we typically engage in them <b>without even thinking</b> … we tend to respond <b>automatically</b> … Social norms are the means by which <b>social cohesion is achieved</b>.</span><br>(A) 생각하지 않고 자동으로 = <b>unconsciously</b>. (B) 사회적 결속을 이룬다 = <b>strengthens</b>. 정답은 <b>① unconsciously …… strengthens</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① unconsciously …… strengthens <span class="o">— 정답.</span> without even thinking ↔ unconsciously, cohesion is achieved ↔ strengthens</li>
<li>② unconsciously …… disrupts <span class="x">— (A)는 맞지만 (B) disrupts(방해한다)는 반대입니다.</span></li>
<li>③ habitually …… challenges <span class="x">— (A)는 그럴듯하지만 (B) challenges는 결속과 맞지 않습니다.</span></li>
<li>④ reluctantly …… assesses <span class="x">— '마지못해' 따른다는 말은 없습니다.</span></li>
<li>⑤ reluctantly …… reinforces <span class="x">— (B)는 맞지만 (A) reluctantly가 틀립니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Social norms are <b>the means by which</b> social cohesion is achieved.</span><br>the means by which …: '~이 이루어지는 수단'. 요약문의 a mechanism that ultimately (B) social ties와 1:1로 대응합니다.</div>
<div class="tip"><b>요약문 공략법</b> (A)·(B)가 각각 맞는 선택지가 둘씩 있을 때(②·⑤), 반드시 <b>두 칸을 동시에</b> 본문과 대조하세요. 한 칸만 맞는 선택지가 가장 흔한 함정입니다.</div>'''

json.dump(S, open('secs_10g3.json', 'w'), ensure_ascii=False)
print(len(S))
