# Archivio post Instagram @crudiluca

Ogni post viene creato solo dopo il via libera di Luca e archiviato qui, nel ramo `proposte/post-2026-11-20`.

## Struttura
- `post-AAAA-MM/` — una cartella per mese (es. `post-2026-11`, `post-2026-12`)
  - `NN_tema.png` oppure `NN_tema_1.png … NN_tema_N.png` (caroselli), 1080×1350
  - `didascalia_NN_tema.txt` — testo, fonti, hashtag, data di pubblicazione
  - `build_*.py` — script che rigenera le grafiche (Playwright, font Crimson Text e Inter)
- `2026/` — post pubblicati prima di questo archivio (001–005)
- `strumenti/build_reel.py` — trasforma le grafiche 1080×1350 di un post in un Reel verticale 1080×1920 (zoom lento, dissolvenze, traccia audio muta; musica aggiunta da Metricool) più copertina. Dal 27/11/2026 i Reel si archiviano come `NN_tema_reel.mp4` e `NN_tema_reel_cover.jpg` nella cartella del mese.

## Indice
| N. | Data pubblicazione | Tema | File |
|---|---|---|---|
| 006 | 26/11/2026 | Carter 1922, la porta sigillata (carosello 3: grafica + 2 foto Burton) | post-2026-11/06_carter.png, 06_carter_2.png, 06_carter_3.png |
| 007 | 20/11/2026 (extra) | Voyager 1 a un giorno-luce | post-2026-11/07_voyager.png |
| 008 | 24/11/2026 18:30 | Filo spinato, brevetto Glidden 24/11/1874 | post-2026-11/08_filospinato.png |
| 009 | 27/11/2026 18:30 | Istruttoria «27 novembre»: Nobel 1895, Mars 2 1971, Osiride 2001 (carosello 9 slide, musica da aggiungere in app) | post-2026-11/09_27novembre_1…9.png, didascalia_09_27novembre.txt |
| 010 | 01/12/2026 18:30 | Istruttoria «1° dicembre: Antartide»: Trattato Antartico 1959, Bouvet 1927, Blood Falls (carosello 8 slide con mappa polare, musica da aggiungere in app) | post-2026-12/10_antartide_1…8.png, mappa_antartide.png, didascalia_10_antartide.txt, build_antartide.py (argomento: cartella dati Natural Earth) |
| 011 | 30/11/2026 18:30 | Mark Twain e la cometa di Halley (immagine singola, musica da aggiungere in app) | post-2026-11/11_twain.png, didascalia_11_twain.txt, build_twain.py |
| 012 | 02/12/2026 18:30 | Istruttoria «Il navigatore italiano»: Chicago Pile-1, 2/12/1942 (carosello 7 slide, musica da aggiungere in app) | post-2026-12/12_pila_1…7.png, didascalia_12_pila.txt, build_pila.py |
| 013 | 26/11/2026 14:15 (extra di tendenza) | Dimorphos: il cratere lasciato da DART, prime immagini di Hera (ESA, 25/11/2026) (immagine singola, senza musica) | post-2026-11/13_dimorphos.png, didascalia_13_dimorphos.txt, build_dimorphos.py |
| 014 | sab 05/12/2026 18:30 (da confermare) | Oltre la linea · 001 — Endurance, 5/12/1914 (Trial Reel da 3 grafiche) — PRONTO (grafiche + Trial Reel), in attesa del via libera | post-2026-12/014_oll_endurance_1…3.png, didascalia_014_oll_endurance.txt |
| 015 | lun 14/12/2026 18:30 (da confermare) | Oltre la linea · 002 — Amundsen e la lettera di Polheim, 14/12/1911 — PRONTO (grafiche + Trial Reel), in attesa del via libera | post-2026-12/015_oll_amundsen_1…3.png, didascalia_015_oll_amundsen.txt |
| 016 | dom 27/12/2026 18:30 (da confermare) | Oltre la linea · 003 — KV62, primo oggetto rimosso, 27/12/1922 — PRONTO (grafiche + Trial Reel), in attesa del via libera | post-2026-12/016_oll_kv62_1…3.png, didascalia_016_oll_kv62.txt |
| 017 | dom 10/01/2027 18:30 (da confermare) | Oltre la linea · 004 — Huascarán, Ranrahirca 10/1/1962 e Yungay 1970 — PRONTO (grafiche + Trial Reel), in attesa del via libera | post-2027-01/017_oll_huascaran_1…3.png, didascalia_017_oll_huascaran.txt |
| 018 | dom 17/01/2027 18:30 (da confermare) | Oltre la linea · 005 — Scott al Polo Sud, 17/1/1912 — PRONTO (grafiche + Trial Reel), in attesa del via libera | post-2027-01/018_oll_scott_1…3.png, didascalia_018_oll_scott.txt |
| 019 | gio 03/12/2026 18:30 | EVENTO «Il prezzo di una scelta», dom 13/12/2026 17:30, Acquario Studios, nel programma di apertura della Biblioteca Centrale (VALE) — carosello 4 slide, locandina ufficiale come prima slide, tag @valepoloculturale — GRAFICA PRONTA | post-2026-12/019_evento13_1…4.png, didascalia_019_evento13.txt, build_evento13_v2.py, foto/19_locandina_vale.jpg, foto/crediti_019.txt |
| 020 | ven 18/12/2026 11:00 (suggerito, NON pianificato) | Istruttoria «Il viaggio obbligatorio»: FOMO e viaggi, Machu Picchu (capienza 4.500–5.600/giorno, UNESCO 48 COM 7B.65 2026), 259 morti per selfie 2011–2017, studio PLoS One 2020 — carosello 7 slide stile v2 — GRAFICA PRONTA (05/12/2026) | post-2026-12/020_fomo_viaggi_1…7.png, didascalia_020_fomo_viaggi.txt, build_fomo_viaggi.py, foto/20_mp_*.jpg/png, foto/crediti_020.txt |
| 021 | mar 08/12/2026 18:30 | Teaser EVENTO «Il prezzo di una scelta» (13/12): «Il caso si allarga», lista d'attesa e invito a disdire, programma della domenica — carosello 3 slide, tag @valepoloculturale — PROGRAMMATO SU METRICOOL | post-2026-12/021_teaser_1…3.png, didascalia_021_teaser.txt, build_021_teaser.py, build_021_teaser_2.py |
| 022 | lun 14/12/2026 18:30 — PROGRAMMATO SU METRICOOL (id 467864470, uuid -4861237627375301234) | Ringraziamento dopo l'EVENTO «Il prezzo di una scelta» (13/12/2026, Acquario Studios): «Il caso è stato riaperto.» — carosello 3 slide stile v2 con foto di Luca (rivisto 14/12: tolta la slide dei meriti dei tavoli, da approfondire in un post successivo), tag @acquariolibri @giuliavola_vola @valepoloculturale — tag @wishmaster22 sulla slide 2 | post-2026-12/022_grazie_1…3.png, didascalia_022_grazie.txt, build_022_grazie.py, foto/22_*.jpg |
| — | 30/11/2026 14:15 (extra di tendenza, NON PUBBLICATO) | Isole Rat, terremoto M7,4 e test Cannikin 1971 — bozza: tema scaduto (foto Wikimedia bloccata, 429); numero 019 poi assegnato al post dell'evento | post-2026-11/build_isole_rat.py, didascalia_19_isole_rat.txt |

Rubrica «Oltre la linea»: script unico strumenti/oltre_la_linea.py (testi di tutte le puntate; foto mancanti → segnaposto grigio). Crediti in post-2026-12/foto/ e post-2027-01/foto/crediti_oltre_la_linea.txt.
