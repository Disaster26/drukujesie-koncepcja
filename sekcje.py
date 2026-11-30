# wspólne sekcje: FAQ, mapa miast, blog
import json, math, html

STYLE = '''
/* FAQ */
.faq{background:#fff}
.faq-uk{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(28px,5vw,96px);align-items:start}
.faq-uk .glowa{display:block;margin:0;position:sticky;top:calc(var(--hh) + 24px)}
.faq-uk .glowa p{margin-top:14px}
.faq-uk .glowa a{color:var(--nieb2);font-weight:700}
.faq-l{border-top:1px solid var(--linia)}
.faq-l details{border-bottom:1px solid var(--linia)}
.faq-l summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:20px 0;font:700 clamp(17px,1.25vw,20px)/1.3 "Saira",sans-serif;color:var(--gran)}
.faq-l summary::-webkit-details-marker{display:none}
.faq-l summary::after{content:"";flex:none;width:12px;height:12px;border:2px solid var(--nieb);border-radius:50%;transition:background .15s}
.faq-l details[open] summary::after{background:var(--nieb)}
.faq-l summary:hover{color:var(--nieb2)}
.faq-l summary:focus-visible{outline:2px solid var(--nieb);outline-offset:4px}
.faq-l details p{margin:0 0 22px;color:var(--tekst2);font-size:16.5px;max-width:760px}
/* mapa miast */
.miasta{background:var(--szary)}
.miasta-uk{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,6fr);gap:clamp(28px,5vw,96px);align-items:center}
.pl-mapa{position:relative;max-width:640px;width:100%;margin:0 auto}
.pl-mapa img,.pl-mapa svg{display:block;width:100%;height:auto}
.pl-mapa svg{position:absolute;inset:0}
.pl-mapa circle{fill:#fff;stroke:var(--nieb);stroke-width:3}
.pl-mapa .baza circle{fill:var(--nieb);stroke:var(--gran)}
.pl-mapa text{font:600 15px "Archivo",sans-serif;fill:var(--gran);paint-order:stroke;stroke:#DCE8EF;stroke-width:4px;stroke-linejoin:round}
.pl-mapa .baza text{font-weight:800;font-size:16px}
.miasta-tx h2{font-size:clamp(28px,2.6vw,44px)}
.miasta-tx>p{margin-top:16px;color:var(--tekst2);font-size:17px;max-width:620px}
.miasta-l{list-style:none;margin:24px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.miasta-l li{font:600 15px/1 "Archivo",sans-serif;color:var(--gran);background:#fff;border:1px solid #CDD7DE;padding:10px 13px}
.miasta-l li a{color:var(--nieb2);text-decoration:none}
.miasta-l li.ma{border-color:var(--nieb);box-shadow:inset 0 0 0 1px var(--nieb)}
.miasta-l li.ma a:hover{text-decoration:underline}
.miasta-pk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:28px;border-top:1px solid #CDD7DE}
.miasta-pk div{padding:16px 16px 0 0}
.miasta-pk div+div{padding-left:16px;border-left:1px solid #CDD7DE}
.miasta-pk b{display:block;font:780 24px/1.1 "Saira",sans-serif;color:var(--gran)}
.miasta-pk span{font-size:14px;color:var(--tekst2)}
/* blog */
.blog-s{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.wpis{display:flex;flex-direction:column;background:#fff;border:1px solid var(--linia);text-decoration:none;color:inherit;transition:border-color .15s}
.wpis:hover{border-color:var(--nieb)}
.wpis figure{margin:0;aspect-ratio:16/9;overflow:hidden;background:var(--tlo-prod)}
.wpis img{width:100%;height:100%;object-fit:cover}
.wpis div{padding:20px 22px 24px;display:flex;flex-direction:column;gap:10px;flex:1}
.wpis small{font:600 13px/1 "Archivo",sans-serif;color:var(--nieb2);text-transform:uppercase;letter-spacing:.06em}
.wpis h3{font-size:21px;line-height:1.25;color:var(--gran)}
.wpis p{color:var(--tekst2);font-size:15.5px}
.wpis em{margin-top:auto;font-style:normal;font-weight:700;color:var(--gran);font-size:15px}
.blog-lin{border-top:1px solid var(--linia)}
.blog-w{margin-top:28px}
.blog-w a{font-weight:700;color:var(--nieb2)}
@media (max-width:1180px){
 .faq-uk,.miasta-uk{grid-template-columns:minmax(0,1fr)}
 .faq-uk .glowa{position:static}
 .blog-s{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:760px){
 .blog-s{grid-template-columns:minmax(0,1fr);gap:18px}
 .pl-mapa text{font-size:17px}
 .pl-mapa .baza text{font-size:18px}
 .miasta-pk b{font-size:20px}
 .miasta-pk div+div{padding-left:10px}
 .miasta-pk div{padding-right:10px}
}
'''

# projekcja zgodna z img/polska.svg (viewBox 0 0 600 558)
_k = math.cos(math.radians(52)); _X0, _X1, _Y1 = 14.0, 24.3, 54.9
_sc = 600 / ((_X1 - _X0) * _k)
def _P(lon, lat): return ((lon - _X0) * _k * _sc, (_Y1 - lat) * _sc)

# miasta z obecnych podstron drukujesie.pl: nazwa, lon, lat, strona etykiety (r/l), slug
MIASTA = [('Szczecin',14.55,53.43,'r','szczecin'),('Gdańsk',18.65,54.35,'r','gdansk'),('Olsztyn',20.48,53.78,'r','olsztyn'),
 ('Białystok',23.16,53.13,'l','bialystok'),('Bydgoszcz',18.01,53.12,'l','bydgoszcz'),('Toruń',18.60,53.01,'r','torun'),
 ('Gorzów Wlkp.',15.24,52.73,'r','gorzow-wielkopolski'),('Poznań',16.93,52.41,'r','poznan'),('Warszawa',21.01,52.23,'r','warszawa'),
 ('Zielona Góra',15.51,51.94,'d','zielona-gora'),('Łódź',19.46,51.76,'r','lodz'),('Lublin',22.57,51.25,'l','lublin'),
 ('Wrocław',17.04,51.11,'l','wroclaw'),('Kielce',20.63,50.87,'r','kielce'),('Opole',17.93,50.67,'r','opole'),
 ('Katowice',19.02,50.26,'l','katowice'),('Kraków',19.94,50.06,'r','krakow'),('Rzeszów',22.00,50.04,'r','rzeszow')]
BAZA = ('Pogorzela', 17.20, 51.82)
STRONY = {'poznan': 'drukarnia-internetowa-poznan.html'}

def mapa_svg():
    g = []
    for n, lo, la, st, _ in MIASTA:
        x, y = _P(lo, la)
        tx, ty, an = {'r': (x + 12, y + 5, 'start'), 'l': (x - 12, y + 5, 'end'), 'd': (x, y + 25, 'middle')}[st]
        g.append(f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="6"/><text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{an}">{n}</text></g>')
    x, y = _P(BAZA[1], BAZA[2])
    g.append(f'<g class="baza"><circle cx="{x:.1f}" cy="{y:.1f}" r="8"/><text x="{x+13:.1f}" y="{y-12:.1f}">{BAZA[0]}: drukarnia</text></g>')
    return ('<div class="pl-mapa"><img src="img/polska.svg" alt="" width="600" height="558" loading="lazy">'
            '<svg viewBox="0 0 600 558" role="img" aria-label="Mapa Polski z miastami, do których wysyłamy wydruki">' + ''.join(g) + '</svg></div>')

def miasta(tytul, wstep, fraza, zaznacz=None):
    li = []
    for n, *_r, slug in MIASTA:
        if slug in STRONY and slug != zaznacz:
            li.append(f'<li class="ma"><a href="{STRONY[slug]}">{fraza} {n}</a></li>')
        else:
            li.append(f'<li>{fraza} {n}</li>')
    return f'''<section class="sek miasta" id="miasta" aria-labelledby="h-mia">
 <div class="wrap miasta-uk">
  {mapa_svg()}
  <div class="miasta-tx">
   <h2 id="h-mia">{tytul}</h2>
   <p>{wstep}</p>
   <ul class="miasta-l">{''.join(li)}</ul>
   <div class="miasta-pk"><div><b>0 zł</b><span>dostawa kurierem lub do Paczkomatu</span></div><div><b>3 dni</b><span>robocze do wysyłki ulotek</span></div><div><b>24 h</b><span>ekspres dla wybranych produktów</span></div></div>
  </div>
 </div>
</section>'''

def faq(pytania, tytul, wstep, id_='faq'):
    det = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(pytania))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in pytania]}
    return f'''<section class="sek faq" id="{id_}" aria-labelledby="h-{id_}">
 <div class="wrap faq-uk">
  <div class="glowa"><h2 id="h-{id_}">{tytul}</h2><p>{wstep}</p></div>
  <div class="faq-l">{det}</div>
 </div>
 <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</section>'''

def blog(wpisy, tytul, wstep, klasa=''):
    k = ''.join(f'<article class="wpis"><figure><img src="img/{img}" width="800" height="600" loading="lazy" decoding="async" alt=""></figure>'
                f'<div><small>{kat}</small><h3>{t}</h3><p>{o}</p><em>{czas}</em></div></article>' for img, kat, t, o, czas in wpisy)
    return f'''<section class="sek {klasa}" id="blog" aria-labelledby="h-blog">
 <div class="wrap">
  <div class="glowa"><h2 id="h-blog">{tytul}</h2><p>{wstep}</p></div>
  <div class="blog-s">{k}</div>
 </div>
</section>'''

FAQ_ULOTKI = [
 ('Ile kosztuje druk ulotek?', 'Cena zależy od formatu, papieru, zadruku, foliowania i nakładu. Konfigurator powyżej pokazuje kwotę netto i brutto dla każdego nakładu od razu po wybraniu parametrów. Przykładowo 50 ulotek A6 na kredzie matowej 350 g z zadrukiem jednostronnym kosztuje 62,68 zł brutto, z dostawą.'),
 ('Jaki papier wybrać na ulotki?', 'Do rozdawania na ulicy i do skrzynek wystarczy kreda 135-170 g: jest lekka i tania przy dużych nakładach. Ulotki, które mają zostać na dłużej, jak cenniki czy menu, warto drukować na kredzie 250-350 g, najlepiej z folią mat lub soft touch.'),
 ('Ile trwa realizacja zamówienia?', 'Ulotki wysyłamy w 3 dni robocze od opłacenia zamówienia i akceptacji pliku. Zamówienia złożone po godzinie 11:00 liczymy od kolejnego dnia roboczego. Szacowaną datę wysyłki widać w podsumowaniu zamówienia.'),
 ('Ile kosztuje dostawa?', 'Dostawa kurierem lub do Paczkomatu jest darmowa na terenie całej Polski, niezależnie od wielkości zamówienia.'),
 ('Jak przygotować plik do druku?', 'Najlepiej jako PDF w skali 1:1, 300 dpi, w kolorach CMYK, ze spadem 2 mm z każdej strony i ważnymi elementami co najmniej 5 mm od linii cięcia. Szczegóły są w zakładce "Przygotowanie pliku".'),
 ('Czy sprawdzacie plik przed drukiem?', 'Tak, każdy plik bezpłatnie sprawdzamy przed drukiem. Jeśli coś wymaga poprawy, na przykład brakuje spadów albo zdjęcia mają za niską rozdzielczość, dajemy znać przed uruchomieniem produkcji.'),
 ('Nie mam projektu ulotki. Co zrobić?', 'Przy zamówieniu zaznacz, że potrzebujesz projektu. Nasz grafik przygotuje ulotkę na podstawie Twoich materiałów, a wycenę projektu podamy po kontakcie.'),
 ('Czy mogę zamówić więcej niż 1000 sztuk?', 'Tak. Większe nakłady i nietypowe formaty wyceniamy indywidualnie: wystarczy napisać na kontakt@drukujesie.pl albo zadzwonić pod numer +48 731 977 433.'),
]

FAQ_GLOWNA = [
 ('Jak złożyć zamówienie?', 'Wybierz produkt, ustaw parametry i nakład, a cena przeliczy się od razu. Potem wgraj plik do druku albo zaznacz, że potrzebujesz projektu, i opłać zamówienie online.'),
 ('Ile kosztuje dostawa?', 'Dostawa kurierem lub do Paczkomatu jest darmowa na terenie całej Polski.'),
 ('Jak szybko wysyłacie zamówienia?', 'Termin wysyłki widać na karcie każdego produktu. Większość produktów wysyłamy w kilka dni roboczych, a wybrane produkty także w ekspresie 24 h.'),
 ('Czy sprawdzacie pliki przed drukiem?', 'Tak, każdy plik bezpłatnie sprawdzamy przed drukiem i dajemy znać, jeśli coś trzeba poprawić.'),
 ('Czy przygotujecie projekt?', 'Tak, nasi graficy zaprojektują ulotkę, wizytówkę, kalendarz czy baner na podstawie Twoich materiałów.'),
 ('Czy macie rabaty dla agencji reklamowych?', 'Tak, dla agencji i stałych klientów mamy indywidualne rabaty. Szczegóły w sekcji "Dla agencji".'),
]

BLOG_ULOTKI = [
 ('ulotki-g1.webp', 'Poradnik', 'Jak przygotować ulotkę do druku: spady, CMYK i 300 dpi', 'Najczęstsze błędy w plikach i krótka lista kontrolna przed wysłaniem projektu do drukarni.', '5 min czytania'),
 ('ulotki-g2.webp', 'Papier i wykończenie', 'Jaki papier na ulotki: 135 g, 170 g czy 350 g?', 'Kiedy wystarczy cienka kreda, a kiedy warto dopłacić do grubszego papieru i folii soft touch.', '4 min czytania'),
 ('ulotki-g3.webp', 'Marketing', 'Ulotka A6 czy DL? Format dobrany do akcji promocyjnej', 'Który format sprawdzi się na targach, w paczce z zamówieniem, a który przy otwarciu lokalu.', '4 min czytania'),
]
BLOG_GLOWNA = [
 ('kostki-1200.webp', 'Kostki mikrofonowe', 'Kostki mikrofonowe z logo: jak wybrać rozmiar i kolor', 'Na co zwrócić uwagę, zamawiając kostki dla radia, telewizji albo na konferencję.', '5 min czytania'),
 ('kalendarz-trojdzielny-800.webp', 'Kalendarze', 'Ranking kalendarzy firmowych na 2027 rok', 'Trójdzielne, jednodzielne, książkowe i spiralowane: który kalendarz dla kogo.', '6 min czytania'),
 ('ulotki-g1.webp', 'Poradnik', 'Jak przygotować ulotkę do druku: spady, CMYK i 300 dpi', 'Najczęstsze błędy w plikach i krótka lista kontrolna przed wysłaniem projektu do drukarni.', '5 min czytania'),
]
