# Long horizontal video (~7 min), one continuous story, no chapters, NO boom at the start (user request).
# Atlantis: where the legend comes from and why it is still searched for.
# Sources (checked): Plato, Timaeus 20d–25d and Critias (c. 360 BC; Critias unfinished) — Solon (visit to Egypt c. 590–580 BC)
# hears from priests of Sais; 9,000 years before; island beyond the Pillars of Heracles, larger than Libya and Asia;
# defeated by ancient Athens; "in a single day and night of misfortune" swallowed by the sea (Timaeus 25c–d);
# Critias describes concentric rings of land and water, Poseidon. World History Encyclopedia "Atlantis"; History.com;
# Penn Museum "Atlantis Lost and Found"; Wikipedia "Atlantis: The Antediluvian World" — Ignatius Donnelly (1882),
# pseudoarchaeology; Minoan (Thera) eruption — Spyridon Marinatos proposed in 1939 that it doomed the Minoans; Akrotiri
# ("Pompeii of the Aegean", excavations from 1967); Thera–Atlantis link is the most popular hypothesis but unproven.
# Most scholars see Atlantis as Plato's invention, a philosophical parable (told as "большинство историков").
BOOM = False
LIVELY = True

def S(bg, *people, z=None, **kw):
    xs = {0: [], 1: [540], 2: [330, 750], 3: [280, 540, 800]}[len(people)]
    zoom = z or (1.3 if len(people) <= 1 else 1.1)
    return dict(bg=bg, cast=[(w, x, p) for (w, p), x in zip(people, xs)], cam=(zoom, 540, 1050 if zoom < 1.6 else 930), **kw)
def P(who, expr="neutral", **pose): return (who, dict(expr=expr, **pose))
PL, SO, PR, AT, DO, MA, U, Sc = "plato", "solon", "priest", "atlantean", "donnelly", "marinatos", "user", "scholar"

L_ = [
 ("Самый знаменитый затонувший город на свете, возможно, придумал один человек.", [S("underwater", z=1.4, hook="АТЛАНТИДУ\nПРИДУМАЛИ?")]),
 ("Его звали Платон.", [S("academy", P(PL, "smug", arm_r=90), z=1.6)]),
 ("Около трёхсот шестидесятого года до нашей эры великий греческий философ пишет два диалога: «Тимей» и «Критий».", [S("academy", P(PL, "talk", talk=True, arm_r=100), sign="~360 ДО Н. Э."), S("academy", P(PL, "neutral"), z=1.7, fx="book", book_text="ТИМЕЙ")]),
 ("В них один из героев рассказывает удивительную историю, которую будто бы слышал ещё его прадед.", [S("athens", P(PL, "talk", talk=True), P(U, "happy"))]),
 ("А началась она с мудреца Солона.", [S("athens", P(SO, "smug", arm_r=90))]),
 ("Солон был знаменитым афинским законодателем. Однажды он отправился в Египет, в древний город Саис.", [S("athens", P(SO, "happy", talk=True, arm_r=120)), S("egypt", P(SO, "neutral"), z=1.4)]),
 ("Там египетские жрецы сказали ему: вы, греки, как дети. Вы не помните собственного прошлого.", [S("egypt", P(PR, "smug", talk=True, arm_l=100), P(SO, "shock"))]),
 ("А потом рассказали о великой войне, которая случилась за девять тысяч лет до этого.", [S("egypt", P(PR, "talk", talk=True, arm_r=110), sign="9000 ЛЕТ НАЗАД")]),
 ("За Геркулесовыми столпами, так греки называли Гибралтарский пролив, лежал огромный остров.", [S("pillars", z=1.2), S("pillars", P(PR, "neutral", arm_r=130), z=1.5)]),
 ("По словам жрецов, он был больше Ливии и Азии, вместе взятых. Так тогда называли известные части Африки и Азии.", [S("city", P(PR, "smug", talk=True), z=1.3)]),
 ("Это и была Атлантида.", [S("city", z=1.2, sign="АТЛАНТИДА")]),
 ("Платон описывает её так подробно, будто сам там бывал.", [S("academy", P(PL, "happy", talk=True, arm_l=120, arm_r=120))]),
 ("Остров принадлежал богу морей Посейдону. В центре стоял холм с храмом, а вокруг него шли кольца из воды и суши.", [S("city", P(AT, "happy", arm_r=130)), S("city", z=1.5, fx="calc", calc_lines=["ВОДА", "СУША", "ВОДА"])]),
 ("Через кольца прорыли каналы, по которым корабли заходили прямо в сердце города.", [S("city", P(AT, "talk", talk=True))]),
 ("Стены были покрыты медью, оловом и загадочным металлом, который Платон называет орихалком.", [S("city", P(AT, "smug", arm_r=110), sign="ОРИХАЛК")]),
 ("Атлантидой правили десять царей, потомков Посейдона. У них был огромный флот и непобедимое войско.", [S("city", P(AT, "smug"), P("atlantean", "angry")), S("city", z=1.4, sign="10 ЦАРЕЙ")]),
 ("Со временем атланты стали гордыми и жадными. Они захотели покорить весь мир.", [S("city", P(AT, "angry", rage=0.6, steam=True, talk=True))]),
 ("Их армия захватила часть Европы и Африки. И остановила её только одна сила — древние Афины.", [S("athens", P(SO, "angry", talk=True, arm_r=150), P(AT, "shock", sweat=True))]),
 ("А потом случилось самое знаменитое.", [S("ocean", P(U, "worried"), z=1.7)]),
 ("По словам Платона, за одни ужасные сутки начались землетрясения и потопы.", [S("flood", z=1.2), S("flood", P(AT, "shock", sweat=True), z=1.5)]),
 ("И Атлантида ушла в морскую пучину.", [S("flood", z=1.6), S("ocean", z=1.3)]),
 ("Вот и вся история. Больше ни в одном древнем тексте до Платона об Атлантиде нет ни слова.", [S("library", P(Sc, "neutral", talk=True), fx="stamp", stamp_text="НИ СЛОВА")]),
 ("Ни египетские записи, ни греческие историки до него её не упоминают.", [S("egypt", P(Sc, "worried"), z=1.6)]),
 ("И это первая серьёзная подсказка.", [S("library", P(Sc, "smug"), z=1.7, bubble=(0, "on"))]),
 ("Посмотри, зачем Платон рассказывает эту историю.", [S("academy", P(PL, "smug", arm_r=90))]),
 ("Перед этим в диалоге он описал идеальное государство. И как раз нужен был пример: как такое государство показало бы себя в настоящем деле.", [S("academy", P(PL, "talk", talk=True, arm_r=110)), S("athens", z=1.4)]),
 ("И вот древние Афины, скромные и справедливые, побеждают богатую, но гордую Атлантиду.", [S("athens", P(SO, "happy", arm_l=150, arm_r=150), P(AT, "worried"))]),
 ("А потом гордость наказана: остров уходит под воду.", [S("flood", P(AT, "shock"), z=1.5)]),
 ("Большинство историков считают, что это притча. Философский пример, а не рассказ о реальном месте.", [S("library", P(Sc, "talk", talk=True, arm_l=100), fx="stamp", stamp_text="ПРИТЧА")]),
 ("Цифры тоже подозрительные. Девять тысяч лет назад никаких городов с храмами, флотом и медными стенами ещё не было. Люди только начинали заниматься земледелием.", [S("library", P(Sc, "smug"), fx="calc", calc_lines=["9000 ЛЕТ НАЗАД", "ГОРОДА? НЕТ"])]),
 ("И на дне Атлантического океана геологи не нашли никаких следов затонувшего материка.", [S("ocean", P("marinatos", "neutral"), z=1.4), S("underwater", z=1.3)]),
 ("Но легенда оказалась слишком красивой, чтобы умереть.", [S("city", z=1.3)]),
 ("Две тысячи лет её пересказывали, спорили, искали.", [S("library", P(Sc, "neutral"), P(PL, "smug"))]),
 ("А в тысяча восемьсот восемьдесят втором году американский политик Игнатиус Доннелли выпустил книгу «Атлантида: допотопный мир».", [S("library", P(DO, "smug", talk=True, arm_r=110), sign="1882", fx="book", book_text="АТЛАНТИДА")]),
 ("Он уверял, что Атлантида была настоящим материком в Атлантике. И что от неё произошли все древние цивилизации.", [S("ocean", P(DO, "happy", arm_l=150, arm_r=150)), S("city", z=1.5)]),
 ("Учёные его не поддержали. Но книга стала бестселлером.", [S("library", P(Sc, "angry", talk=True), P(DO, "smug"))]),
 ("После неё Атлантиду начали «находить» повсюду: у Азорских островов, на Багамах, в Антарктиде, в Сахаре.", [S("ocean", P(U, "shock", sweat=True), fx="calc", calc_lines=["АЗОРЫ?", "БАГАМЫ?", "АНТАРКТИДА?"])]),
 ("Каждые несколько лет кто-нибудь объявляет, что вот теперь-то нашёл её точно.", [S("underwater", P("doctor", "happy", arm_l=150, arm_r=150)), S("underwater", P("doctor", "worried"), z=1.6)]),
 ("Но есть одна версия, к которой учёные относятся всерьёз.", [S("santorini", z=1.3)]),
 ("В Эгейском море есть остров Санторини. Сегодня это кольцо скал вокруг огромной затопленной чаши.", [S("santorini", P(MA, "neutral", arm_r=120))]),
 ("Это кальдера, след гигантского извержения вулкана.", [S("santorini", P(MA, "talk", talk=True), z=1.5, sign="КАЛЬДЕРА")]),
 ("Примерно три с половиной тысячи лет назад вулкан взорвался. Это было одно из сильнейших извержений в истории человечества.", [S("eruption", z=1.2), S("eruption", P(MA, "shock", sweat=True), z=1.5)]),
 ("Центр острова провалился в море. Пепел засыпал всё вокруг.", [S("eruption", z=1.6), S("santorini", z=1.3)]),
 ("А на острове тогда жили минойцы — богатый народ мореплавателей с дворцами, водопроводом и прекрасными фресками.", [S("akrotiri", P(AT, "happy", arm_r=110))]),
 ("Ещё в тысяча девятьсот тридцать девятом году греческий археолог Спиридон Маринатос предположил, что это извержение помогло погубить минойскую цивилизацию.", [S("akrotiri", P(MA, "smug", talk=True, arm_r=100), sign="1939")]),
 ("Позже он начал раскопки на Санторини и откопал целый город под слоем пепла. Его называют эгейскими Помпеями.", [S("akrotiri", P(MA, "happy", arm_l=150, arm_r=150)), S("akrotiri", z=1.4, sign="ЭГЕЙСКИЕ ПОМПЕИ")]),
 ("Богатый остров, культура мореплавателей, кольцевая форма и гибель от стихии. Очень похоже на Атлантиду.", [S("santorini", P(MA, "smug"), fx="calc", calc_lines=["ОСТРОВ", "ФЛОТ", "КАТАСТРОФА"])]),
 ("Может быть, смутная память об этой катастрофе дошла до египтян, а через них и до Платона.", [S("egypt", P(PR, "neutral", talk=True)), S("academy", P(PL, "neutral"), z=1.6, bubble=(0, "?"))]),
 ("Но и тут не всё сходится. Это случилось не за девять тысяч лет до Солона, а примерно за тысячу. И не за Гибралтаром, а в Эгейском море.", [S("library", P(Sc, "worried", talk=True), fx="calc", calc_lines=["НЕ 9000 ЛЕТ", "НЕ ЗА ГИБРАЛТАРОМ"])]),
 ("Поэтому это лишь одна из версий.", [S("library", P(Sc, "neutral"), z=1.7)]),
 ("Так существовала ли Атлантида?", [S("underwater", P(U, "neutral"), z=1.5, bubble=(0, "?"))]),
 ("Скорее всего, в том виде, как её описал Платон, — нет.", [S("academy", P(PL, "smug"), z=1.6)]),
 ("Но в ней могли смешаться память о настоящих катастрофах, рассказы мореплавателей и фантазия великого философа.", [S("eruption", z=1.3), S("academy", P(PL, "happy", talk=True), z=1.5)]),
 ("И, возможно, именно поэтому мы ищем её уже больше двух тысяч лет.", [S("ocean", P(U, "neutral"), z=1.4)]),
 ("Потому что нам очень хочется верить, что где-то под водой ещё лежит потерянный мир.", [S("underwater", z=1.3)]),
 ("А как думаешь ты: Атлантида была на самом деле или это просто красивая притча? Напиши в комментариях и подпишись, впереди ещё много загадок истории.", [S("santorini", P(U, "happy", arm_l=150, arm_r=150))]),
]
SCENES = [(i, t, shots) for i, (t, shots) in enumerate(L_)]
