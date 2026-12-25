/* Eve — okienko z kodem zaproszenia do Muse (Meta), 25.12.2026. Ładowane z pwa_head() na każdej stronie z warstwą PWA.
   Pokazuje się raz na sesję przeglądarki (sessionStorage), po ~1,5 s. Wygląd: css/eve.css (.musep). */
(function () {
  var KEY = 'eve-muse-popup', CODE = '8VM8Q4', URL_JOIN = 'https://muse.ai/join', DELAY = 1500;
  var T = {
    pl: { label: 'Polecajka', title: 'Mały prezent ode mnie', eve: 'Zanim zanurzysz się w moim świecie — zostawiam Ci kod do Muse.',
      what: 'Muse to osobisty asystent AI od Mety, który pomaga załatwiać codzienne sprawy.',
      code: 'Kod zaproszenia', copy: 'Kopiuj kod', copied: 'Skopiowano ✓', cta: 'Załóż konto w Muse',
      how: 'Kod wpisz w Muse w Ustawieniach w ciągu 48 godzin od założenia konta.',
      note: 'Darmowe tokeny pochodzą z oferty Muse: nowa osoba i osoba polecająca dostają po 1 mld tokenów Muse. Muse jest dla osób od 18 lat.', close: 'Zamknij' },
    en: { label: 'Recommendation', title: 'A little gift from me', eve: 'Before you lose yourself in my world, here’s a code for Muse.',
      what: 'Muse is Meta’s personal AI agent that helps you get everyday things done.',
      code: 'Invite code', copy: 'Copy code', copied: 'Copied ✓', cta: 'Join Muse',
      how: 'Enter the code in Muse under Settings within 48 hours of creating your account.',
      note: 'The free tokens come from Muse’s own offer: you and the person who invited you each get 1 billion Muse tokens. Muse is for people aged 18 and over.', close: 'Close' },
    es: { label: 'Recomendación', title: 'Un pequeño regalo de mi parte', eve: 'Antes de perderte en mi mundo, te dejo un código para Muse.',
      what: 'Muse es el asistente personal de IA de Meta que te ayuda con las tareas del día a día.',
      code: 'Código de invitación', copy: 'Copiar código', copied: 'Copiado ✓', cta: 'Crear cuenta en Muse',
      how: 'Introduce el código en Muse, en Ajustes, dentro de las 48 horas posteriores a crear tu cuenta.',
      note: 'Los tokens gratis forman parte de la oferta de Muse: tú y quien te invitó recibís 1000 millones de tokens de Muse cada uno. Muse es para mayores de 18 años.', close: 'Cerrar' },
    pt: { label: 'Recomendação', title: 'Um pequeno presente meu', eve: 'Antes de se perder no meu mundo, deixo aqui um código para o Muse.',
      what: 'O Muse é o assistente pessoal de IA da Meta que ajuda a resolver as tarefas do dia a dia.',
      code: 'Código de convite', copy: 'Copiar código', copied: 'Copiado ✓', cta: 'Criar conta no Muse',
      how: 'Digite o código no Muse, em Configurações, em até 48 horas após criar sua conta.',
      note: 'Os tokens grátis fazem parte da oferta do Muse: você e quem convidou recebem 1 bilhão de tokens do Muse cada um. O Muse é para maiores de 18 anos.', close: 'Fechar' },
    it: { label: 'Consiglio', title: 'Un piccolo regalo da parte mia', eve: 'Prima di perderti nel mio mondo, ti lascio un codice per Muse.',
      what: 'Muse è l’assistente personale IA di Meta che ti aiuta a sbrigare le cose di tutti i giorni.',
      code: 'Codice di invito', copy: 'Copia il codice', copied: 'Copiato ✓', cta: 'Crea un account su Muse',
      how: 'Inserisci il codice in Muse, nelle Impostazioni, entro 48 ore dalla creazione dell’account.',
      note: 'I token gratuiti fanno parte dell’offerta di Muse: tu e chi ti ha invitato ricevete 1 miliardo di token Muse ciascuno. Muse è riservato ai maggiori di 18 anni.', close: 'Chiudi' },
    ja: { label: 'おすすめ', title: '私からの小さな贈り物', eve: '私の世界に迷い込む前に、Museの招待コードを置いておきますね。',
      what: 'Museは、毎日の用事をこなすのを手伝ってくれるMetaのパーソナルAIエージェントです。',
      code: '招待コード', copy: 'コードをコピー', copied: 'コピーしました ✓', cta: 'Museに登録する',
      how: 'アカウント作成から48時間以内に、Museの「設定」でコードを入力してください。',
      note: '無料トークンはMuseのキャンペーンによるものです。新規ユーザーと招待した人の双方に、Museトークンが10億ずつ付与されます。Museは18歳以上が対象です。', close: '閉じる' },
    zh: { label: '推荐', title: '我的一份小礼物', eve: '在你走进我的世界之前，送你一个 Muse 邀请码。',
      what: 'Muse 是 Meta 推出的个人 AI 助理，帮你处理日常事务。',
      code: '邀请码', copy: '复制邀请码', copied: '已复制 ✓', cta: '注册 Muse',
      how: '请在创建账户后 48 小时内，在 Muse 的“设置”中输入邀请码。',
      note: '免费代币来自 Muse 的官方活动：新用户和邀请人都可各获得 10 亿个 Muse 代币。Muse 仅面向 18 岁以上用户。', close: '关闭' },
    fr: { label: 'Recommandation', title: 'Un petit cadeau de ma part', eve: 'Avant de te perdre dans mon monde, voici un code pour Muse.',
      what: 'Muse est l’agent IA personnel de Meta qui t’aide à gérer les choses du quotidien.',
      code: 'Code d’invitation', copy: 'Copier le code', copied: 'Copié ✓', cta: 'Créer un compte Muse',
      how: 'Saisis le code dans Muse, dans les Paramètres, dans les 48 heures suivant la création de ton compte.',
      note: 'Les jetons gratuits viennent de l’offre de Muse : toi et la personne qui t’a invité recevez chacun 1 milliard de jetons Muse. Muse est réservé aux personnes de 18 ans et plus.', close: 'Fermer' },
    de: { label: 'Empfehlung', title: 'Ein kleines Geschenk von mir', eve: 'Bevor du dich in meiner Welt verlierst, hier ein Code für Muse.',
      what: 'Muse ist Metas persönlicher KI-Agent, der dir bei den Dingen des Alltags hilft.',
      code: 'Einladungscode', copy: 'Code kopieren', copied: 'Kopiert ✓', cta: 'Bei Muse registrieren',
      how: 'Gib den Code in Muse unter „Einstellungen“ innerhalb von 48 Stunden nach der Kontoerstellung ein.',
      note: 'Die kostenlosen Tokens stammen aus dem Angebot von Muse: Du und die Person, die dich eingeladen hat, erhaltet jeweils 1 Milliarde Muse-Tokens. Muse ist für Personen ab 18 Jahren.', close: 'Schließen' }
  };
  var hl = (document.documentElement.lang || 'pl').toLowerCase().slice(0, 2);
  var lang = T[hl] ? hl : 'en', t = T[lang];
  function seen() { try { return sessionStorage.getItem(KEY) === '1'; } catch (_) { return false; } }
  function mark() { try { sessionStorage.setItem(KEY, '1'); } catch (_) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function gc(path, title) {
    var n = 0; (function go() {
      if (window.goatcounter && window.goatcounter.count) { try { window.goatcounter.count({ path: path, title: title + ' — ' + location.pathname + ' (' + lang + ')', event: true }); } catch (_) {} }
      else if (n++ < 20) setTimeout(go, 500);
    })();
  }
  if (seen() || typeof HTMLDialogElement !== 'function' || !('showModal' in HTMLDialogElement.prototype)) return;
  if (/\/offline\.html$/.test(location.pathname)) return;

  function open() {
    if (seen() || document.querySelector('dialog[open]')) return;   // nie przykrywaj innego otwartego okienka
    mark();
    var prev = document.activeElement;
    var d = document.createElement('dialog');
    d.className = 'musep'; d.id = 'muse-popup'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
    d.setAttribute('aria-labelledby', 'musep-t'); d.setAttribute('aria-describedby', 'musep-d');
    d.innerHTML = '<button class="musep-x" type="button" aria-label="' + esc(t.close) + '">×</button>'
      + '<span class="musep-lbl">' + esc(t.label) + '</span>'
      + '<h2 id="musep-t">' + esc(t.title) + '</h2>'
      + '<div id="musep-d"><p class="musep-eve">' + esc(t.eve) + '</p><p>' + esc(t.what) + '</p></div>'
      + '<div class="musep-code"><span class="musep-cl">' + esc(t.code) + '</span>'
      + '<div class="musep-row"><b class="musep-c" id="musep-code">' + CODE + '</b>'
      + '<button class="musep-copy" type="button">' + esc(t.copy) + '</button></div>'
      + '<span class="musep-live" role="status" aria-live="polite"></span></div>'
      + '<p class="musep-how">' + esc(t.how) + '</p>'
      + '<a class="cta fill musep-cta" href="' + URL_JOIN + '" target="_blank" rel="noopener sponsored">' + esc(t.cta) + ' →</a>'
      + '<p class="musep-note">' + esc(t.note) + '</p>';
    document.body.appendChild(d);
    var copyBtn = d.querySelector('.musep-copy'), live = d.querySelector('.musep-live');
    function done() { copyBtn.textContent = t.copied; live.textContent = t.copied; gc('muse-popup-copy', 'Muse popup: kopiuj kod'); }
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = CODE; ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0'; d.appendChild(ta); ta.select();
      var ok = false; try { ok = document.execCommand('copy'); } catch (_) {}
      ta.remove(); copyBtn.focus(); if (ok) done();
    }
    copyBtn.addEventListener('click', function () {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(CODE).then(done, fallback);
      else fallback();
    });
    d.querySelector('.musep-cta').addEventListener('click', function () { gc('muse-popup-cta', 'Muse popup: przejście do Muse'); });
    d.querySelector('.musep-x').addEventListener('click', function () { d.close(); });
    d.addEventListener('click', function (e) {   // klik w tło
      if (e.target !== d) return;
      var r = d.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close();
    });
    d.addEventListener('close', function () {
      gc('muse-popup-close', 'Muse popup: zamknięte');
      d.remove();
      try { if (prev && prev.focus && prev !== document.body) prev.focus({ preventScroll: true }); } catch (_) {}
    });
    try { d.showModal(); } catch (_) { d.remove(); return; }
    gc('muse-popup-shown', 'Muse popup: pokazane');
  }
  function start() { setTimeout(open, DELAY); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
