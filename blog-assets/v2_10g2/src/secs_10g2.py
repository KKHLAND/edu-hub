import json, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'REF'
B = f'https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g2/'
def img(n, lab=None):
    lab = lab or f'{n}번'
    return (f'<img src="{B}q{n}.png" alt="2026년 10월 고2 영어 모의고사 {lab} 발문 지문 선택지 해석 어휘">\n'
            '<p class="cap">발문·지문·선택지·해석·어휘</p>\n')
S = {}
S['21'] = '<h2>21번 · 함축 의미 추론 [3점]</h2>\n' + img(21) + '''<h3>① 지문 구조</h3>
<p><b>도입</b> 빌려주고 빌리는 일이 세계관을 어떻게 바꾸는지 보려면 이자율이 시간 인식에 미치는 영향을 보라 → <b>예</b> 연 10% 이자로 5년간 빌려준다 → 이 이자율은 돌려받지 못할 위험 + 그 돈을 직접 쓰지 못하는 기회비용을 반영한다 → <b>원리</b> 기간이 길수록 못 받을 가능성이 커지고(미래는 알 수 없으므로) 더 오래 기다려야 한다 → 그래서 돈에는 가격(이자)이 있고, 그 가격은 <b>시간의 가치</b>를 감안한다 → 밑줄: 손 안의 새 한 마리가 숲 속의 두 마리보다 낫다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">This price <b>factors in the value of time</b>. To put it another way, a bird in the hand is worth two in the bush.</span><br>To put it another way(다시 말해)가 바로 앞 문장을 속담으로 바꿔 말합니다. 지금 확실히 가진 것(손 안의 새) = 지금의 돈, 불확실한 미래의 더 큰 것(숲 속의 두 마리) = 나중의 돈. 즉 <b>⑤ 지금 가진 돈이 나중의 같은 금액보다 가치 있다</b>입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① Lenders and borrowers benefit from each other. <span class="x">— 상호 이익은 글의 초점이 아닙니다. 시간의 가치가 핵심입니다.</span></li>
<li>② Spending money now is wiser than keeping it for later. <span class="x">— '지금 쓰라'는 소비 권유로 비약했습니다. 글은 가치 비교이지 행동 권유가 아닙니다.</span></li>
<li>③ The lender decides the interest rate for the borrower. <span class="x">— 누가 이자율을 정하는지는 나오지 않습니다.</span></li>
<li>④ Borrowing money involves the risk of damaging one’s credit. <span class="x">— risk가 나오지만 '상환받지 못할' 빌려준 사람의 위험이지 신용 하락이 아닙니다.</span></li>
<li class="ans">⑤ Money you have now is more valuable than the same amount later. <span class="o">— 정답.</span> the value of time, opportunity cost, further into the future</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>The longer</b> the term of the loan, <b>the higher</b> the chance you won’t be paid back</span><br>the 비교급 …, the 비교급 ~: '~할수록 더 …하다'. 기간과 위험이 함께 커진다는 논리의 뼈대입니다.</div>
<div class="tip"><b>함축 의미 공략법</b> 밑줄 앞에 <b>To put it another way, In other words</b>가 있으면 바로 앞 문장(factors in the value of time)이 정답의 재료입니다. 속담을 그대로 행동 지침으로 바꾼 선택지(②)를 조심하세요.</div>'''

S['29'] = '<h2>29번 · 어법 [3점]</h2>\n' + img(29) + '''<h3>① 지문 구조</h3>
<p><b>비유</b> 생존은 해마다 허들을 넘는 경주 → 초기의 허들은 매우 높았다(자연은 생명을 낭비한다) → <b>예</b> 무화과 씨앗 중 하나만 나무가 된다, 개코원숭이의 4분의 1이 1년 안에 죽는다 → 전근대 인간의 유아 사망률도 유인원과 비슷했다 → 수렵 채집인 조상의 4분의 1은 첫 생일을 못 넘기고 또 4분의 1은 번식 전에 죽었다 → 그렇지 않았다면 인구 급증은 훨씬 일찍 일어났을 것이다.</p>
<h3>② 정답: ⑤ them → whom</h3>
<div class="key"><span class="en">Things were little better for our hunter-gatherer ancestors, a quarter of ⑤ <b>them</b> failed to reach their first birthday, while …</span><br>두 절이 <b>콤마로만</b> 연결되어 접속사가 없습니다. 앞 절의 ancestors를 받으면서 절을 이어 주는 관계대명사가 필요하므로 <b>a quarter of whom</b>이 맞습니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① in which <span class="x">— a race in which a hurdle has to be jumped: 뒤가 완전한 절(수동태)이라 전치사 + 관계대명사가 맞습니다.</span></li>
<li>② become <span class="x">— From only a very small number of figs will even one of many seeds become: 부사구가 앞으로 나와 조동사 will이 도치된 구조라 원형이 맞습니다.</span></li>
<li>③ is <span class="x">— 콤마 뒤 which가 앞 절 전체를 받으므로 단수 동사 is가 맞습니다.</span></li>
<li>④ those <span class="x">— Infant mortality rates를 받으므로 복수 those가 맞습니다.</span></li>
<li class="ans">⑤ them <span class="o">— 정답(틀린 것).</span> 접속사 없이 절이 이어짐 → whom</li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en"><b>Had it been</b> otherwise, the huge recent growth in human population <b>would have occurred</b> much earlier.</span><br>If it had been otherwise에서 if를 생략하고 had를 앞으로 보낸 가정법 과거완료 도치입니다.</div>
<div class="tip"><b>어법 공략법</b> 대명사(them, it)가 <b>콤마 뒤 절의 주어 부분</b>에 있으면 접속사가 있는지 확인하세요. 없으면 관계대명사(whom, which) 자리입니다. 수량 표현 + of + whom은 단골 출제 구조입니다.</div>'''

S['30'] = '<h2>30번 · 문맥상 낱말의 쓰임 [2점]</h2>\n' + img(30) + '''<h3>① 지문 구조</h3>
<p><b>연구</b> McMahan 교수의 연구는 비언어 신호의 우위를 확인했다 → 특히 말과 비언어 메시지가 <b>어긋날 때</b> 두드러진다 → 그래서 비언어 소통이 말과 맞지 않으면 말로 조종하려는 시도는 (①) 실패한다 → 사람들은 비언어 메시지를 (②) 더 믿는다 → <b>예1</b> 함께 있어 즐겁다면서 시선을 피하고 억지로 웃으면 말을 덜 (③) 믿는다 → <b>예2</b> 동료가 (④) ___ 표정으로 일을 대신 맡아 즐거웠다고 하면, 그 말을 믿지 않을 것이다.</p>
<h3>② 정답: ④ smiling → displeased</h3>
<div class="key"><span class="en">your colleague tells you with a ④ <b>smiling</b> expression that they were happy to take over your workload. You might not believe that they enjoyed …</span><br>말을 '믿지 않는' 이유는 표정이 말과 <b>어긋나기</b> 때문입니다. 웃는 표정은 '즐거웠다'는 말과 일치하므로 불신의 근거가 될 수 없습니다. <b>displeased(언짢은)</b> 표정이어야 합니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① fail <span class="x">— 비언어 신호가 말과 맞지 않으면 말로 조종하려는 시도는 '실패한다'. 적절합니다.</span></li>
<li>② more <span class="x">— 비언어 메시지를 말보다 '더' 믿는다(dominance of nonverbal signals). 적절합니다.</span></li>
<li>③ believe <span class="x">— 시선을 피하고 억지로 웃으면 그 말을 덜 '믿게' 된다. 적절합니다.</span></li>
<li class="ans">④ smiling <span class="o">— 정답(부적절).</span> 말과 어긋나야 불신 → displeased</li>
<li>⑤ replacing <span class="x">— 자리를 비운 동안 '대신하는' 것을 즐겼다는 말. 적절합니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Attempts to manipulate another person verbally are therefore likely to fail <b>if</b> the accompanying nonverbal communication <b>does not match</b> the spoken message.</span><br>이 조건문이 글 전체의 판정 기준입니다. 예시마다 '말 ≠ 표정'인지 확인하면 ④가 드러납니다.</div>
<div class="tip"><b>어휘 공략법</b> 예시 문단의 밑줄은 <b>주제 문장의 조건(말과 비언어의 불일치)</b>에 맞는지로 판단하세요. 같은 원리의 첫 예시(looking away, forcing a smile)와 비교하면 두 번째 예시의 어색한 낱말이 보입니다.</div>'''

S['42'] = '<h2>42번 · 장문 어휘 [2점] (41번 제목 포함)</h2>\n' + img('41-42', '41~42번') + '''<h3>① 지문 구조</h3>
<p><b>문제</b> 지루함을 제대로 다루지 않으면 우울·절망·짜증이 생긴다 → 재미있는 활동만이 행복의 길이라 믿으면 그 활동에 (a) 의존하게 된다 → 한가한 시간은 (b) 골치 아픈 생각과 행동으로 채워지기 쉽다 → <b>전환</b> 지루함을 자기 계발·성찰의 시간으로 보라 → 지루함은 위험이 없는 안전한 곳에서만 누리는 사치로, 환경을 감상하고 이해할 기회를 (c)___ → 위험한 상황에서는 지루함이라는 사치가 (d) 불가능하다 → 지루함을 개인 발전과 (e) 건설적인 사색의 기회로 봐야 한다.</p>
<h3>② 정답: ③ (c) removing → providing</h3>
<div class="key"><span class="en">Boredom can be perceived as a luxury that typically manifests in safe and inactive situations, (c) <b>removing</b> an occasion to appreciate and comprehend the environment.</span><br>지루함은 '사치'이자 '기회'라는 흐름이고, 바로 뒤에서 It represents an occasion to listen, observe, and appreciate라고 했습니다. 기회를 '없애는' 것이 아니라 <b>제공하는(providing)</b> 것입니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>(a) dependent <span class="x">— 재미있는 활동만 찾으면 그 활동에 '의존하게' 된다. 적절합니다.</span></li>
<li>(b) troubling <span class="x">— 한가한 시간은 악마의 작업장, 즉 '골치 아픈' 생각과 행동으로 채워진다. 적절합니다.</span></li>
<li class="ans">(c) removing <span class="o">— 정답(부적절).</span> an occasion to appreciate … → providing</li>
<li>(d) unavailable <span class="x">— 위험한 상황에서는 지루함이라는 사치를 누릴 수 '없다'. 적절합니다.</span></li>
<li>(e) constructive <span class="x">— 지루함을 개인 발전과 '건설적인' 사색의 기회로 봐야 한다. 적절합니다.</span></li>
</ul>
<h3>④ 41번 제목도 함께 [2점]</h3>
<div class="key">지루함은 안전한 곳의 사치이고, 성찰과 성장의 기회로 바꿀 수 있다 → <b>① Boredom: An Opportunity in Disguise</b>(지루함: 변장한 기회). ④(지루함의 해로운 영향)는 첫 문장만 본 오답이고, ②·③은 danger·safety 단어만 빌렸습니다.</div>
<div class="tip"><b>장문 어휘 공략법</b> 글이 '문제 → 전환(rather, but)' 구조이면, 전환 뒤의 밑줄은 <b>긍정적 방향</b>이어야 합니다. 전환 뒤에 부정적 낱말(removing)이 있으면 의심하세요.</div>'''

S['31'] = '<h2>31번 · 빈칸 추론(단어) [2점]</h2>\n' + img(31) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>현상</b> 80년을 사는 사람의 행동 대부분은 수십 년 전 정해진 '설정'으로 돌아가며 거의 점검되지 않는다 → <b>재해석</b> 이는 절망적인 생각이 아니라 공학의 승리다 → 모든 발걸음·포크 쥐기·말을 의식적으로 결정하면 침대에서 나오지도 못한다(의식은 너무 느리고 비싸다) → <b>빈칸 문장</b> ______이 바로 선장(의식)이 실제로 필요한 몇몇 문제에만 갑판에 나오게 해 준다 → 기본 설정은 결함이 아니라 핵심 기능이다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">If you had to <b>consciously decide</b> every footstep … you would never make it out of bed … <b>The default</b> is not a flaw … It is arguably the central feature</span><br>의식적 결정 없이 설정대로 돌아가는 것 = <b>② automation(자동화)</b>. 빈칸 뒤 The default가 같은 대상을 다시 가리킵니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① reflection <span class="x">— 성찰은 '의식적으로 점검하는 것'이라 정답과 반대입니다(rarely inspected).</span></li>
<li class="ans">② automation <span class="o">— 정답.</span> settings laid down, default, not consciously decide</li>
<li>③ prediction <span class="x">— 예측에 관한 내용은 없습니다.</span></li>
<li>④ manipulation <span class="x">— 조종은 글과 무관합니다.</span></li>
<li>⑤ calculation <span class="x">— 계산은 오히려 의식이 하는 느리고 비싼 일입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">any creature that tried <b>would be outcompeted by</b> a creature that didn’t</span><br>가정법 문맥의 would: 모든 걸 의식으로 처리하려는 생물은 그러지 않는 생물에게 경쟁에서 질 것이다. didn’t 뒤에는 try가 생략되었습니다.</div>
<div class="tip"><b>빈칸 공략법</b> 빈칸 뒤 문장이 <b>The default, This feature</b>처럼 빈칸을 다시 가리키면, 그 말과 같은 뜻의 단어를 고르세요.</div>'''

S['32'] = '<h2>32번 · 빈칸 추론(구) [3점]</h2>\n' + img(32) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주장</b> 대중문화는 사람들을 전통에 묶는 문화적 유대를 약화시켜 가족·학교 같은 매개 제도의 역할을 줄인다 → <b>예</b> 법원은 공동체 생활에 중요한 전통적 제도인데, 사람들이 SNS로 재판에 압력을 가하는 것이 대중화되어 습관이 되면 해롭다 → 정의는 광장(오늘날의 SNS)에서 이뤄져선 안 된다 → <b>빈칸 문장(결론)</b> 민주적 법치 국가에서 재판하고 정의를 세울 곳은 법원이며, 그 방식은 ______해야 한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">when people turn to social networks to <b>put pressure on judicial decisions</b> … this practice … is harmful. Justice must not be done in the public square</span><br>SNS의 압력이 해롭다 → 법원은 그런 압력에 <b>① 영향받지 않는(immune to popular pressure)</b> 방식으로 재판해야 합니다.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li class="ans">① immune to popular pressure <span class="o">— 정답.</span> put pressure on judicial decisions의 반대</li>
<li>② supportive for the minority <span class="x">— 소수자 보호는 글에 없습니다.</span></li>
<li>③ responsive to social change <span class="x">— 사회 변화에 '반응하라'는 것은 SNS 압력을 받아들이라는 쪽이라 반대입니다.</span></li>
<li>④ open to political negotiation <span class="x">— politicized processes를 비판했으니 정치적 협상은 반대입니다.</span></li>
<li>⑤ aligned with public expectations <span class="x">— 대중의 기대에 맞추는 것 = 광장의 정의라 반대입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">this practice is popularized and becomes a habitual form of culture, <b>which</b> is harmful</span><br>콤마 뒤 which가 앞 절 전체(그 관행이 대중화되어 습관이 되는 것)를 받습니다.</div>
<div class="tip"><b>빈칸 공략법</b> 글이 무언가를 '해롭다'고 비판했다면, 결론 빈칸은 그 원인(popular pressure)에서 <b>벗어난 상태</b>입니다. 비판 대상과 같은 방향의 선택지(③·④·⑤)를 지우세요.</div>'''

S['33'] = '<h2>33번 · 빈칸 추론(구) [2점]</h2>\n' + img(33) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>주제</b> 인간 발달은 고정된 단계가 아니라 계속되는 유연한 과정 → 핵심 개념은 <b>가소성</b>(삶의 경험·환경·생물학적 변화에 따라 변화·적응·재조직하는 능력) → 개인은 수동적 수용자가 아니라 평생 성장하는 능동적 주체 → <b>대조</b> 예전에는 발달이 아동기에만 일어나고 성인기는 안정, 노년은 쇠퇴로 보았다 → 가소성은 발달이 전 생애에 걸쳐 이어진다고 강조한다 → <b>빈칸 문장</b> 변화의 정도는 다를 수 있지만 모든 시기는 ______.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">Plasticity refers to the human capacity to <b>change, adapt, and reorganize</b> … development <b>continues across the entire lifespan</b>.</span><br>Although(정도는 달라도) 뒤에는 '그래도 모든 시기에 변화가 가능하다'가 옵니다 → <b>② 적응과 변화의 여지를 허용한다</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① is independent of the previous change <span class="x">— 이전 변화와의 독립성은 다루지 않습니다.</span></li>
<li class="ans">② allows room for adaptation and transformation <span class="o">— 정답.</span> change, adapt, reorganize ↔ adaptation and transformation</li>
<li>③ leads to less variation in human development <span class="x">— 변화가 '줄어든다'는 것은 반대입니다.</span></li>
<li>④ requires stability for meaningful growth to occur <span class="x">— 안정은 예전 관점(adulthood seen as a period of stability)의 단어입니다.</span></li>
<li>⑤ has its own limit in adjusting to new experiences <span class="x">— Although절의 '정도 차이'를 '한계'로 비튼 함정입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">individuals are <b>not merely</b> passive recipients of development <b>but</b> active agents capable of growth</span><br>not merely A but B: 'A일 뿐만 아니라 B'. 수동 ↔ 능동 대비가 가소성의 핵심입니다.</div>
<div class="tip"><b>빈칸 공략법</b> <b>Although</b> + 양보절(정도는 다르다) 뒤의 빈칸은 양보절과 반대 방향(그래도 모두 가능하다)입니다. 양보절 내용을 그대로 이어 간 선택지(⑤)를 조심하세요.</div>'''

S['34'] = '<h2>34번 · 빈칸 추론(구) [3점]</h2>\n' + img(34) + '''<h3>① 빈칸 문장의 역할</h3>
<p><b>현상</b> 소셜 미디어로 '바이럴'이 일상어가 되었고, 세계 금융은 모든 은행·가계를 연결해 지구 반대편의 실수에도 취약하게 만들었다 → <b>대조</b> 예전에는 기관들이 분리되어 외부 오류로부터 보호됐지만 이제는 아니다 → 디지털화와 자율적으로 소통하는 스마트 시스템이 무한한 고장 가능성을 낳는다 → 이 <b>상호 의존</b>이 복잡한 실패의 온상이다 → <b>빈칸 문장(결론)</b> 정보 기술이 새 취약성을 만드는 이유는 ______.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">making us vulnerable to human error taking place <b>on the other side of the world</b> … <b>This interdependence</b> is a breeding ground for complex failure.</span><br>연결되어 있어서 한곳의 작은 실수가 곧바로 퍼진다 → <b>④ 상호 연결성이 작은 실패의 영향을 즉시 퍼뜨린다</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① complex issues involving smart systems are oversimplified <span class="x">— 문제를 지나치게 단순화한다는 내용은 없습니다.</span></li>
<li>② vast amounts of online information destroy social hierarchy <span class="x">— 사회 계층은 등장하지 않습니다.</span></li>
<li>③ digitization widens the information gap between institutions <span class="x">— 기관 간 '격차'가 아니라 '연결'이 문제입니다.</span></li>
<li class="ans">④ interconnectedness instantly spreads the impact of small failure <span class="o">— 정답.</span> links every bank, interdependence, bump up against each other</li>
<li>⑤ digital networks fall like dominoes due to increasing computing costs <span class="x">— 글은 컴퓨팅 비용이 '줄었다(decreased)'고 했습니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">when “things that used to be kept separate bump up against each other, it becomes far more difficult to predict what’s going to happen next.”</span><br>used to be kept separate(예전엔 분리되어 있던) ↔ bump up against each other(서로 부딪힌다): 분리 → 연결의 변화가 정답의 핵심입니다.</div>
<div class="tip"><b>빈칸 공략법</b> 글에서 반복되는 개념어(<b>links, interdependence, bump up against</b>)를 한 단어로 묶으면 정답의 주어(interconnectedness)가 나옵니다. 숫자·방향을 뒤집은 선택지(⑤ increasing computing costs)는 본문과 대조해 지우세요.</div>'''

S['36'] = '<h2>36번 · 글의 순서 [2점]</h2>\n' + img(36) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l"><b>This technique</b> is effective</td><td class="l">구체적인 기법 이름 → (B)의 usability testing</td></tr>
<tr><td>(B)</td><td class="l">An incredibly effective <b>way</b> is with usability testing</td><td class="l">'방법'을 묻는 질문 → (C) 끝 So how can designers …?</td></tr>
<tr><td>(C)</td><td class="l">We’re much too close to what we build</td><td class="l">'우리는 사용자가 아니다' → 주어진 글</td></tr></table>
<h3>② 정답 흐름: (C) - (B) - (A) ⑤</h3>
<div class="key">주어진 글: 디자이너는 사용자가 아니다 → (C) 만든 것에 너무 가까워 객관적으로 볼 수 없다, 최고의 인터페이스는 실제 사용자 관찰로 만들어진다, <b>그렇다면 어떻게?</b> → (B) 매우 효과적인 방법은 사용성 테스트 → (A) 이 기법으로 실제 사용자 손에서의 성능을 이해하고 수정에 반영한다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>④ (C)-(A)-(B) <span class="x">— (A)의 This technique가 가리킬 기법이 (C)에는 없습니다.</span></li>
<li>②·③ (B) 먼저 <span class="x">— (B)는 '방법'을 묻는 질문에 대한 답인데, 주어진 글에는 질문이 없습니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> 단락이 <b>질문(So how can …?)</b>으로 끝나면 다음 단락은 그 답(An incredibly effective way is …)으로 시작합니다. 질문 → 답 → This 기법의 효과 순서를 기억하세요.</div>'''

S['37'] = '<h2>37번 · 글의 순서 [3점]</h2>\n' + img(37) + '''<h3>① 단서 정리</h3>
<table><tr><th>단락</th><th>첫머리 단서</th><th>앞에 와야 할 내용</th></tr>
<tr><td>(A)</td><td class="l"><b>This example</b> illustrates how reappraisal …</td><td class="l">예시 전체(이혼 사례와 감정 차이) → (B)+(C)</td></tr>
<tr><td>(B)</td><td class="l"><b>Take, for example</b>, someone who is going through a divorce</td><td class="l">재평가의 일반 진술 → 주어진 글</td></tr>
<tr><td>(C)</td><td class="l">As a result of <b>these different construals</b></td><td class="l">서로 다른 해석 → (B)의 두 가지 해석</td></tr></table>
<h3>② 정답 흐름: (B) - (C) - (A) ③</h3>
<div class="key">주어진 글: 재평가는 감정을 뿌리에서 바꾼다 → (B) 예: 이혼을 '압도적 상실' 또는 '아프지만 긍정적 결과로 이어질 일'로 해석 → (C) 이런 다른 해석에 따라 다른 감정(강한 슬픔 vs 희망·감사)을 느낀다 → (A) 이 예시는 재평가가 감정 반응을 바꾸고, 반복되면 회복 탄력성의 열쇠가 될 수 있음을 보여 준다.</div>
<h3>③ 오답 점검</h3>
<ul class="ch">
<li>② (B)-(A)-(C) <span class="x">— (A)가 예시를 마무리한 뒤 (C)의 these different construals가 오면 감정 차이 설명이 결론 뒤로 밀립니다.</span></li>
<li>④·⑤ (C) 먼저 <span class="x">— these different construals가 가리킬 해석이 주어진 글에는 없습니다.</span></li>
</ul>
<div class="tip"><b>순서 공략법</b> <b>For example → these + 명사(앞 예시 요약) → This example illustrates(결론)</b>. 예시를 받는 지시어가 두 번 나오면, 더 넓게 묶는 쪽(This example)이 뒤에 옵니다.</div>'''

S['38'] = '<h2>38번 · 문장 삽입 [2점]</h2>\n' + img(38) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en">We can’t utilize the same “one size fits all” rule for everyone because we use water for <b>so many diverse things</b>.</span><br>물을 다양하게 쓰므로 <b>모두에게 같은 기준을 적용할 수 없다</b>. 앞에는 '여러 용도'가 나와야 하고, 뒤에는 '용도별로 기준이 다른 예'가 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 깨끗한 물은 겉보기만의 문제가 아니다 / 뒤: 수질은 기준을 따르는 것. 아직 기준 개념도 나오지 않았습니다.</span></li>
<li>② <span class="x">— 앞: 수질 = 기준 / 뒤: These guidelines는 물속 물질의 양을 알려 준다. These가 benchmarks를 받으므로 끊으면 안 됩니다.</span></li>
<li>③ <span class="x">— 앞: 기준이 물질의 양을 알려 준다 / 뒤: These rules는 어떤 용도로 쓰든 안전하게 한다. 연결이 자연스럽습니다.</span></li>
<li class="ans">④ <span class="o">— 정답.</span> 앞: 마시기·농사·산업용 보일러 등 여러 용도 / 뒤: <b>For instance</b>, 발전기 냉각수는 수돗물만큼 깨끗할 필요가 없다 = 기준이 다른 예</li>
<li>⑤ <span class="x">— 앞: 냉각수 예시 / 뒤: This is why 용도별로 안전 한계를 다르게 정한다. 예시와 결론이 이미 이어집니다.</span></li>
</ul>
<div class="tip"><b>삽입 공략법</b> <b>For instance</b> 문장이 '무엇의 예'인지 확인하세요. 앞 문장이 그 예의 일반 진술이 아니면, 그 사이가 빈자리입니다.</div>'''

S['39'] = '<h2>39번 · 문장 삽입 [3점]</h2>\n' + img(39) + '''<h3>① 주어진 문장 먼저 해부하기</h3>
<div class="key"><span class="en"><b>Yet</b> rather than simply take <b>such sources</b> at face value, they read them “against the grain”.</span><br>Yet(그러나)과 such sources(그런 자료)가 핵심입니다. 앞에는 사회사가들이 쓰는 '자료'가 구체적으로 나와야 하고, 뒤에는 '결을 거슬러 읽는' 구체적인 예가 와야 합니다.</div>
<h3>② 위치별 점검</h3>
<ul class="ch">
<li>① <span class="x">— 앞: 사회사는 평범한 사람을 강조한다 / 뒤: Yet 비엘리트는 교육을 받지 못해 기록이 적다. Yet가 겹치고, such sources가 가리킬 자료가 없습니다.</span></li>
<li>② <span class="x">— 앞: 기록이 적다 / 뒤: Even when they did produce documentation. 기록 부족 설명이 이어지는 자리입니다.</span></li>
<li>③ <span class="x">— 앞: 기록이 보존되지 않았다 / 뒤: Because of such biases, 창의적이어야 한다. 원인 → 결과가 이어집니다.</span></li>
<li>④ <span class="x">— 앞: 창의적이어야 한다 / 뒤: 정부 관리·고용주 등 엘리트의 문헌을 분석한다. 아직 such sources가 나오기 전입니다.</span></li>
<li class="ans">⑤ <span class="o">— 정답.</span> 앞: 엘리트가 만든 문헌(such sources)을 분석한다 / 뒤: <b>So, for example</b>, 노예주의 법률 문서에서 침묵·소문을 살핀다 = 결을 거슬러 읽기</li>
</ul>
<div class="tip"><b>삽입 공략법</b> 주어진 문장의 <b>such + 명사</b>가 가리킬 대상이 바로 앞 문장에 처음 등장하는 자리를 찾으세요. 뒤 문장의 So, for example이 주어진 문장의 방법(against the grain)을 구체화합니다.</div>'''

S['40'] = '<h2>40번 · 요약문 완성 [3점]</h2>\n' + img(40) + '''<h3>① 요약문 구조</h3>
<p>A dolphin’s auditory cortex processes the different aspects of echolocation signals <b>(A)</b> in its distinct areas, thereby <b>(B)</b> the reduction of the cognitive load and the rapid responses to changes in its environment.<br>→ 돌고래의 청각 피질은 반향 정위 신호의 여러 측면을 각각의 영역에서 (A) 처리해, 인지 부담 감소와 환경 변화에 대한 빠른 반응을 (B)한다.</p>
<h3>② 정답 근거</h3>
<div class="key"><span class="en">This specialization allows the dolphin’s brain to process echo information <b>in parallel, rather than sequentially</b>. … This parallel processing <b>reduces the cognitive load</b> …, <b>allowing</b> dolphins to react quickly</span><br>(A) 병렬로 = <b>simultaneously</b>. (B) 인지 부담 감소와 빠른 반응을 가능하게 한다 = <b>enabling</b>. 정답은 <b>④ simultaneously …… enabling</b>.</div>
<h3>③ 선택지 전부 분석</h3>
<ul class="ch">
<li>① serially …… disrupting <span class="x">— serially(순차적으로)는 rather than sequentially로 부정된 방식이고, (B)도 반대입니다.</span></li>
<li>② independently …… preventing <span class="x">— (A)는 그럴듯하지만 (B) preventing(막는다)은 반대입니다.</span></li>
<li>③ randomly …… facilitating <span class="x">— (B)는 맞지만, 영역별로 '무작위로' 처리한다는 말은 없습니다.</span></li>
<li class="ans">④ simultaneously …… enabling <span class="o">— 정답.</span> in parallel ↔ simultaneously, allowing ↔ enabling</li>
<li>⑤ sequentially …… allowing <span class="x">— (B)는 맞지만 sequentially는 글이 부정한 방식입니다.</span></li>
</ul>
<h3>④ 핵심 구문</h3>
<div class="key"><span class="en">Imagine a factory assembly line where different workers are responsible for different tasks.</span><br>조립 라인 비유: 여러 일꾼이 각자 다른 일을 '동시에' 한다 → 병렬 처리. 비유가 (A)의 의미를 확인해 줍니다.</div>
<div class="tip"><b>요약문 공략법</b> <b>A, rather than B</b>가 나오면 A는 정답, B는 함정입니다. (A)에 sequentially·serially가 들어간 선택지는 바로 지우세요.</div>'''

json.dump(S, open('secs_10g2.json', 'w'), ensure_ascii=False)
print(len(S))
