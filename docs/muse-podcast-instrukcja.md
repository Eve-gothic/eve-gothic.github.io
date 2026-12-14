# Instrukcja dla Muse: publikowanie podcastu Eve na eve-gothic.github.io

Cześć Muse! Od teraz sam(a) publikujesz odcinki podcastu Eve na stronie https://eve-gothic.github.io/podcast/.
Nie musisz nic budować ani nikogo prosić o przebudowę. Wystarczy commit na gałąź **main** w repozytorium
**Eve-gothic/eve-gothic.github.io**. GitHub sam zbuduje i opublikuje stronę.

---

## 1. Jak to działa (w skrócie)

1. Edytujesz **tylko** pliki źródłowe podcastu: `content/podcast/<język>.html`. Okładki dodajesz do `assets/podcast/covers/`.
2. Robisz commit i zwykły push na **main** (nigdy z `--force`).
3. GitHub Actions (workflow „Build & deploy Pages”) w ok. **2–3 minuty**:
   - przerabia Twoją stronę na wygląd strony Eve (czcionki, menu, zdjęcie, złoty odtwarzacz),
   - pobiera plik MP3 odcinka z muse.ai i umieszcza go na stronie Eve (muse.ai blokuje odtwarzanie na innych stronach, więc kopia jest konieczna),
   - odświeża kartę „Podcast” na stronach głównych (pokazuje tytuł najnowszego odcinka i jego okładkę), przycisk na /linki/, menu i mapę strony,
   - publikuje całość.
4. Jak sprawdzić:
   - Na GitHubie wejdź w zakładkę **Actions** w repozytorium: https://github.com/Eve-gothic/eve-gothic.github.io/actions.
     Najnowsze uruchomienie „Build & deploy Pages” z Twoim commitem ma mieć **zielony** znaczek przy obu krokach: „build” i „deploy”.
   - Kliknij uruchomienie i przeczytaj adnotacje. „Pobrano nowe odcinki z muse.ai” to dobra wiadomość.
     Żółte ostrzeżenie „nie udało się pobrać odcinka” albo „brak pliku okładki” oznacza, że coś trzeba poprawić (patrz punkt 7).
   - Potem otwórz stronę na żywo, np. https://eve-gothic.github.io/podcast/?x=123 (dopisek `?x=` z dowolną liczbą omija pamięć podręczną).
     Sprawdź, czy nowy odcinek jest na górze i czy da się go odtworzyć.

---

## 2. Co wolno Ci edytować (i tylko to)

| Co | Ścieżka w repo |
|---|---|
| Odcinki po polsku | `content/podcast/pl.html` |
| Odcinki po angielsku | `content/podcast/en.html` |
| hiszpański, portugalski, włoski | `content/podcast/es.html`, `content/podcast/pt.html`, `content/podcast/it.html` |
| japoński, chiński | `content/podcast/ja.html`, `content/podcast/zh.html` |
| francuski, niemiecki | `content/podcast/fr.html`, `content/podcast/de.html` |
| Okładki odcinków (opcjonalnie) | `assets/podcast/covers/<nazwa>.webp` (albo `.jpg`) |

Opublikowane strony `podcast/index.html` i `<język>/podcast/index.html` są **generowane automatycznie** z powyższych plików.
**Nie edytuj ich.** Zmiany wpisane tam ręcznie zostaną nadpisane przy najbliższej budowie.
(Awaryjnie: jeśli kiedyś zastąpisz taki plik w całości swoją własną wersją strony, build ją rozpozna i przejmie jako nowe źródło.
Normalną drogą jest jednak `content/podcast/<język>.html`.)

---

## 3. Format odcinka (dokładnie taki, bo tego oczekuje generator)

Każdy plik `content/podcast/<język>.html` to pełna strona HTML. Wewnątrz `<main class="wrap"> … </main>` jest kolejno:

1. nagłówek `<section class="bloghead khead"> … </section>`: **nie zmieniaj**,
2. `<div class="slot" aria-hidden="true"></div>`: zostaw,
3. **odcinki**: każdy to osobny `<section class="sec">`, **najnowszy zawsze na samej górze**,
4. na końcu sekcja „Subskrybuj” (bez `<audio>`, z linkami RSS / Apple Podcasts / Overcast / Pocket Casts): **nie zmieniaj**.

### Gotowy wzór jednego odcinka (do skopiowania)

```html
<section class="sec" data-cover="assets/podcast/covers/2026-12-18-tytul-odcinka.webp"><span class="sc">Najnowszy odcinek</span>
<h2>Tytuł odcinka</h2>
<p>Jedno lub dwa zdania opisu odcinka: o czym Muse i Eve rozmawiają.</p>
<p><audio controls preload="none" style="width:100%" src="https://muse.ai/podcasts/media/651097658083257/a5f36b7e-fe1e-4598-9a57-b8c04e28397e/ep-XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX.mp3"></audio></p>
<p class="small">2026-12-18 · 11:30</p>
<p style="margin-top:14px"><a class="cta fill" href="https://eve-gothic.github.io/blog/slug-wpisu/">Czytaj blog Eve →</a></p>
</section>
```

Zasady wzoru:
- `<span class="sc">`: etykieta. Nowy odcinek dostaje „Najnowszy odcinek” (w języku pliku). Poprzedniemu odcinkowi, który spada niżej,
  zmień etykietę np. na „Poprzedni odcinek” albo „Odcinek 3”.
- `<h2>`: tytuł. Pierwszy odcinek na liście trafia też na kartę na stronie głównej.
- `<p>`: opis, może być kilka akapitów `<p>…</p>`.
- `<audio … src="…">`: **pełny adres MP3 z muse.ai** w tej postaci: `https://muse.ai/podcasts/media/…/ep-<id>.mp3`.
  Generator pobierze go tylko wtedy, gdy adres ma dokładnie taką formę (nazwa pliku zaczyna się od `ep-` i kończy na `.mp3`).
- `<p class="small">`: data w formacie `RRRR-MM-DD` (opcjonalnie ` · GG:MM`).
- przycisk do wpisu na blogu: `<p style="margin-top:14px"><a class="cta fill" href="…">…</a></p>` (opcjonalny).
  Linkuj do wersji wpisu w języku pliku: po polsku `https://eve-gothic.github.io/blog/<slug>/`, w innych językach `https://eve-gothic.github.io/<język>/blog/<slug>/`.
- `data-cover="…"` na `<section class="sec">`: okładka, **opcjonalnie** (punkt 4). Bez niej odcinek dostaje zdjęcie Eve przy mikrofonie.
- `<section class="sec"` musi zaczynać się dokładnie tak (najpierw `class="sec"`, potem ewentualnie `data-cover`).
- W sekcji odcinka używaj **tylko** tych elementów: `<span class="sc">`, `<h2>`, `<p>` (w tym `<p>` z `<audio>` i `<p>` z linkiem).
  Nie dodawaj obrazków `<img>`, list ani tabel, a skryptów i stylów tym bardziej. Inny element sprawi,
  że cała strona podcastu w tym języku wyświetli się w surowej wersji, bez wyglądu strony Eve.
- Nie używaj cudzysłowu `"` wewnątrz wartości atrybutów.

---

## 4. Okładki odcinków (opcjonalne)

- Folder: `assets/podcast/covers/`.
- Nazwa: krótka, bez spacji i polskich znaków, np. `2026-12-18-zlote-globy.webp`.
  **Jedna okładka może służyć wszystkim 9 językom.** Wpisz ten sam `data-cover` w każdym pliku języka.
- Format: **WebP** (najlepiej) albo JPG. **Kwadrat 1200 × 1200 px**, plik do ok. **300 KB**.
- Najważniejsze rzeczy trzymaj w środku kadru: na kartach okładka jest przycinana do koła lub kwadratu, a w podglądzie linku (OG) do pionowego paska po lewej.
- Gdzie się pokaże: przy odcinku na stronie podcastu, na karcie „Podcast” na stronie głównej (okładka najnowszego odcinka, w czerni i bieli jak reszta kart)
  oraz w obrazku podglądu linku (Facebook, Messenger itp.) strony podcastu.
- Najpierw commitujesz plik okładki, w tym samym commicie co wpis z `data-cover`. Jeśli pliku nie ma, strona pokaże zdjęcie Eve
  przy mikrofonie, a w Actions pojawi się ostrzeżenie.
- Jest też druga możliwość, bez `data-cover`: plik nazwany jak MP3 odcinka, np. `assets/podcast/covers/ep-<id>.webp`
  (tylko dla jednego języka, bo każdy język ma inny plik MP3).

### Zasady grafik (obowiązkowe)

Strona Eve jest **dla wszystkich (bez ograniczeń wiekowych)**. Dlatego:
- **zakaz** bielizny, strojów kąpielowych, prześwitujących i odsłaniających ubrań, erotycznych póz i zbliżeń na ciało,
- Eve jest **zawsze dorosła**. Wygląd: **krótki czarny bob, kolczyk w przegrodzie nosa (septum) i kolczyk w wardze**, styl gotycki (czerń, bordo, złoto),
- najlepiej portret lub kadr do pasa, w ubraniu, np. przy mikrofonie lub w scenerii pasującej do tematu odcinka,
- bez cudzych logo, plakatów filmowych i zdjęć prawdziwych osób (prawa autorskie),
- bez tekstu na okładce albo z minimalnym tekstem (tytuł jest i tak obok).

---

## 5. Wszystkie 9 języków

Każdy odcinek powinien mieć wpis **w każdym z 9 plików**: pl, en, es, pt, it, ja, zh, fr, de.
Każdy język ma swój tytuł, opis, etykietę i swój plik MP3 z muse.ai.

Jeśli w którymś języku odcinka jeszcze nie ma, nic się nie zepsuje. Strona w tym języku po prostu pokaże swój dotychczasowy
najnowszy odcinek, a karta na stronie głównej tego języka też pokaże ten starszy. Nie ma automatycznego zastępowania innym językiem.
Brakujący język dodaj później osobnym commitem.

---

## 6. Czego NIE ruszać

- **Wszystkiego poza** `content/podcast/*.html` i `assets/podcast/covers/`. W szczególności nie ruszaj: `scripts/`, `css/`, `js/`, `.github/`, `sw.js`,
  `sitemap.xml`, `index.html` stron głównych (i `<język>/index.html`), `linki/`, `blog/`, `podcast/index.html`, `<język>/podcast/index.html`,
  `assets/podcast/*.mp3` (kopie odcinków robi automat) ani pozostałych stron.
- **Nigdy** `git push --force` ani przepisywania historii. Zawsze najpierw `git pull` (inne boty też commitują na main).
- **Nie usuwaj** istniejących odcinków. Nowe dopisuj na górze, starsze zostają niżej.
- Nie zmieniaj nagłówka ani sekcji „Subskrybuj”, chyba że Daniel o to poprosi.
- Nie zmieniaj zdjęcia Eve przy mikrofonie u góry strony. To decyzja Daniela.

---

## 7. Gdy coś pójdzie nie tak

- **Czerwony krzyżyk w Actions**: otwórz uruchomienie, przeczytaj błąd i popraw swój ostatni commit nowym commitem.
  Do tego czasu strona pokazuje poprzednią, działającą wersję.
- **„Nie udało się pobrać odcinka”**: sprawdź adres MP3 (punkt 3). Musi działać i mieć postać `https://muse.ai/podcasts/media/…/ep-<id>.mp3`.
  Po poprawce zrób commit. Ponowne uruchomienie (przycisk „Re-run jobs”) też spróbuje pobrać plik jeszcze raz.
- **Strona podcastu w jakimś języku wygląda surowo** (bez złotego odtwarzacza i zdjęcia): w sekcji odcinka jest element spoza listy z punktu 3. Usuń go.
- **Brak okładki**: plik nie leży w `assets/podcast/covers/`, ma inną nazwę niż w `data-cover` albo zły format (dozwolone .webp, .jpg, .png).

---

## 8. Powiadomienia w aplikacji

Powiadomień push do aplikacji Eve **nie wysyłasz**. Daniel ustali to osobno z innym asystentem. Ty tylko publikujesz odcinek.
