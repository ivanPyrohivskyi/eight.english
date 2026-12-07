# Генерує tests.js (4 тести за Grammar reference and practice, Units 1–7).
# fill: перша опція в списку — правильна, порядок перемішується детерміновано.
# pick: слова в [дужках] — правильні (кожне слово позначається окремо).
import json, random, re
R = random.Random(8)
U = {1:'Unit 1. Present simple and continuous (p. 146–147)',2:'Unit 2. Past simple (p. 147–148)',3:'Unit 3. Comparatives and superlatives (p. 148–149)',
     4:'Unit 4. Past continuous (p. 149–150)',5:'Unit 5. Past simple and continuous (p. 150–151)',6:'Unit 6. some / any, much / many, a lot of, a few / a little (p. 151–152)',
     7:'Unit 7. have to and must, should (p. 153)'}
def P(*u): return 'Grammar reference and practice — '+'; '.join(U[x] for x in u)
def single(lv,u,text,opts,expl): return dict(level=lv,type='single',par=P(*u),text=text,options=opts,answer=0,expl=expl)
def fill(lv,u,text,items,expl):
    its=[]
    for t,*o in items:
        a=o[0]; o=o[:]; R.shuffle(o); its.append(dict(t=t,opts=o,a=a))
    return dict(level=lv,type='fill',par=P(*u),text=text,items=its,expl=expl)
def pick(lv,u,text,sent,expl):
    toks=sent.split(' '); ans=[i for i,w in enumerate(toks) if '[' in w]
    return dict(level=lv,type='pick',par=P(*u),text=text,sentence=re.sub(r'[\[\]]','',sent),answer=ans,expl=expl)
def tf(lv,u,text,items,expl): return dict(level=lv,type='tf',par=P(*u),text=text,items=[dict(t=t,a=a) for t,a in items],expl=expl)
def match(lv,u,text,items,extra,expl): return dict(level=lv,type='match',par=P(*u),text=text,items=[dict(t=t,a=a) for t,a in items],extra=extra,expl=expl)
def order(lv,u,text,items,expl): return dict(level=lv,type='order',par=P(*u),text=text,items=items,expl=expl)
CH='Choose the correct form. (Оберіть правильну форму.)'
T={}
# ───────────────────────── TEST 1: Units 1–3
T['t1']=dict(id='t1',title='Test 1 (Units 1–3)',questions=[
single(1,[1],'Angelo never … sandwiches for lunch.',['chooses','choose','is choosing','choosing'],
 'Present simple: he / she / it + <b>-s</b> (never — звичка): Angelo never <b>chooses</b>…'),
single(1,[1],'What … at the moment? (you / do)',['are you doing','do you do','you are doing','you doing'],
 'at the moment → present continuous. Питання: <b>Are you doing</b>… → What are you doing?'),
single(1,[2],'Past simple of <b>buy</b>:',['bought','buyed','brought','buys'],
 'buy → <b>bought</b> (неправильне дієслово). brought — це минулий час від bring.'),
single(1,[3],'Comparative of <b>big</b>:',['bigger','biger','more big','the biggest'],
 'Односкладовий прикметник на голосну + приголосну — подвоюємо: big → <b>bigger</b> → the biggest.'),
fill(2,[1],'Present simple. '+CH,[
 ('… volleyball or basketball? (you / prefer)','Do you prefer','Are you preferring','You prefer'),
 ('We … our cousins very often. (not see)','don’t see','doesn’t see','aren’t seeing'),
 ('Where … after school? (he / go)','does he go','do he go','is he go'),
 ('Sara … football, but she watches it on TV. (not play)','doesn’t play','don’t play','isn’t play'),
 ('… the time? (he / know)','Does he know','Is he knowing','Do he know')],
 'Питання: Do / Does + інфінітив. Заперечення: don’t / doesn’t + інфінітив (he / she / it — does, doesn’t). know, prefer — дієслова стану, без -ing.'),
fill(2,[1],'Present simple or present continuous? '+CH,[
 ('I … to the beach with friends next weekend. (cycle)','’m cycling','cycle','cycles'),
 ('My brother … sport on TV this week because of his exams. (not watch)','isn’t watching','doesn’t watch','not watching'),
 ('We … a nature film right now. (watch)','’re watching','watch','watches'),
 ('I … they can win. (believe)','believe','’m believing','believes'),
 ('He … to school with a friend every day. (walk)','walks','is walking','walk')],
 'Continuous — зараз (right now), тимчасово (this week), плани (next weekend). Simple — регулярно (every day). believe — дієслово стану: тільки simple.'),
fill(2,[2],'Past simple. '+CH,[
 ('… late again? (she / be)','Was she','Were she','Did she be'),
 ('I … Andrea’s new dress. (not like)','didn’t like','didn’t liked','not liked'),
 ('We … really well last night. (sleep)','slept','sleeped','sleep'),
 ('… my bag? (you / find)','Did you find','Did you found','You found'),
 ('He … his new trainers. (wear)','wore','weared','wear'),
 ('They … about Bill Haley and the Comets. (not know)','didn’t know','didn’t knew','knew not')],
 'be → was / were. Після did / didn’t — інфінітив (find, like, know). Неправильні: sleep → slept, wear → wore.'),
fill(2,[3],'Comparatives. '+CH,[
 ('My home internet is … the school’s. (slow)','slower than','more slow than','slowest'),
 ('Exams these days are … they were in the past. (hard)','harder than','more hard than','hardest than'),
 ('Today will be … yesterday. (windy)','windier than','more windy than','windyer than'),
 ('Most teenagers prefer casual clothes. They’re … . (fashionable)','more fashionable','fashionabler','most fashionable'),
 ('Katy isn’t … you. (funny)','as funny as','as funnier as','as funny than')],
 'Короткі: + -er (slower, harder), -y → -ier (windier). Довгі: more fashionable. not as + звичайна форма + as.'),
fill(3,[3],'Superlatives. '+CH,[
 ('My brother’s … student in his class. (good)','the best','the goodest','the better'),
 ('… but he is … at sport. (bad)','the worst','the baddest','the worse'),
 ('The beach road is … for cycling. (safe)','the safest','the most safe','the safer'),
 ('This is a competition to find … people. (creative)','the most creative','the creativest','most creative'),
 ('Simon really is … person I’ve ever met. (untidy)','the untidiest','the untidyest','the most untidiest'),
 ('My bag is always … . (light)','the lightest','the most light','lightest')],
 'the + -est (safest, lightest), -y → -iest (untidiest), довгі — the most creative. good → the best, bad → the worst.'),
fill(3,[3],'Complete the second sentence with <b>not as … as</b>. (Закінчіть друге речення так, щоб зміст не змінився.)',[
 ('Football is more tiring than yoga. → Yoga … football.','isn’t as tiring as','is as tiring as','isn’t as more tiring as'),
 ('Electric cars are cleaner than petrol cars. → Petrol cars … electric cars.','aren’t as clean as','aren’t as cleaner as','are as clean as'),
 ('Salads are healthier than burgers. → Burgers … salads.','aren’t as healthy as','aren’t healthier as','are as healthy as'),
 ('My laptop is faster than yours. → Your laptop … mine.','isn’t as fast as','isn’t as faster as','is as fast as')],
 'Якщо А «більш …», ніж Б, то Б <b>isn’t / aren’t as + прикметник + as</b> А. Прикметник у звичайній формі: as tiring as, as clean as.'),
pick(3,[2],'Tap ALL the verbs in the <b>past simple</b>. (Позначте всі дієслова в past simple.)',
 'Yesterday I [went] to the cinema with my sister. We [watched] a funny film and [ate] popcorn. Now we are at home and we are talking about it.',
 'Past simple: <b>went</b> (go), <b>watched</b> (watch), <b>ate</b> (eat). «are talking» — present continuous.'),
fill(3,[2],'Read the conversation and choose the correct words. (Прочитайте розмову й заповніть пропуски.)<br><i>Lara: I <b>(1)</b> … One Direction at a concert last Saturday!<br>Kay: No! Really? Where?<br>Lara: In Glasgow.<br>Kay: How <b>(2)</b> … it?<br>Lara: Amazing!<br>Kay: <b>(3)</b> … by train or by bus?<br>Lara: Neither. I <b>(4)</b> … by car. The driver <b>(5)</b> … us right to the door.<br>Kay: That’s amazing. So, what <b>(6)</b> …?<br>Lara: Jeans and a top and my new necklace.<br>Kay: How much <b>(7)</b> …?<br>Lara: I <b>(8)</b> … for it. I <b>(9)</b> … it in a competition!</i>',[
 ('(1)','saw','seed','see'),('(2)','was','were','did'),('(3)','Did you go','Did you went','Were you go'),('(4)','went','goed','go'),('(5)','drove','drived','drive'),
 ('(6)','did you wear','did you wore','you wore'),('(7)','did your ticket cost','did your ticket costed','your ticket cost'),('(8)','didn’t pay','didn’t paid','not paid'),('(9)','won','winned','win')],
 'see → saw, go → went, drive → drove, win → won. How was it? (it — was). Питання й заперечення — did / didn’t + інфінітив: Did you go…? What did you wear? How much did your ticket cost? I didn’t pay.'),
])
# ───────────────────────── TEST 2: Units 4–5
T['t2']=dict(id='t2',title='Test 2 (Units 4–5)',questions=[
single(1,[4],'I … about my holiday last night. (dream)',['was dreaming','were dreaming','am dreaming','was dream'],
 'Past continuous: I / he / she / it + <b>was</b> + -ing.'),
single(1,[4],'You … television. (not watch)',['weren’t watching','wasn’t watching','didn’t watching','not watching'],
 'you / we / they → <b>were</b>; заперечення — weren’t + -ing.'),
single(1,[4],'… to your brother at lunchtime? (you / talk)',['Were you talking','Was you talking','Did you talking','You were talking'],
 'Питання: <b>Were you</b> + -ing?'),
single(1,[5],'When Jules lost his key, we all … to look for it.',['helped','were helping','was helping','help'],
 'Дії одна за одною (lost → helped) — обидві в past simple.'),
fill(2,[4],'Past continuous. '+CH,[
 ('How many hours … tennis? (you / play)','were you playing','was you playing','did you playing'),
 ('Belinda … her homework. (not do)','wasn’t doing','weren’t doing','didn’t doing'),
 ('The students … quietly in the computer room. (chat)','were chatting','was chatting','chatting'),
 ('Charlie … at the cars. (not look)','wasn’t looking','weren’t looking','didn’t looking'),
 ('… the wrong kind of paint? (we / use)','Were we using','Was we using','Did we using')],
 'was / were + дієслово з -ing. I / he / she / it — was, you / we / they — were. Заперечення: wasn’t / weren’t. Питання: Was…? Were…?'),
fill(2,[5],'Past simple or past continuous? '+CH,[
 ('I … the TV when the phone rang.','was watching','watched'),
 ('I got to the airport and … for my friend.','waited','was waiting'),
 ('I … a film, and then I went to sleep.','watched','was watching'),
 ('We chatted while we … for the bus.','were waiting','waited'),
 ('I … to Ben two days ago.','talked','was talking'),
 ('They … to each other when I saw them.','were talking','talked')],
 'Дія в процесі (when…, while…) — past continuous. Завершена дія, дії одна за одною, точний час у минулому (two days ago) — past simple.'),
pick(2,[4],'Tap ALL the words of the verbs in the <b>past continuous</b>. (Позначте всі дієслова в past continuous — обидва слова.)',
 'I [was] [chatting] with some friends when I saw you on the bus. The singer threw his guitar because the fans [were] [annoying] him.',
 'Past continuous: <b>was chatting</b>, <b>were annoying</b>. saw, threw — past simple.'),
tf(2,[5],'Is the sentence correct? (Так = правильне, Ні = є помилка)',[
 ('I was walking home when I saw an accident.',True),('They was playing football at 5 o’clock.',False),('She was cooking when the phone rang.',True),
 ('What did you doing at 8 p.m.?',False),('He didn’t see me because he was reading.',True)],
 'Помилки: They <b>were</b> playing; What <b>were you doing</b> (або What did you do). Інші речення правильні.'),
fill(3,[5],'Choose the correct form of the verbs. (Оберіть правильну форму.)',[
 ('I didn’t hear Elinor because I … headphones.','was wearing','wore'),
 ('My grandad … some gold coins when he was working in his garden.','found','was finding'),
 ('I … my arm when I was learning to ski.','broke','was breaking'),
 ('My mum … home from work when she got my text.','was driving','drove'),
 ('I was chatting to a friend when the train … into a tunnel.','went','was going'),
 ('Tomas emailed me twice while I … my bike.','was mending','mended')],
 'Довга дія-фон — past continuous (was wearing, was driving, was mending). Коротка дія, яка її перервала, — past simple (found, broke, went).'),
fill(3,[5],'Make sentences. '+CH,[
 ('Luke walked into the door because he … ahead.','wasn’t looking','didn’t looking','wasn’t look'),
 ('My sister … into a traffic light when she was riding her scooter.','crashed','was crashing','crash'),
 ('I visited my friends. Afterwards, I … the bus home.','took','was taking','taked'),
 ('I … hungry, so I didn’t have anything to eat.','wasn’t','weren’t','didn’t'),
 ('… it snowing when you left home?','Was','Were','Did')],
 'wasn’t looking — дія в процесі; crashed — коротка подія; afterwards (потім) — дії одна за одною, past simple; I wasn’t hungry (be → was); Was it snowing…?'),
order(3,[4],'Put the words in order to make a question. (Розставте слова в правильному порядку.)',['What','were','you','doing','at 8.30','yesterday evening?'],
 'Питання в past continuous: (What) + was / were + підмет + -ing: <b>What were you doing at 8.30 yesterday evening?</b>'),
fill(3,[5],'Read the story and choose the correct words. (Прочитайте історію й заповніть пропуски.)<br><i>Marcus Jones was very lucky last weekend. He was cycling home. It <b>(1)</b> … and the road was icy. Suddenly his bike <b>(2)</b> … and he <b>(3)</b> … off onto the pavement. He <b>(4)</b> … up his bike when he <b>(5)</b> … something in the sky. It <b>(6)</b> … towards him very fast. He <b>(7)</b> … back onto the pavement and the object <b>(8)</b> … the road. It was a piece of a meteorite! “I was glad I <b>(9)</b> … there!” he <b>(10)</b> … journalists later.</i>',[
 ('(1)','was snowing','snowed','were snowing'),('(2)','slipped','was slipping','sliped'),('(3)','fell','was falling','falled'),('(4)','was picking','picked','were picking'),
 ('(5)','noticed','was noticing','notice'),('(6)','was moving','moved','were moving'),('(7)','jumped','was jumping','jump'),('(8)','hit','was hitting','hitted'),
 ('(9)','wasn’t standing','didn’t stand','weren’t standing'),('(10)','told','was telling','telled')],
 'Фон / дія в процесі: was snowing, was picking up, was moving, wasn’t standing. Короткі події одна за одною: slipped, fell, noticed, jumped, hit, told. fall → fell, hit → hit, tell → told.'),
])
# ───────────────────────── TEST 3: Units 6–7
T['t3']=dict(id='t3',title='Test 3 (Units 6–7)',questions=[
single(1,[6],'We bought … petrol at the garage.',['some','any','many','a few'],
 'Ствердне речення — <b>some</b>. petrol незлічуване, тому many / a few не підходять.'),
single(1,[6],'Are there … good clubs near here?',['any','some','much','a little'],
 'Питання — <b>any</b>. clubs злічувані (множина), тому much / a little не підходять.'),
single(1,[7],'You … be 18 to see that film. (It’s a rule.)',['must','mustn’t','don’t have to','should to'],
 'Правило, необхідність — <b>must</b> / have to. Після must немає to.'),
single(1,[7],'It’s a good idea. I … buy a present for my mum.',['should','mustn’t','should to','shoulds'],
 'Порада, «гарна ідея» — <b>should</b>. should має одну форму, без to і без -s.'),
fill(2,[6],'<b>some</b> or <b>any</b>? '+CH,[
 ('Don’t make … noise near the exam room.','any','some'),('My brother had … problems with his phone.','some','any'),
 ('Did you have … help when you made that cake?','any','some'),('There isn’t … rubbish in the bin.','any','some'),
 ('There’s … fruit in the cupboard if you want it.','some','any'),('Were there … children at the party?','any','some')],
 'some — у стверджувальних реченнях; any — у запереченнях (Don’t…, isn’t) і питаннях.'),
fill(2,[6],CH,[
 ('I didn’t play … matches last season.','many','much'),('I haven’t got … paper, so I need to buy some.','much','a little'),
 ('We had … problems with the password.','a few','a little'),('I’ve got … cousins in Germany.','a lot of','much'),
 ('How … students are there at your school?','many','much'),('There’s … space left for your name.','a little','a few')],
 'Злічувані (matches, problems, cousins, students) — many / a few. Незлічувані (paper, space) — much / a little. a lot of — з будь-якими, у ствердженнях.'),
fill(2,[7],'<b>have to</b> or <b>must</b>? '+CH,[
 ('She … be home by 10 p.m.','has to','have to','must to'),
 ('He … do any homework today. It isn’t necessary.','doesn’t have to','don’t have to','mustn’t to'),
 ('Last year we … wear a uniform.','had to','must','have to'),
 ('They … clean the car. It was clean.','didn’t have to','mustn’t','don’t have to'),
 ('I … sleep in class. It isn’t allowed!','mustn’t','don’t have to','haven’t to')],
 'he / she — has to, doesn’t have to. Минуле — had to / didn’t have to (must у минулому немає). mustn’t — заборонено; don’t have to — не обов’язково.'),
match(2,[7],'Match each sentence to its meaning. (Доберіть значення.)',[
 ('You mustn’t go.','You aren’t allowed to go.'),('You don’t have to go.','It isn’t necessary for you to go.'),
 ('You should go.','It’s a good idea to go.'),('You shouldn’t go.','It isn’t a good idea to go.')],['It was necessary for you to go.'],
 'mustn’t — заборонено; don’t have to — не обов’язково; should — варто; shouldn’t — не варто.'),
fill(3,[6],'<b>much</b>, <b>many</b>, <b>a few</b> or <b>a little</b>? '+CH,[
 ('There isn’t … traffic at this time in the morning.','much','many','a few'),('It only takes … minutes to get to the centre.','a few','a little','much'),
 ('I only have … money with me.','a little','a few','many'),('We’ve got … exercises for homework.','a few','a little','much'),
 ('They won’t take … time.','much','many','a few'),('Were there … cars on the road this morning?','many','much','a little')],
 'Незлічувані (traffic, money, time) — much / a little. Злічувані (minutes, exercises, cars) — many / a few.'),
fill(3,[7],'Choose the option that keeps the same meaning. (Оберіть варіант з тим самим змістом.)',[
 ('We’re not allowed to text our friends in lessons. → We … text our friends in lessons.','mustn’t','don’t have to','shouldn’t to'),
 ('It’s a good idea to read your work again. → You … read your work again.','should','must to','have'),
 ('My brother can wear any clothes to school. → He … wear a school uniform.','doesn’t have to','mustn’t','shouldn’t'),
 ('It wasn’t necessary to book seats for the concert. → We … book seats.','didn’t have to','mustn’t','don’t have to'),
 ('Seat belts are compulsory for drivers. → Drivers … wear seat belts.','have to','should to','don’t have to')],
 'not allowed → mustn’t; a good idea → should; not necessary → doesn’t / didn’t have to; compulsory → have to / must.'),
pick(3,[6],'Tap ALL the <b>uncountable</b> nouns. (Позначте всі незлічувані іменники.)',
 'For the cake we need some [milk], three eggs, a little [sugar], a few apples and some [flour].',
 'Незлічувані: <b>milk, sugar, flour</b> (з ними — some, a little, much). Злічувані: eggs, apples (three, a few, many).'),
fill(3,[7],'Read the notice and choose the correct words. (Прочитайте оголошення й заповніть пропуски.)<br><i>WELCOME! PLEASE READ THIS NOTICE CAREFULLY.<br>There are eight different activities to choose from. You <b>(1)</b> … look at the list of activities for the week and decide which ones you want to do. You <b>(2)</b> … talk to your friends before you sign up if you want to do the same things. You <b>(3)</b> … try at least three different activities in the week, but you <b>(4)</b> … try everything. You <b>(5)</b> … miss the safety lesson before each new activity. You <b>(6)</b> … ask a teacher if you aren’t sure what to do.</i>',[
 ('(1)','should','mustn’t'),('(2)','should','mustn’t'),('(3)','must','shouldn’t'),('(4)','don’t have to','must'),('(5)','mustn’t','don’t have to'),('(6)','should','mustn’t')],
 '(1), (2), (6) — порада: should. (3) — правило: must try at least three. (4) — не обов’язково: don’t have to try everything. (5) — заборонено пропускати урок безпеки: mustn’t.'),
])
# ───────────────────────── TEST 4: Units 1–7 (review)
T['t4']=dict(id='t4',title='Test 4 (Units 1–7, review)',questions=[
single(1,[1],'My sister … to the sports club very often.',['doesn’t go','don’t go','isn’t go','not goes'],
 'Заперечення в present simple: he / she / it + <b>doesn’t</b> + інфінітив.'),
single(1,[2],'Did your sister … the concert?',['enjoy','enjoyed','enjoys','enjoying'],
 'Після did — інфінітив: Did your sister <b>enjoy</b>…?'),
single(1,[3],'This laptop is … in the shop.',['the fastest','the faster','fastest','the most fast'],
 'Найвищий ступінь: <b>the</b> + -est → the fastest.'),
single(1,[6],'I’d like … sugar in my coffee, please.',['a little','a few','many','any'],
 'sugar незлічуване → <b>a little</b>.'),
fill(2,[1],'Present simple or present continuous? '+CH,[
 ('Our team … really well this season.','is playing','plays'),('Mike … the answer to your question.','knows','is knowing'),
 ('What … ?','does this word mean','is this word meaning'),('I … my dad in his office this week.','’m helping','help'),
 ('The weather … very cold here.','doesn’t get','isn’t getting')],
 'this season / this week — тимчасово → continuous. Факти й дієслова стану (know, mean) → simple.'),
fill(2,[2,4,5],CH,[
 ('I was chatting with friends when I … you on the bus.','saw','was seeing'),('Amy showed me her new bag and then I … home.','went','was going'),
 ('It … at that time, so we went out.','wasn’t raining','didn’t raining'),('I finished my drink and … the glass.','washed','was washing'),
 ('Were the boys … us?','watching','watch')],
 'Коротка дія, що перервала іншу, і дії одна за одною — past simple. Дія в процесі — was / were + -ing.'),
fill(2,[3],CH,[
 ('funny → …','funnier','more funny','funnyer'),('nice → the …','nicest','most nice','nicer'),
 ('interesting → …','more interesting','interestinger','most interesting'),('bad → …','worse','badder','more bad'),
 ('My laptop isn’t … yours.','as fast as','as faster as','so fast than')],
 'funny → funnier (-y → -ier), nice → the nicest, interesting → more interesting, bad → worse → the worst. not as fast as.'),
fill(2,[6,7],CH,[
 ('I took … photos last night.','a lot of','much'),('We haven’t got … photos of our holiday.','many','much'),
 ('I haven’t got … time to help you.','much','many'),('I invited … friends to a barbecue.','a few','a little'),
 ('You … do your homework in front of the TV. It’s a bad idea.','shouldn’t','mustn’t to'),('He … practise the guitar every day.','has to','have to')],
 'photos, friends — злічувані (many, a few); time — незлічуване (much). shouldn’t — не варто. he → has to.'),
tf(3,[1,2,3,4,5,6,7],'Is the sentence correct? (Так = правильне, Ні = є помилка)',[
 ('I’m not understanding this question.',False),('We didn’t eat anything for lunch.',True),('My brother is taller than me.',True),
 ('There isn’t some milk in the fridge.',False),('He don’t have to wear a uniform.',False),('They were playing tennis when it started to rain.',True)],
 'Помилки: I <b>don’t understand</b> (дієслово стану); There isn’t <b>any</b> milk; He <b>doesn’t</b> have to. Інші речення правильні.'),
pick(3,[1],'Tap ALL the words of the verbs in the <b>present continuous</b>. (Позначте дієслова в present continuous.)',
 'This week [I’m] [helping] my dad in his office. He works in a bank. Tomorrow [we’re] [playing] tennis after school.',
 'Present continuous: <b>I’m helping</b>, <b>we’re playing</b> (am / are + -ing). works — present simple.'),
order(3,[2],'Put the words in order to make a question. (Розставте слова в правильному порядку.)',['What','did','you','wear','to the party?'],
 'Питання в past simple: What + <b>did</b> + підмет + інфінітив: <b>What did you wear to the party?</b>'),
fill(3,[2],'Read the text and choose the correct words. (Прочитайте текст і заповніть пропуски.)<br><i>My friend Callum and I <b>(1)</b> … into town yesterday evening. We <b>(2)</b> … to buy some trainers, but there <b>(3)</b> … any good ones. We <b>(4)</b> … a good café, so we <b>(5)</b> … to try it. We <b>(6)</b> … some drinks there, but the food <b>(7)</b> … very expensive, so we <b>(8)</b> … anything. We <b>(9)</b> … a bus home because it <b>(10)</b> … to rain when we came out of the café.</i>',[
 ('(1)','walked','walk','were walk'),('(2)','wanted','want','wanting'),('(3)','weren’t','wasn’t','didn’t'),('(4)','knew','knowed','know'),
 ('(5)','decided','decide','did decide'),('(6)','had','haved','have'),('(7)','was','were','did'),('(8)','didn’t eat','didn’t ate','not ate'),
 ('(9)','caught','catched','catch'),('(10)','started','start','was start')],
 'Регулярні: walked, wanted, decided, started. Неправильні: know → knew, have → had, catch → caught. there weren’t any (good ones — множина), the food was. didn’t + інфінітив: didn’t eat.'),
])
js='// Згенеровано tools/gen_tests.py — 4 тести за Grammar reference and practice (Prepare 8, Units 1–7).\nwindow.TESTS='+json.dumps(T,ensure_ascii=False,indent=0)+';\n'
open('tests.js','w',encoding='utf-8').write(js)
for k,t in T.items(): print(k,len(t['questions']),[q['level'] for q in t['questions']].count(1),[q['level'] for q in t['questions']].count(2),[q['level'] for q in t['questions']].count(3))
