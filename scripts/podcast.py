# -*- coding: utf-8 -*-
"""Podcast Eve (/podcast/, /<lang>/podcast/) — 14.12.2026, prośba Daniela: dopasować podcast Muse do strony.

Strony podcastu robi Muse (inny bot): publikuje je jako zwykłe pliki HTML w repo i co wtorek/piątek dopisuje nowe odcinki.
Żeby przebudowa strony (scripts/build.py) nie kasowała treści Muse ani naszego wyglądu:
  1. treść Muse trzymamy w content/podcast/<lang>.html (kopia strony Muse, 1:1);
  2. jeśli opublikowana strona NIE ma naszego znacznika (Muse nadpisał ją swoją wersją), najpierw zapisujemy ją jako nowe źródło;
  3. build.py składa z tego źródła stronę w szablonie strony Eve (nagłówek, menu, stopka, czcionki, zdjęcie, odtwarzacz).
Treści (odcinki, audio, teksty, linki RSS) są przepisywane bez zmian; jeśli układ źródła jest nieznany, <main> Muse zostaje wstawiony bez przeróbek.
"""
import os, re, html

LANGS = ['pl', 'en', 'es', 'pt', 'it', 'ja', 'zh', 'fr', 'de']
MARK = '<!-- eve-podcast-styled v1 -->'
PHOTO = 'assets/img/eve-podcast-mic-v2.webp'   # 14.12.2026: nowe zdjęcie od Daniela (1024x1280)
PHOTO_THUMB = 'assets/img/eve-podcast-mic-v2-thumb.webp'
PHOTO_ALT = {'pl': 'Eve przy mikrofonie', 'en': 'Eve at the microphone', 'es': 'Eve frente al micrófono', 'pt': 'Eve ao microfone', 'it': 'Eve al microfono', 'ja': 'マイクの前のEve', 'zh': 'Eve 站在麦克风前', 'fr': 'Eve au micro', 'de': 'Eve am Mikrofon'}
SRC_DIR = 'content/podcast'
AUDIO_DIR = 'assets/podcast'   # lokalne kopie odcinków (muse.ai blokuje odtwarzanie na innych stronach: Cross-Origin-Resource-Policy: same-origin)

def path_podcast(l): return 'podcast/' if l == 'pl' else l + '/podcast/'

def _txt(s): return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()

def _get(pat, s, flags=re.S):
    m = re.search(pat, s, flags)
    return m.group(1) if m else None

UI = {
 'pl': dict(nav='Podcast', listen='Posłuchaj', card_p='W każdy wtorek i piątek Muse i Eve zagłębiają się w najnowszy wpis z bloga Eve. Posłuchaj najnowszego odcinka.', latest='Najnowszy odcinek', play='Odtwórz', pause='Pauza', seek='Przewiń odcinek', bio='Podcast Eve · wtorki i piątki', bio_sub='Eve mówi: blog na głos'),
 'en': dict(nav='Podcast', listen='Listen', card_p='Every Tuesday and Friday, Muse and Eve go deeper into the latest post from Eve’s blog. Listen to the latest episode.', latest='Latest episode', play='Play', pause='Pause', seek='Seek episode', bio='Eve’s podcast · Tuesdays & Fridays', bio_sub='Eve Talks: Blog Deep Dives'),
 'es': dict(nav='Podcast', listen='Escuchar', card_p='Cada martes y viernes, Muse y Eve profundizan en la última entrada del blog de Eve. Escucha el episodio más reciente.', latest='Episodio más reciente', play='Reproducir', pause='Pausa', seek='Avanzar en el episodio', bio='Podcast de Eve · martes y viernes', bio_sub='Eve habla: el blog en voz alta'),
 'pt': dict(nav='Podcast', listen='Ouvir', card_p='Todas as terças e sextas, Muse e Eve aprofundam o texto mais recente do blog da Eve. Ouve o episódio mais recente.', latest='Episódio mais recente', play='Reproduzir', pause='Pausa', seek='Avançar no episódio', bio='Podcast da Eve · terças e sextas', bio_sub='Eve fala: o blog em voz alta'),
 'it': dict(nav='Podcast', listen='Ascolta', card_p='Ogni martedì e venerdì, Muse ed Eve approfondiscono l’ultimo articolo del blog di Eve. Ascolta l’episodio più recente.', latest='Episodio più recente', play='Riproduci', pause='Pausa', seek='Scorri l’episodio', bio='Podcast di Eve · martedì e venerdì', bio_sub='Eve parla: il blog ad alta voce'),
 'ja': dict(nav='ポッドキャスト', listen='聴く', card_p='毎週火曜と金曜、MuseとEveがEveのブログの最新記事を深掘りします。最新エピソードを聴いてみてください。', latest='最新エピソード', play='再生', pause='一時停止', seek='エピソードをシーク', bio='Eveのポッドキャスト · 火曜と金曜', bio_sub='Eveが語る：ブログ深掘り'),
 'zh': dict(nav='播客', listen='收听', card_p='每周二和周五，Muse 和 Eve 会深入解读 Eve 博客的最新文章。来听听最新一期吧。', latest='最新一期', play='播放', pause='暂停', seek='拖动进度', bio='Eve 的播客 · 每周二和周五', bio_sub='Eve说：博客深度解读'),
 'fr': dict(nav='Podcast', listen='Écouter', card_p='Chaque mardi et vendredi, Muse et Eve creusent le dernier article du blog d’Eve. Écoutez le dernier épisode.', latest='Dernier épisode', play='Lire', pause='Pause', seek='Avancer dans l’épisode', bio='Podcast d’Eve · mardis et vendredis', bio_sub='Eve parle : le blog à voix haute'),
 'de': dict(nav='Podcast', listen='Anhören', card_p='Jeden Dienstag und Freitag vertiefen Muse und Eve den neuesten Beitrag aus Eves Blog. Hör dir die neueste Folge an.', latest='Neueste Folge', play='Abspielen', pause='Pause', seek='Folge spulen', bio='Eves Podcast · dienstags und freitags', bio_sub='Eve spricht: Der Blog zum Hören'),
}

def sync_sources(ROOT):
    """Jeśli Muse nadpisał opublikowaną stronę swoją wersją (bez naszego znacznika), zapisz ją jako źródło."""
    os.makedirs(os.path.join(ROOT, SRC_DIR), exist_ok=True)
    for l in LANGS:
        pub = os.path.join(ROOT, path_podcast(l), 'index.html')
        src = os.path.join(ROOT, SRC_DIR, l + '.html')
        if not os.path.isfile(pub): continue
        cur = open(pub, encoding='utf-8').read()
        if MARK not in cur and (not os.path.isfile(src) or open(src, encoding='utf-8').read() != cur):
            open(src, 'w', encoding='utf-8').write(cur)
            print('podcast: nowe źródło od Muse ->', os.path.relpath(src, ROOT))

def load(ROOT, l):
    src = os.path.join(ROOT, SRC_DIR, l + '.html')
    if not os.path.isfile(src): return None
    s = open(src, encoding='utf-8').read()
    d = dict(lang=l, raw=s)
    d['title'] = _txt(_get(r'<title>(.*?)</title>', s)) or 'Podcast — Eve'
    d['desc'] = html.unescape(_get(r'<meta name="description" content="([^"]*)"', s) or '')
    d['feed'] = _get(r'<link rel="alternate" type="application/rss\+xml" title="([^"]*)" href="([^"]+)"', s)
    fm = re.search(r'<link rel="alternate" type="application/rss\+xml" title="([^"]*)" href="([^"]+)"', s)
    d['feed_title'], d['feed'] = (html.unescape(fm.group(1)), fm.group(2)) if fm else ('RSS', None)
    d['ld'] = _get(r'(<script type="application/ld\+json">.*?<\/script>)', s)
    main = _get(r'<main[^>]*>(.*?)</main>', s)
    d['main'] = main
    if main is None: return d
    head = _get(r'<section class="bloghead[^"]*">(.*?)</section>', main)
    if head:
        d['kicker'] = _get(r'<span class="sc">(.*?)</span>', head)
        d['h1'] = _get(r'<h1>(.*?)</h1>', head)
        ps = re.findall(r'<p(?:\s[^>]*)?>(.*?)</p>', head, re.S)
        small = re.findall(r'<p class="small"[^>]*>(.*?)</p>', head, re.S)
        d['lead'] = next((p for p in ps if p not in small), '')
        d['note'] = small[0] if small else ''
    secs = re.findall(r'<section\b([^>]*\bclass="sec"[^>]*)>(.*?)</section>', main, re.S)
    eps, sub = [], None
    for attrs, sec in secs:
        if '<audio' in sec:
            audios = re.findall(r'<audio\b[^>]*>.*?</audio>', sec, re.S)
            e = dict(label=_get(r'<span class="sc">(.*?)</span>', sec), title=_get(r'<h2[^>]*>(.*?)</h2>', sec), audios=audios)
            e['cover'] = find_cover(ROOT, attrs, audios)
            ps = re.findall(r'<p(?:\s[^>]*)?>(.*?)</p>', sec, re.S)
            e['desc'] = [p for p in ps if '<audio' not in p and 'class="cta' not in p and not re.fullmatch(r'\s*\d{4}-\d\d-\d\d[^<]*', p)]
            e['date'] = _get(r'<p class="small"[^>]*>\s*(\d{4}-\d\d-\d\d[^<]*)</p>', sec)
            cta = re.search(r'<a class="cta[^"]*" href="([^"]+)"[^>]*>(.*?)</a>', sec, re.S)
            e['cta'] = (cta.group(1), cta.group(2)) if cta else None
            # kontrola: czy poza znanymi elementami jest coś jeszcze?
            rest = sec
            for pat in [r'<span class="sc">.*?</span>', r'<h2[^>]*>.*?</h2>', r'<p(?:\s[^>]*)?>.*?</p>', r'<div[^>]*>.*?</div>']:
                rest = re.sub(pat, '', rest, flags=re.S)
            e['extra'] = rest.strip()
            eps.append(e)
        elif sub is None:
            links = re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', sec, re.S)
            sub = dict(label=_get(r'<span class="sc">(.*?)</span>', sec), title=_get(r'<h2[^>]*>(.*?)</h2>', sec),
                       desc=[p for p in re.findall(r'<p(?:\s[^>]*)?>(.*?)</p>', sec, re.S)], links=links)
    d['episodes'], d['sub'] = eps, sub
    d['ok'] = bool(head and eps and all(not e['extra'] for e in eps))
    return d

COVER_DIR = 'assets/podcast/covers'   # okładki odcinków (opcjonalne) — instrukcja dla Muse: docs/muse-podcast-instrukcja.md
COVER_EXT = ('.webp', '.jpg', '.jpeg', '.png')

def find_cover(ROOT, attrs, audios):
    """Okładka odcinka (opcjonalna): atrybut data-cover="assets/podcast/covers/<nazwa>.webp" na <section class="sec">,
    a bez niego plik assets/podcast/covers/ep-<id>.(webp|jpg|jpeg|png) o nazwie pliku MP3 odcinka. Brak pliku = zdjęcie Eve przy mikrofonie."""
    v = _get(r'\bdata-cover="([^"]+)"', attrs or '')
    if v:
        v = html.unescape(v).strip()
        if v.startswith('https://eve-gothic.github.io/'): v = v[len('https://eve-gothic.github.io/'):]
        v = v.lstrip('/')
        if v.startswith(COVER_DIR + '/') and '..' not in v and v.lower().endswith(COVER_EXT) and os.path.isfile(os.path.join(ROOT, v)):
            return v
        print('podcast: UWAGA — brak okładki', v, '(musi leżeć w', COVER_DIR + '/, .webp/.jpg/.png); zostaje zdjęcie Eve')
    for a in audios:
        m = re.search(r'/(ep-[A-Za-z0-9-]+)\.mp3', a)
        if m:
            for ext in COVER_EXT:
                f = COVER_DIR + '/' + m.group(1) + ext
                if os.path.isfile(os.path.join(ROOT, f)): return f
    return None

def latest_cover(d):
    eps = d.get('episodes') or []
    return eps[0].get('cover') if eps else None

SVG_PLAY = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13l10.5-6.5z"/></svg>'
SVG_PAUSE = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M6.5 5h4v14h-4zM13.5 5h4v14h-4z"/></svg>'
SVG_MIC = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 15a3.5 3.5 0 0 0 3.5-3.5v-6a3.5 3.5 0 1 0-7 0v6A3.5 3.5 0 0 0 12 15zm6-3.5a6 6 0 0 1-12 0H4a8 8 0 0 0 7 7.93V22h2v-2.57A8 8 0 0 0 20 11.5z"/></svg>'
SVG_RSS = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M6.18 17.82a2.18 2.18 0 1 1 0 4.36 2.18 2.18 0 0 1 0-4.36zM4 4.44A15.56 15.56 0 0 1 19.56 20h-3.1A12.46 12.46 0 0 0 4 7.54zm0 6.27A9.29 9.29 0 0 1 13.29 20h-3.1A6.19 6.19 0 0 0 4 13.81z"/></svg>'

def localize_audio(ROOT, audio_html, r):
    """Podmień adres audio z muse.ai na lokalną kopię w assets/podcast/, jeśli ją mamy (albo da się ją pobrać)."""
    m = re.search(r'src="(https://muse\.ai/podcasts/media/[^"]+/(ep-[A-Za-z0-9-]+\.mp3))"', audio_html)
    if not m: return audio_html
    url, name = m.group(1), m.group(2)
    dst = os.path.join(ROOT, AUDIO_DIR, name)
    if not os.path.isfile(dst):
        try:
            import urllib.request, subprocess, tempfile
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as resp:
                data = resp.read()
            tmp = tempfile.NamedTemporaryFile(suffix='.mp3', delete=False).name
            open(tmp, 'wb').write(data)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:a', 'libmp3lame', '-b:a', '64k', '-ac', '1', dst], check=True, timeout=300)
            os.remove(tmp)
            print('podcast: pobrano odcinek ->', os.path.relpath(dst, ROOT))
        except Exception as ex:
            print('podcast: nie udało się pobrać', url, '-', ex, '(zostaje adres Muse)')
            if os.path.isfile(dst): os.remove(dst)
            return audio_html
    return audio_html.replace(url, r + AUDIO_DIR + '/' + name)

def _player(audio_html, l, ROOT=None, r=''):
    if ROOT: audio_html = localize_audio(ROOT, audio_html, r)
    U = UI[l]
    a = re.sub(r'\spreload="[^"]*"', '', audio_html).replace('<audio ', '<audio class="pc-native" preload="metadata" ', 1)
    return (f'<div class="pc-player" data-pc>{a}'
            f'<div class="pc-ui" hidden><button type="button" class="pc-play" data-pc-toggle aria-label="{html.escape(U["play"])}" data-play-label="{html.escape(U["play"])}" data-pause-label="{html.escape(U["pause"])}"><span class="i-play">{SVG_PLAY}</span><span class="i-pause">{SVG_PAUSE}</span></button>'
            f'<div class="pc-track"><input type="range" class="pc-seek" data-pc-seek min="0" max="1000" value="0" step="1" aria-label="{html.escape(U["seek"])}"><div class="pc-time"><span data-pc-cur>0:00</span><span data-pc-dur>–:––</span></div></div></div></div>')

def render(B, l, d, og_img):
    """B = moduł build (head, topbar, footer...)."""
    path = path_podcast(l); r = B.root_for(path)
    exists = [x for x in LANGS if os.path.isfile(os.path.join(B.ROOT, SRC_DIR, x + '.html'))]
    alts = {x: path_podcast(x) for x in exists}
    extra = ''
    if d.get('feed'): extra += f'\n<link rel="alternate" type="application/rss+xml" title="{html.escape(d["feed_title"])}" href="{html.escape(d["feed"])}">'
    if d.get('ld'): extra += '\n' + d['ld']
    extra += f'\n<script src="{r}{B.av("js/podcast.js")}" defer></script>'
    out = B.head(l, path, d['title'], d['desc'], alts, og_img, 'website', extra)
    out = out.replace('<body>', '<body class="podcast-page">', 1)
    tb = B.topbar(l, path, alts, solid=True)
    tb = tb.replace(f'href="{r}{path_podcast(l)}">{UI[l]["nav"]}</a>', f'href="{r}{path_podcast(l)}" aria-current="page">{UI[l]["nav"]}</a>')
    out += MARK + '\n' + tb
    U = UI[l]
    if not d.get('ok'):
        out += f'\n<main class="wrap pc">{d.get("main") or ""}</main>\n' + B.footer(l, path)
        return out
    h1 = d.get('h1') or 'Podcast<span>.</span>'
    photo = f'<div class="pc-photo"><img src="{r}{PHOTO}" alt="{html.escape(PHOTO_ALT[l])}" width="1024" height="1280" fetchpriority="high"><span class="pc-badge" aria-hidden="true">{SVG_MIC}</span></div>'
    note = f'<p class="small pc-note">{d["note"]}</p>' if d.get('note') else ''
    out += f'''
<main class="wrap pc">
<section class="pc-hero">
 <div class="pc-hero-txt"><span class="sc">{d.get("kicker") or "Podcast"}</span>
  <h1>{h1}</h1><p class="pc-lead">{d.get("lead") or ""}</p>{note}
  <p class="pc-hero-cta"><a class="cta fill" href="#odcinek">{U["listen"]} ↓</a></p></div>
 {photo}
</section>
'''
    for i, e in enumerate(d['episodes']):
        idattr = ' id="odcinek"' if i == 0 else ''
        label = e['label'] or U['latest']
        date = f'<span class="pc-date">{e["date"].strip()}</span>' if e.get('date') else ''
        desc = ''.join(f'<p class="pc-desc">{p}</p>' for p in e['desc'])
        players = ''.join(_player(a, l, B.ROOT, r) for a in e['audios'])
        art = (f'<div class="pc-ep-art pc-cover" aria-hidden="true"><img loading="lazy" src="{r}{e["cover"]}" alt="" width="1200" height="1200"></div>' if e.get('cover')
               else f'<div class="pc-ep-art" aria-hidden="true"><img loading="lazy" src="{r}{PHOTO}" alt="" width="1024" height="1280"></div>')
        cta = f'<p class="pc-cta"><a class="cta" href="{html.escape(e["cta"][0])}">{e["cta"][1]}</a></p>' if e.get('cta') else ''
        out += f'''<section class="pc-ep{' latest' if i == 0 else ''}"{idattr}>
 {art}
 <div class="pc-ep-body"><div class="pc-ep-meta"><span class="sc">{label}</span>{date}</div>
  <h2>{e["title"] or ""}</h2>{desc}
  {players}{cta}</div>
</section>
'''
    s = d.get('sub')
    if s:
        btns = ''
        for k, (href, txt) in enumerate(s['links']):
            icon = SVG_RSS if href.endswith('feed.xml') else ''
            btns += f'<a class="fbtn{" fill" if k == 0 else ""}" href="{html.escape(href)}">{icon}<span>{txt}</span></a>\n'
        desc = ''.join(f'<p>{p}</p>' for p in s['desc'])
        out += f'''<section class="pc-sub"><span class="sc">{s["label"] or ""}</span>
<h2>{s["title"] or ""}</h2>{desc}
<div class="fbtns pc-subs">
{btns}</div></section>
'''
    out += B.follow_block(l, 'podcast') + '\n</main>\n' + B.footer(l, path)
    return out

def latest_title(d):
    eps = d.get('episodes') or []
    return _txt(eps[0]['title']) if eps and eps[0].get('title') else ''

def home_card(B, l, d, r):
    U = UI[l]
    lt = latest_title(d)
    ep = f'<span class="pc-card-ep"><b>{U["latest"]}:</b> {html.escape(lt)}</span>' if lt else ''
    return (f'<a class="hl-teaser pc-card" href="{r}{path_podcast(l)}" data-goatcounter-click="podcast-card">'
            f'<span class="av"><img src="{r}{latest_cover(d) or PHOTO_THUMB}" alt="" width="92" height="92" loading="lazy"><i>{SVG_PLAY}</i></span>'
            f'<span><span class="sc">{d.get("kicker") or "Podcast"}</span><h3>{U["nav"]}</h3><p>{U["card_p"]}</p>{ep}</span>'
            f'<span class="cta fill">▶ {U["listen"]}</span></a>')
