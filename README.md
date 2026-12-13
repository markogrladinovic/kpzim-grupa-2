# Niti

**Grupa 2** · Sara Barbarić, Marko Grladinović, Patrick Lihtenvalner i Dorian Mikulan  
Kreativno programiranje za interaktivne medije · 2026./2027. · KT2

![Tri vrpce mijenjaju oblik dok pokazivač prolazi među nitima](dokumentacija/pregled.gif)

## Ukratko

Niti su interaktivni generator pozadina. Prijeđi mišem kroz vrpce, zaustavi pokret kad ti se svidi kompozicija i spremi je kao PNG.

## Kako pokrenuti

1. Preuzmi cijeli repozitorij preko **Code → Download ZIP** i raspakiraj ga u mapu u koju možeš spremati datoteke.
2. U Thonnyju prema uputama kolegija postavi py5 i odaberi **Imported mode for py5**. Koristi Python 3.14.4 i py5 0.10.12a0. Potrebni su i Java 17 ili novija, NumPy i Pillow. NumPy i Pillow dolaze s instalacijom py5.
3. Otvori samo `main.py` i pritisni **F5**. Svih pet datoteka s nastavkom `.py` mora ostati u istoj mapi.
4. Pomakni miš preko vrpce. Klikni u prozor skice ako tipke ne reagiraju, pa pritisni **H** za panel.

Za rad nakon instalacije dovoljne su lokalne datoteke. Program sam crta svaki kadar pa mu ne trebaju vanjske slike, fontovi ni mapa `data/`.

## Upute za korištenje

| Radnja | Učinak |
|---|---|
| Pomak miša preko niti | Niti se lokalno razmiču. Brži pokret povećava područje i jačinu odmaka. |
| Odmak miša od vrpce | Niti se postupno vraćaju na svoju putanju. |
| H | Prikazuje ili skriva panel u gornjem desnom kutu. |
| Povlačenje klizača | Mijenja brzinu valova ili jačinu odmaka od miša. |
| 1, 2, 3, 4 ili klik na uzorak | Odabire paletu Nebula, Aurora, Solar ili Monochrome. |
| Razmaknica | Zaustavlja i nastavlja animaciju. Paletu možeš promijeniti i na zaustavljenom kadru. |
| R | Generira novi raspored vrpci. |
| S | Sprema PNG od 1280 × 720 px u mapu `izvoz/` uz program. Pokazivač i panel izostaju iz slike. |

## Ideja i proces

Na [prvoj skici](dokumentacija/skica.jpg) zavoj jedne vrpce pratio je pokazivač. Nakon razgovora na KT1 istražili smo kako bi izgledao prolazak rukom kroz vodu. Zato miš razmiče samo obližnje niti, a brzina pokreta određuje koliko će se jako razmaknuti. Tri vrpce gibaju se različitim brzinama i presijecaju se pa se dojam dubine mijenja i kad miš miruje. Na strmim dijelovima krivulje dodali smo međutočke kako se tanke linije ne bi prekidale.

## Tehnički opis

Python 3.14.4, py5 0.10.12a0 u načinu Imported Mode, NumPy i Pillow.

- `main.py` povezuje animaciju, unos mišem, tipke i kontrolni panel.
- `ribbon.py` izračunava valovite putanje za 40, 30 i 20 niti. Catmull-Rom interpolacija povezuje susjedne kontrolne točke.
- `motion.py` računa otklon svake točke te povratak pomoću opruge i prigušenja.
- `colors.py` računa boje i zbraja svjetlost na presjecima. Zamućena kopija manje rezolucije daje sjaj.
- `export.py` čuva stanje pauze i sprema čisti kadar s vremenom spremanja u nazivu.

**Ograničenja KT2.** Pregled i PNG imaju 1280 × 720 px. Brzina prikaza ovisi o računalu. Program se izvodi u prozoru. Za završnu izvedbu planiramo izvoz u 2560 × 1440 px i finiju kontrolu boja.

**Provjera.** Kôd je prošao provjeru parsera za Imported Mode. Izračun kadrova, reakciju na simulirani miš, tipke, klizače i zapis PNG-a provjerili smo automatizirano bez grafičkog prozora. GIF prikazuje kadrove iz tog izračuna sa simuliranim prolaskom pokazivača. Slijedi provjera rada u Thonnyju na drugom računalu.

## Podjela rada

Dogovorena područja odgovornosti za razvoj i provjeru prototipa.

| Član grupe | Područje | Modul |
|---|---|---|
| Patrick Lihtenvalner | Oblik, broj i razmak niti | `ribbon.py` |
| Marko Grladinović | Interakcija mišem i povratak niti | `motion.py` |
| Dorian Mikulan | Palete, svjetlina i sjaj | `colors.py` |
| Sara Barbarić | Pauziranje, pregled i spremanje kadra | `export.py` |

## Izvori, licence i atribucija

- [Processing, Curves](https://processing.org/tutorials/curves/) i [Daniel Shiffman, The Nature of Code, poglavlje 3](https://natureofcode.com/oscillation/) poslužili su kao reference za krivulje i prigušeno gibanje.
- [py5, Imported Mode](https://py5coding.org/content/py5_modes.html) i [set_np_pixels](https://py5coding.org/reference/sketch_set_np_pixels.html) opisuju pokretanje i prikaz izračunanog kadra.
- Biblioteke se instaliraju zasebno. [py5](https://github.com/py5coding/py5) koristi LGPL-2.1, [NumPy](https://numpy.org/doc/stable/license.html) BSD-3-Clause, a [Pillow](https://pillow.readthedocs.io/en/stable/about.html#license) licencu MIT-CMU.
- Skica KT1 izrađena je uz ChatGPT prema opisu projekta. GIF je generiran iz prototipa.

## Korištenje AI alata

Grupa je odabrala ideju i podijelila zaduženja. Marko je razradio izgled vrpci i odabrao odmicanje niti od miša. ChatGPT (Codex) izradio je početnu implementaciju modula, automatizirane provjere, GIF i nacrt dokumentacije na temelju tih odluka.

## Licenca ovog rada

Grupa će odabrati licencu prije završne objave.
