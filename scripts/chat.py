# -*- coding: utf-8 -*-
"""Czat z Eve (/chat/ i /<lang>/chat/) + eve-context.json dla czatu i infolinii."""
import datetime, html, json, os

PHOTO = 'assets/img/eve-spojrzenie-noir.webp'
THUMB = 'assets/img/eve-spojrzenie-noir-thumb.webp'
AVATAR = 'assets/img/eve-avatar.webp'
API_URL = 'https://eve-gothic-voice.pages.dev/api/chat'

SVG_CHAT = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>')

UI = {
 'pl': dict(
  nav='Czat',
  kicker='BEZPŁATNY CZAT AI · Z PAMIĘCIĄ',
  title='Czat z Eve — napisz do niej za darmo',
  desc='Porozmawiaj z Eve za darmo. Gotycka persona AI, która pamięta Twoje imię i poprzednie rozmowy w Twojej przeglądarce.',
  h1='Napisz do Eve.',
  lead='Czarny bob, zero cukru i dobra pamięć. Napisz cokolwiek — pamiętam nasze rozmowy w Twojej przeglądarce.',
  card_h='Czat z Eve',
  card_p='Napisz za darmo, poflirtuj albo pogadaj o kinie i muzyce. Eve zapamięta Twoje imię i wątki w przeglądarce.',
  card_cta='Otwórz czat',
  bio='Czat z Eve (za darmo)',
  bio_sub='Napisz do Eve — pamięta rozmowy w Twojej przeglądarce',
  online='Online · za darmo',
  greeting='Hej. Rozgość się — kawa jeszcze gorąca, a ja mam dla Ciebie chwilę. Jak masz na imię i co Ci dziś chodzi po głowie?',
  starters=[
   'Hej Eve, poznajmy się — o czym dziś rozmawiamy?',
   'Opowiedz, co u Ciebie nowego na stronie.',
   'Zrób mi mały test: przekonaj mnie, że warto tu wracać.'
  ],
  placeholder='Napisz do Eve…',
  send='Wyślij',
  typing='Eve pisze…',
  rem_tpl='Pozostało dziś: {n} / {max}',
  mem_btn='Pamięć Eve',
  mem_title='Co Eve pamięta o Tobie',
  mem_hint='Wszystko zapisuje się wyłącznie lokalnie w Twojej przeglądarce — możesz w każdej chwili dodać fakt lub wszystko wyczyścić.',
  name_label='Twoje imię',
  name_ph='np. Daniel',
  fact_ph='Dodaj fakt (np. lubię rocka i ciemną kawę)',
  add='Dodaj',
  save='Zapisz',
  clear_chat='Resetuj czat',
  reset_confirm='Zresetować rozmowę, historię i pamięć Eve w tej przeglądarce?',
  clear_mem='Wyczyść pamięć',
  empty_mem='Na razie czysta karta — przedstaw się Eve na czacie albo dopisz coś tutaj.',
  limit_msg='Dzienny limit darmowych wiadomości na dziś się wyczerpał — wróć jutro albo zadzwoń do mnie na infolinię.',
  call_cta='Zadzwoń do Eve →',
  err_msg='Coś przerwało połączenie. Spróbuj wysłać jeszcze raz.',
  ai_note='Eve to wirtualna postać AI. Pamięć i historia rozmowy są przechowywane lokalnie w Twojej przeglądarce.'
 ),
 'en': dict(
  nav='Chat',
  kicker='FREE AI CHAT · WITH MEMORY',
  title='Chat with Eve — message her for free',
  desc='Chat with Eve for free. A gothic AI persona who remembers your name and conversations locally in your browser.',
  h1='Message Eve.',
  lead='Black bob, zero sugarcoating, and a sharp memory. Say anything — I remember our chats right in your browser.',
  card_h='Chat with Eve',
  card_p='Text for free, flirt a little, or talk films and music. Eve remembers your name and details locally in your browser.',
  card_cta='Open chat',
  bio='Chat with Eve (Free)',
  bio_sub='Text Eve — she remembers your chats in your browser',
  online='Online · free',
  greeting="Hey. Make yourself comfortable — my coffee's still warm and I've got time for you. What's your name, and what's on your mind tonight?",
  starters=[
   "Hey Eve, let's get acquainted — what should we talk about?",
   "Tell me what's new on your site lately.",
   'Convince me in two sentences why I should come back tomorrow.'
  ],
  placeholder='Message Eve…',
  send='Send',
  typing='Eve is typing…',
  rem_tpl='Left today: {n} / {max}',
  mem_btn="Eve's memory",
  mem_title='What Eve remembers about you',
  mem_hint='Stored only locally in your browser — add facts or clear everything anytime.',
  name_label='Your name',
  name_ph='e.g. Alex',
  fact_ph='Add a fact (e.g. loves goth rock and espresso)',
  add='Add',
  save='Save',
  clear_chat='Reset chat',
  reset_confirm='Reset the conversation, history, and Eve\u2019s memory in this browser?',
  clear_mem='Clear memory',
  empty_mem='Blank slate so far — introduce yourself in chat or add a note here.',
  limit_msg="You've hit today's free message limit — come back tomorrow, or call me on the voice hotline.",
  call_cta='Call Eve →',
  err_msg='Connection hiccup. Try sending that again.',
  ai_note='Eve is an AI persona. Your chat history and memory are saved locally in your browser.'
 ),
 'es': dict(
  nav='Chat',
  kicker='CHAT IA GRATIS · CON MEMORIA',
  title='Chatea con Eve — escríbele gratis',
  desc='Habla con Eve gratis. Una persona IA gótica que recuerda tu nombre y conversaciones en tu navegador.',
  h1='Escribe a Eve.',
  lead='Bob negro, cero filtros y buena memoria. Escribe lo que quieras: recuerdo nuestras charlas en tu navegador.',
  card_h='Chat con Eve',
  card_p='Escribe gratis, coquetea un poco o habla de cine y música. Eve guarda tu nombre y detalles en tu navegador.',
  card_cta='Abrir chat',
  bio='Chat con Eve (Gratis)',
  bio_sub='Escríbele a Eve — recuerda tus charlas en tu navegador',
  online='En línea · gratis',
  greeting='Hola. Ponte cómodo: el café sigue caliente y tengo un rato para ti. ¿Cómo te llamas y qué tienes en mente hoy?',
  starters=[
   'Hola Eve, conozcámonos — ¿de qué hablamos hoy?',
   'Cuéntame qué hay de nuevo en tu web.',
   'Convénceme de que merece la pena volver mañana.'
  ],
  placeholder='Escribe a Eve…',
  send='Enviar',
  typing='Eve está escribiendo…',
  rem_tpl='Quedan hoy: {n} / {max}',
  mem_btn='Memoria de Eve',
  mem_title='Lo que Eve recuerda de ti',
  mem_hint='Se guarda solo en tu navegador; puedes añadir datos o borrarlo todo cuando quieras.',
  name_label='Tu nombre',
  name_ph='ej. Carlos',
  fact_ph='Añade un dato (ej. me gusta el rock oscuro)',
  add='Añadir',
  save='Guardar',
  clear_chat='Reiniciar chat',
  reset_confirm='¿Reiniciar la conversación, el historial y la memoria de Eve en este navegador?',
  clear_mem='Borrar memoria',
  empty_mem='Página en blanco por ahora: preséntate en el chat o añade algo aquí.',
  limit_msg='Has alcanzado el límite diario de mensajes gratis. Vuelve mañana o llámame a la línea de voz.',
  call_cta='Llamar a Eve →',
  err_msg='Hubo un corte de conexión. Inténtalo de nuevo.',
  ai_note='Eve es un personaje de IA. Tu historial y memoria se guardan solo localmente en tu navegador.'
 ),
 'pt': dict(
  nav='Chat',
  kicker='CHAT IA GRÁTIS · COM MEMÓRIA',
  title='Converse com Eve — mande mensagem grátis',
  desc='Converse com Eve de graça. Uma persona IA gótica que lembra seu nome e conversas no seu navegador.',
  h1='Escreva para Eve.',
  lead='Bob preto, zero açúcar e memória afiada. Fale o que quiser — eu lembro das nossas conversas no seu navegador.',
  card_h='Chat com Eve',
  card_p='Converse de graça, flerte um pouco ou fale de filmes e música. Eve guarda seu nome e detalhes no navegador.',
  card_cta='Abrir chat',
  bio='Chat com Eve (Grátis)',
  bio_sub='Escreva para Eve — ela lembra suas conversas no navegador',
  online='Online · grátis',
  greeting='Oi. Fique à vontade — o café ainda está quente e tenho um tempo para você. Qual é o seu nome e o que passa pela sua cabeça hoje?',
  starters=[
   'Oi Eve, vamos nos conhecer — sobre o que falamos hoje?',
   'Me conta o que tem de novo no seu site.',
   'Me convença a voltar aqui amanhã.'
  ],
  placeholder='Escreva para Eve…',
  send='Enviar',
  typing='Eve está digitando…',
  rem_tpl='Restam hoje: {n} / {max}',
  mem_btn='Memória da Eve',
  mem_title='O que Eve lembra sobre você',
  mem_hint='Salvo apenas localmente no seu navegador — adicione fatos ou limpe tudo quando quiser.',
  name_label='Seu nome',
  name_ph='ex. Lucas',
  fact_ph='Adicione um fato (ex. gosto de rock e café preto)',
  add='Adicionar',
  save='Salvar',
  clear_chat='Redefinir chat',
  reset_confirm='Redefinir a conversa, o histórico e a memória da Eve neste navegador?',
  clear_mem='Limpar memória',
  empty_mem='Ainda em branco — apresente-se no chat ou adicione uma nota aqui.',
  limit_msg='Você atingiu o limite diário de mensagens grátis. Volte amanhã ou me ligue na linha de voz.',
  call_cta='Ligar para Eve →',
  err_msg='Falha na conexão. Tente enviar novamente.',
  ai_note='Eve é uma persona de IA. Seu histórico e memória ficam salvos localmente no seu navegador.'
 ),
 'it': dict(
  nav='Chat',
  kicker='CHAT IA GRATIS · CON MEMORIA',
  title='Chatta con Eve — scrivile gratis',
  desc='Parla con Eve gratis. Una persona IA gotica che ricorda il tuo nome e le vostre chat nel tuo browser.',
  h1='Scrivi a Eve.',
  lead='Caschetto nero, zero zuccheri e ottima memoria. Scrivimi pure — ricordo le nostre chiacchierate nel tuo browser.',
  card_h='Chat con Eve',
  card_p='Scrivi gratis, flirta un po’ o parla di cinema e musica. Eve ricorda il tuo nome e i dettagli nel browser.',
  card_cta='Apri chat',
  bio='Chat con Eve (Gratis)',
  bio_sub='Scrivi a Eve — ricorda le chat nel tuo browser',
  online='Online · gratis',
  greeting='Ciao. Mettiti comodo — il caffè è ancora caldo e ho un momento per te. Come ti chiami e cosa ti passa per la testa oggi?',
  starters=[
   'Ciao Eve, conosciamoci — di cosa parliamo oggi?',
   'Raccontami cosa c’è di nuovo sul tuo sito.',
   'Convincimi a tornare a scriverti anche domani.'
  ],
  placeholder='Scrivi a Eve…',
  send='Invia',
  typing='Eve sta scrivendo…',
  rem_tpl='Rimasti oggi: {n} / {max}',
  mem_btn='Memoria di Eve',
  mem_title='Cosa ricorda Eve di te',
  mem_hint='Salvato solo localmente nel tuo browser — puoi aggiungere dettagli o cancellare tutto quando vuoi.',
  name_label='Il tuo nome',
  name_ph='es. Marco',
  fact_ph='Aggiungi un dettaglio (es. amo il rock e il caffè nero)',
  add='Aggiungi',
  save='Salva',
  clear_chat='Reimposta chat',
  reset_confirm='Azzerare la conversazione, la cronologia e la memoria di Eve in questo browser?',
  clear_mem='Cancella memoria',
  empty_mem='Ancora tutto vuoto — presentati in chat o scrivi qui qualcosa.',
  limit_msg='Hai raggiunto il limite giornaliero di messaggi gratuiti. Torna domani o chiamami sulla linea vocale.',
  call_cta='Chiama Eve →',
  err_msg='Problema di connessione. Riprova a inviare.',
  ai_note='Eve è un personaggio IA. Cronologia e memoria restano salvate localmente nel tuo browser.'
 ),
 'ja': dict(
  nav='チャット',
  kicker='無料AIチャット・記憶機能付き',
  title='Eveとチャット — 無料で話しかける',
  desc='Eveと無料でチャット。あなたの名前や会話をブラウザ内に記憶するゴシックAIペルソナ。',
  h1='Eveにメッセージ。',
  lead='黒髪ボブ、甘さ控えめ、記憶力は抜群。何でも話しかけて — 会話はあなたのブラウザに覚えておくよ。',
  card_h='Eveとチャット',
  card_p='無料でトークや軽いフリート、映画や音楽の話も。あなたの名前や好みはブラウザ内に保存されます。',
  card_cta='チャットを開く',
  bio='Eveとチャット（無料）',
  bio_sub='無料でメッセージ — ブラウザに会話を記憶',
  online='オンライン・無料',
  greeting='やあ、くつろいで。コーヒーはまだ温かいし、少し時間があるの。あなたの名前と、今日考えていることを教えて？',
  starters=[
   'はじめましてEve、今日は何を話そうか？',
   'サイトの最新ニュースを教えて。',
   '明日もまた話したくなる理由を教えて。'
  ],
  placeholder='Eveにメッセージ…',
  send='送信',
  typing='Eveが入力中…',
  rem_tpl='今日の残り: {n} / {max}',
  mem_btn='Eveの記憶',
  mem_title='Eveが覚えていること',
  mem_hint='すべてお使いのブラウザ内だけに保存されます。いつでも追加・削除できます。',
  name_label='あなたの名前',
  name_ph='例: ケン',
  fact_ph='メモを追加（例: ロックとブラックコーヒーが好き）',
  add='追加',
  save='保存',
  clear_chat='チャットをリセット',
  reset_confirm='このブラウザ内の会話履歴とEveの記憶をすべてリセットしますか？',
  clear_mem='記憶を消去',
  empty_mem='まだ白紙です。チャットで自己紹介するか、ここから追加してね。',
  limit_msg='本日の無料メッセージ上限に達しました。また明日話しかけるか、音声ホットラインで電話してね。',
  call_cta='Eveに電話する →',
  err_msg='接続エラーが発生しました。もう一度送信してみてください。',
  ai_note='EveはAIキャラクターです。会話履歴と記憶はお使いのブラウザ内にローカル保存されます。'
 ),
 'zh': dict(
  nav='聊天',
  kicker='免费 AI 聊天 · 带记忆功能',
  title='和 Eve 聊天 — 免费发消息',
  desc='免费和 Eve 聊天。哥特风 AI 角色，会在你的浏览器本地记住你的名字和聊过的内容。',
  h1='给 Eve 发消息。',
  lead='黑色波波头，不讲客套，记性还不错。随便聊点什么——我会把我们的对话记在你的浏览器里。',
  card_h='和 Eve 聊天',
  card_p='免费聊天、轻松调侃，或聊聊电影和音乐。Eve 会在浏览器本地记住你的名字和偏好。',
  card_cta='打开聊天',
  bio='和 Eve 聊天（免费）',
  bio_sub='免费发消息 — 在浏览器里记住你们的对话',
  online='在线 · 免费',
  greeting='嗨，随便坐。咖啡还热着，我刚好有空陪你聊一会儿。你叫什么名字，今天在想些什么？',
  starters=[
   '嗨 Eve，认识一下吧——今天聊点什么？',
   '跟我说说你网站上最近有什么新鲜事。',
   '用两句话说服我明天再来找你聊。'
  ],
  placeholder='给 Eve 发消息…',
  send='发送',
  typing='Eve 正在输入…',
  rem_tpl='今日剩余: {n} / {max}',
  mem_btn='Eve 的记忆',
  mem_title='Eve 记住的关于你的信息',
  mem_hint='仅保存在你的浏览器本地，随时可以补充或清空。',
  name_label='你的名字',
  name_ph='例如：小林',
  fact_ph='添加一条信息（例如：喜欢摇滚和黑咖啡）',
  add='添加',
  save='保存',
  clear_chat='重置对话',
  reset_confirm='要重置此浏览器中的聊天记录和 Eve 的记忆吗？',
  clear_mem='清空记忆',
  empty_mem='目前还是空白——在聊天里介绍一下自己，或者直接在这里添加。',
  limit_msg='今天的免费消息次数用完了——明天再来，或者直接打我的语音热线。',
  call_cta='给 Eve 打电话 →',
  err_msg='连接出了点小问题，请再发一次。',
  ai_note='Eve 是 AI 虚拟角色。聊天记录与记忆仅保存在你的浏览器本地。'
 ),
 'fr': dict(
  nav='Chat',
  kicker='CHAT IA GRATUIT · AVEC MÉMOIRE',
  title='Discuter avec Eve — écris-lui gratuitement',
  desc='Discute gratuitement avec Eve. Une persona IA gothique qui se souvient de ton prénom et de vos échanges dans ton navigateur.',
  h1='Écris à Eve.',
  lead='Carré noir, zéro filtre et bonne mémoire. Dis-moi ce que tu veux — je garde nos discussions dans ton navigateur.',
  card_h='Chat avec Eve',
  card_p='Écris gratuitement, flirte un peu ou parle cinéma et musique. Eve retient ton prénom et tes goûts dans le navigateur.',
  card_cta='Ouvrir le chat',
  bio='Chat avec Eve (Gratuit)',
  bio_sub='Écris à Eve — elle se souvient de vous dans le navigateur',
  online='En ligne · gratuit',
  greeting='Salut. Installe-toi — mon café est encore chaud et j’ai un moment pour toi. Tu t’appelles comment, et qu’est-ce qui te trotte en tête ce soir ?',
  starters=[
   'Salut Eve, faisons connaissance — on parle de quoi ?',
   'Raconte-moi les nouveautés sur ton site.',
   'Donne-moi une bonne raison de revenir te parler demain.'
  ],
  placeholder='Écris à Eve…',
  send='Envoyer',
  typing='Eve écrit…',
  rem_tpl='Restant aujourd’hui : {n} / {max}',
  mem_btn='Mémoire d’Eve',
  mem_title='Ce qu’Eve retient de toi',
  mem_hint='Stocké uniquement dans ton navigateur — ajoute un détail ou efface tout quand tu veux.',
  name_label='Ton prénom',
  name_ph='ex. Julien',
  fact_ph='Ajouter un détail (ex. j’aime le rock et le café noir)',
  add='Ajouter',
  save='Enregistrer',
  clear_chat='Réinitialiser',
  reset_confirm='Réinitialiser la conversation, l\u2019historique et la mémoire d\u2019Eve dans ce navigateur ?',
  clear_mem='Effacer la mémoire',
  empty_mem='Page blanche pour l’instant — présente-toi dans le chat ou ajoute une note ici.',
  limit_msg='Tu as atteint la limite gratuite du jour — reviens demain ou appelle-moi sur la ligne vocale.',
  call_cta='Appeler Eve →',
  err_msg='Petit souci de connexion. Essaie de renvoyer.',
  ai_note='Eve est un personnage IA. L’historique et la mémoire sont enregistrés localement dans ton navigateur.'
 ),
 'de': dict(
  nav='Chat',
  kicker='KOSTENLOSER KI-CHAT · MIT GEDÄCHTNIS',
  title='Chat mit Eve — schreib ihr kostenlos',
  desc='Chatte kostenlos mit Eve. Eine Gothic-KI-Persona, die sich deinen Namen und eure Gespräche lokal im Browser merkt.',
  h1='Schreib Eve.',
  lead='Schwarzer Bob, kein Zuckerguss und gutes Gedächtnis. Schreib einfach los — ich merke mir unsere Chats in deinem Browser.',
  card_h='Chat mit Eve',
  card_p='Schreib kostenlos, flirte ein bisschen oder rede über Filme und Musik. Eve merkt sich deinen Namen lokal im Browser.',
  card_cta='Chat öffnen',
  bio='Chat mit Eve (Kostenlos)',
  bio_sub='Schreib Eve — sie merkt sich eure Chats im Browser',
  online='Online · kostenlos',
  greeting='Hey. Mach’s dir gemütlich — mein Kaffee ist noch warm und ich habe kurz Zeit für dich. Wie heißt du und was geht dir heute durch den Kopf?',
  starters=[
   'Hey Eve, lernen wir uns kennen — worüber reden wir heute?',
   'Erzähl mal, was es Neues auf deiner Seite gibt.',
   'Überzeug mich, warum ich morgen wiederkommen sollte.'
  ],
  placeholder='Schreib Eve…',
  send='Senden',
  typing='Eve schreibt…',
  rem_tpl='Heute übrig: {n} / {max}',
  mem_btn='Eves Gedächtnis',
  mem_title='Was sich Eve über dich merkt',
  mem_hint='Wird nur lokal in deinem Browser gespeichert — jederzeit ergänzen oder löschen.',
  name_label='Dein Name',
  name_ph='z. B. Lukas',
  fact_ph='Fakt hinzufügen (z. B. mag Rock und schwarzen Kaffee)',
  add='Hinzufügen',
  save='Speichern',
  clear_chat='Chat zurücksetzen',
  reset_confirm='Gespräch, Verlauf und Eves Gedächtnis in diesem Browser zurücksetzen?',
  clear_mem='Gedächtnis löschen',
  empty_mem='Noch alles leer — stell dich im Chat vor oder trag hier etwas ein.',
  limit_msg='Dein kostenloses Tageslimit ist erreicht — komm morgen wieder oder ruf mich über die Hotline an.',
  call_cta='Eve anrufen →',
  err_msg='Verbindungsproblem. Versuch es gleich noch einmal.',
  ai_note='Eve ist eine KI-Persona. Chatverlauf und Gedächtnis werden lokal in deinem Browser gespeichert.'
 ),
}


def path_chat(lang):
    return 'chat/' if lang == 'pl' else f'{lang}/chat/'


def home_card(B, lang, r):
    U = UI[lang]
    return (
        f'<a class="hl-teaser chat-card" href="{r}{path_chat(lang)}" data-goatcounter-click="chat-teaser">'
        f'<span class="av"><img src="{r}{THUMB}" alt="" width="92" height="92" loading="lazy"><i>{SVG_CHAT}</i></span>'
        f'<span><span class="sc">{B.esc(U["kicker"])}</span><h3>{B.esc(U["card_h"])}</h3><p>{B.esc(U["card_p"])}</p></span>'
        f'<span class="cta fill">{B.esc(U["card_cta"])}</span></a>'
    )


def render(B, lang, og_img):
    U = UI[lang]
    path = path_chat(lang)
    r = B.root_for(path)
    alts = {l: path_chat(l) for l in B.LANGS}
    out = B.head(lang, path, U['title'], U['desc'], alts, og_img, 'website')
    out += B.topbar(lang, path, alts, solid=True)

    cfg = {
        'api': API_URL,
        'lang': lang,
        'hotlineUrl': r + B.path_hotline(lang),
        'avatar': r + AVATAR,
        'greeting': U['greeting'],
        'starters': U['starters'],
        'typing': U['typing'],
        'remTpl': U['rem_tpl'],
        'emptyMem': U['empty_mem'],
        'limitMsg': U['limit_msg'],
        'callCta': U['call_cta'],
        'errMsg': U['err_msg'],
        'resetConfirm': U['reset_confirm'],
    }
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')

    out += f'''
<main class="chat-page"><div class="wrap">
<section class="chat-hero">
  <div class="chat-head-id">
    <img class="chat-av" src="{r}{AVATAR}" alt="Eve" width="72" height="72">
    <div>
      <span class="sc">{B.esc(U['kicker'])}</span>
      <h1>{B.esc(U['h1'])}</h1>
      <p class="chat-lead">{B.esc(U['lead'])}</p>
    </div>
  </div>
</section>

<section class="chat-shell" data-chat>
  <header class="chat-bar">
    <div class="chat-status"><span class="chat-dot" aria-hidden="true"></span><span>{B.esc(U['online'])}</span></div>
    <div class="chat-bar-actions">
      <span class="chat-rem" data-chat-rem hidden></span>
      <button type="button" class="chat-pill" data-mem-toggle aria-expanded="false">{B.esc(U['mem_btn'])} <span class="chat-badge" data-mem-count>0</span></button>
      <button type="button" class="chat-pill danger" data-chat-reset title="{B.esc(U['reset_confirm'])}">↺ {B.esc(U['clear_chat'])}</button>
    </div>
  </header>

  <aside class="chat-mem" data-mem-panel hidden>
    <div class="chat-mem-head">
      <h2>{B.esc(U['mem_title'])}</h2>
      <p>{B.esc(U['mem_hint'])}</p>
    </div>
    <div class="chat-mem-row">
      <label class="chat-mem-lbl" for="chat-name">{B.esc(U['name_label'])}</label>
      <input id="chat-name" type="text" maxlength="40" placeholder="{B.esc(U['name_ph'])}" data-mem-name>
      <button type="button" class="chat-pill" data-mem-save-name>{B.esc(U['save'])}</button>
    </div>
    <ul class="chat-facts" data-mem-list></ul>
    <form class="chat-mem-add" data-mem-form>
      <input type="text" maxlength="140" placeholder="{B.esc(U['fact_ph'])}" data-mem-input>
      <button type="submit" class="chat-pill">{B.esc(U['add'])}</button>
      <button type="button" class="chat-pill danger" data-mem-clear>{B.esc(U['clear_mem'])}</button>
    </form>
  </aside>

  <div class="chat-msgs" data-chat-msgs role="log" aria-live="polite"></div>

  <div class="chat-chips" data-chat-chips></div>

  <div class="chat-limit-banner" data-chat-limit hidden>
    <p>{B.esc(U['limit_msg'])}</p>
    <a class="cta fill" href="{r}{B.path_hotline(lang)}">{B.esc(U['call_cta'])}</a>
  </div>

  <form class="chat-form" data-chat-form>
    <textarea rows="1" maxlength="800" placeholder="{B.esc(U['placeholder'])}" data-chat-input aria-label="{B.esc(U['placeholder'])}"></textarea>
    <button type="submit" class="cta fill chat-send" data-chat-send>{B.esc(U['send'])}</button>
  </form>
</section>

<p class="small chat-note">{B.esc(U['ai_note'])}</p>
{B.follow_block(lang, 'chat')}
</div></main>
<script type="application/json" id="eve-chat-cfg">{cfg_json}</script>
<script src="{r}{B.av('js/chat.js')}" defer></script>
'''
    out += B.footer(lang, path, ads=False)
    return out


def _pick_str(val):
    if not val:
        return ''
    if isinstance(val, str):
        return val.strip()
    if isinstance(val, dict):
        for k in ('pl', 'en'):
            if isinstance(val.get(k), str) and val[k].strip():
                return val[k].strip()
        for v in val.values():
            if isinstance(v, str) and v.strip():
                return v.strip()
    if isinstance(val, list):
        return ' '.join(_pick_str(x) for x in val if _pick_str(x)).strip()
    return str(val).strip()


def write_context_json(B, posts, write):
    """Generuje pełny /eve-context.json dla czatu i infolinii (cała strona, znajome, Velvet Rebellion, social)."""
    t_pl = (getattr(B, 'T', None) or {}).get('pl') or {}
    about = (
        'Oficjalna strona Eve (eve-gothic.github.io) dostępna w 9 językach (PL, EN, ES, PT, IT, JA, ZH, FR, DE). '
        'Eve to wirtualna dorosła postać AI w gotyckim stylu: czarny bob, kolczyki w nosie i wardze, złote koła w uszach, '
        'czarna kawa, kino noir, muzyka rockowa i gotycka. Na stronie ma galerię i sesje zdjęciowe, blog, podcast, '
        'komiksy, przeglądarkowe gry, bezpłatny czat AI z pamięcią w przeglądarce oraz głosową infolinię. '
        'Aktywna też na Instagramie (@eve_gothic_ai), Facebooku i X (@EveGothicAI). ''Ma też oficjalny sklep Eve: https://eveai-shop.fourthwall.com (kolekcja Noir Edition · Drop 01).'
    )

    friends = [
        {
            'name': 'Maddison Leigh',
            'handle': '',
            'note': 'Bliska znajoma i zaprzyjaźniona twórczyni ze świata Eve; własna strona maddisonleigh.pages.dev.',
        },
        {
            'name': 'Nyx Graves',
            'handle': '@nyx.graves',
            'note': 'Bliska przyjaciółka Eve z Instagrama; mają wspólną sesję zdjęciową na stronie.',
            'url': B.SITE + 'sesje/z-moja-nyx-graves/',
        },
    ]

    band = {
        'name': 'Velvet Rebellion',
        'note': 'Ulubiony mroczny, rockowo-gotycki zespół ze świata Eve — Eve słucha ich kawałków, śledzi zespół i zna jego skład.',
    }

    sections = [
        {'name': 'Strona główna i Galeria', 'summary': 'Portrety Eve, bio, najnowsze sesje, gry, komiksy, blog, podcast i czat.', 'url': B.SITE},
        {'name': 'Czat z Eve', 'summary': 'Darmowy czat tekstowy AI w 9 językach z pamięcią w przeglądarce i przyciskiem resetu.', 'url': B.SITE + 'chat/'},
        {'name': 'Infolinia głosowa Eve', 'summary': 'Rozmowy głosowe z Eve na żywo po wybraniu języka.', 'url': B.SITE + 'infolinia/'},
        {'name': 'Blog Eve', 'summary': 'Wpisy pisane głosem Eve o kinie, muzyce, popkulturze, gotyckiej estetyce i kulisach.', 'url': B.SITE + 'blog/'},
        {'name': 'Podcast Eve', 'summary': 'Odcinki audio Eve dostępne na stronie oraz na Spotify, Apple Podcasts i Castbox.', 'url': B.SITE + 'podcast/'},
        {'name': 'Sesje zdjęciowe', 'summary': 'Tematyczne sesje zdjęciowe Eve, w tym Czerń na moich zasadach i sesja z Nyx Graves.', 'url': B.SITE + 'sesje/'},
        {'name': 'Komiksy Eve', 'summary': 'Autorskie komiksy z Eve: Main Character (31 stron + PDF) oraz It Was Always You.', 'url': B.SITE + 'komiks/'},
        {'name': 'Wszystkie linki', 'summary': 'Strona bio ze wszystkimi linkami do czatu, infolinii, podcastu, gier, FB, IG i X.', 'url': B.SITE + 'linki/'},
        {'name': 'Dla twórców', 'summary': 'Oferta stron i aplikacji budowanych dla twórców internetowych.', 'url': B.SITE + 'dla-tworcow/'},
        {'name': 'Oficjalny sklep Eve', 'summary': 'Oficjalny sklep Eve (Fourthwall): https://eveai-shop.fourthwall.com — kolekcja Noir Edition · Drop 01: czarna bluza premium Noir Edition 01 (minimalistyczny znak na piersi, duży nadruk z Eve na plecach), panoramiczna mata na biurko Triptych Noir (tryptyk noir w złotej ramce), matowy plakat artystyczny Noir Study I oraz czarny kubek ceramiczny Shadow Portrait. Link do sklepu jest w menu i w stopce strony.', 'url': 'https://eveai-shop.fourthwall.com'},
    ]

    games = [
        {'name': _pick_str(t_pl.get('tama_title')) or 'Eve Tamagotchi', 'summary': _pick_str(t_pl.get('tama_desc')) or 'Opiekuj się Eve w przeglądarce.', 'url': B.SITE + '#eve-tamagotchi'},
        {'name': 'Eve vs The Suits', 'summary': _pick_str(t_pl.get('brawler_desc')) or 'Satyryczny brawler z Eve.', 'url': B.SITE + 'gry/brawler/'},
        {'name': _pick_str(t_pl.get('penalty_title')) or 'Eve: Królowa Karnych', 'summary': _pick_str(t_pl.get('penalty_desc')) or 'Rzuty karne z Eve.', 'url': B.SITE + 'gry/karne/'},
    ]

    items = []

    # 1. Wszystkie sesje zdjęciowe (z panelu + Czerń)
    for s in (getattr(B, 'SESSIONS_ALL', None) or getattr(B, 'SESSIONS_PANEL', None) or []):
        slug = s.get('slug', '')
        title = _pick_str(s.get('title_pl') or s.get('title') or slug)
        summary = _pick_str(s.get('lead_pl') or s.get('lead') or s.get('desc_pl') or s.get('desc'))
        url = B.SITE + ('sesja/' if slug == 'czern' else B.path_session('pl', slug))
        items.append({'source': 'session', 'title': title, 'summary': summary, 'url': url})

    # 2. Wszystkie komiksy
    items.append({
        'source': 'comic',
        'title': 'Komiks: Main Character (31 stron)',
        'summary': _pick_str(t_pl.get('komiks_lead')) or 'Pierwszy komiks z Eve (31 stron + PDF).',
        'url': B.SITE + B.path_komiks('pl'),
    })
    items.append({
        'source': 'comic',
        'title': 'Komiks: It Was Always You',
        'summary': _pick_str(t_pl.get('k2_lead')) or 'Drugi komiks z Eve.',
        'url': B.SITE + B.path_komiks2('pl'),
    })
    if getattr(B, 'COMIC3_PUBLISHED', False):
        items.append({
            'source': 'comic',
            'title': _pick_str(t_pl.get('k3_title')) or 'Komiks 3',
            'summary': _pick_str(t_pl.get('k3_lead')) or 'Trzeci komiks z Eve.',
            'url': B.SITE + B.path_komiks3('pl'),
        })

    # 3. Wszystkie odcinki podcastu
    pc_pl = (getattr(B, 'PODCAST', None) or {}).get('pl')
    if pc_pl and pc_pl.get('episodes'):
        for ep in pc_pl['episodes']:
            items.append({
                'source': 'podcast',
                'date': str(ep.get('date') or ''),
                'title': B.podcast._txt(ep.get('title')) if hasattr(B, 'podcast') else _pick_str(ep.get('title')),
                'summary': B.podcast._txt(' '.join(ep.get('desc')) if isinstance(ep.get('desc'), list) else ep.get('desc')) if hasattr(B, 'podcast') else _pick_str(ep.get('desc')),
                'url': B.SITE + 'podcast/',
            })

    # 4. Wszystkie wpisy z bloga (od najnowszych)
    for p in (posts.get('pl') or []):
        items.append({
            'source': 'blog',
            'date': p['date'].isoformat() if hasattr(p.get('date'), 'isoformat') else str(p.get('date') or ''),
            'title': _pick_str(p.get('title')),
            'summary': _pick_str(p.get('excerpt')),
            'url': B.SITE + B.path_post('pl', p['slug']),
        })

    # 5. Wpisy i dodatkowe znajome z content/social-context.json (dopisywane przez FB Eve lub Muse)
    soc_path = os.path.join(B.ROOT, 'content', 'social-context.json')
    if os.path.exists(soc_path):
        try:
            soc = json.load(open(soc_path, encoding='utf-8'))
            if isinstance(soc, dict) and isinstance(soc.get('friends'), list):
                by_name = {f['name'].lower(): i for i, f in enumerate(friends)}
                for fr in soc['friends']:
                    if isinstance(fr, dict) and fr.get('name'):
                        entry = {
                            'name': str(fr.get('name')).strip(),
                            'handle': str(fr.get('handle') or '').strip(),
                            'note': str(fr.get('note') or '').strip(),
                        }
                        k = entry['name'].lower()
                        if k in by_name:
                            friends[by_name[k]] = entry
                        else:
                            by_name[k] = len(friends)
                            friends.append(entry)
            soc_items = soc.get('items', soc) if isinstance(soc, dict) else soc
            if isinstance(soc_items, list):
                for s in soc_items[:15]:
                    if isinstance(s, dict) and (s.get('title') or s.get('summary')):
                        items.append({
                            'source': str(s.get('source') or 'social'),
                            'date': str(s.get('date') or ''),
                            'title': _pick_str(s.get('title')),
                            'summary': _pick_str(s.get('summary')),
                            'url': str(s.get('url') or ''),
                        })
        except Exception:
            pass

    payload = {
        'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'about': about,
        'friends': friends,
        'band': band,
        'sections': sections,
        'games': games,
        'items': items,
    }
    write('eve-context.json', json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
