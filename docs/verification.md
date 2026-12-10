# Verificare SOFTSERVE — 2026-12-10

## Verificat local

- Identitate verificată: SOFTSERVE ROMANIA S.R.L., CUI 45840768, activă în CUIScan. ANAF nu a furnizat o validare utilizabilă; fallback CUIScan proaspăt, apoi cache.
- Firma există în company core fără scraperFile în răspunsul verificat la selecție. Căutările peviitor după brand și denumirea juridică au întors „No jobs found”. Căutarea GitHub după CUI și „softserve peviitor” nu a identificat un scraper; organizația nu conținea un scraper al firmei. Utilizatoarea a creat repository-ul nou și a configurat Pages.
- Sursa este API-ul ANOFM, filtrat exact după CUI, cu paginare prin POST de căutare (fără modificarea sursei). Sunt verificate CUI-ul, denumirea juridică, ID-urile, titlurile, data creării, expirarea și posturile disponibile.
- Dry-run: 10 oferte valide, 0 deja în peviitor, 10 planificate, 0 publicate, pending gol. Un ID ANOFM produce un singur job, indiferent de numărul posturilor disponibile; titlurile repetate cu ID-uri diferite nu sunt deduplicate după titlu.
- Ofertele indică București Sectorul 1; localitatea este normalizată la București. Sunt 8 oferte remote (work_regime_id=3) și 2 on-site (work_regime_id=1), fără a deduce regimul din alte informații.
- Ofertele sunt create în octombrie 2026, în limita de 180 de zile, și neexpirate. URL-urile celor zece oferte au trecut verificarea de accesibilitate. Datele de expirare diferă per ofertă, între martie și iulie 2027, și sunt preluate din sursă.
- 66 de teste offline trecute, cu servicii simulate. Acoperă sursa/paginarea, identitatea, minimizarea datelor, publicarea și reluarea, republicarea fără duplicate, verificarea câmpurilor opționale, ANAF/cache, curățarea, recuperarea și Pages.
- Este inclusă corecția pentru titlurile returnate de API cu entități HTML (&amp; versus &), cu păstrarea verificărilor stricte de URL/CUI/companie. Testele confirmă recuperarea unui pending codificat și publicarea ofertei următoare o singură dată.
- Deep validation dry-run: jobs={} (nu există oferte indexate pentru firmă); nicio ștergere. Recuperarea dry-run indică metadate de completat, fără modificarea core. Verificarea referinței Python Brewtality: fără actualizări ale subfolderului configurat.
- Export Pages: zece oferte, doar câmpurile permise. Nu sunt salvate sau trimise descrieri, contacte, CV-uri ori date de aplicație. Răspunsul JSON complet poate exista temporar în memorie; nu este salvat brut.
- AGENTS.md este doar local, exclus prin .git/info/exclude. data/ este exclus prin .gitignore. Auditul inițial este gol; nu s-au copiat cache-ul, starea, auditul sau istoricul Git ale altui scraper.

## Pașii rămași pentru publicare — capitolul 13

1. Repository-ul și Pages → GitHub Actions au fost configurate de utilizatoare. Urmează commit și push.
2. Verifică Automation Tests și GitHub Pages. Setează variabila repository PEVIITOR_UPLOAD_ENABLED=true.
3. Rulează manual Oportunitati si Cariere cu upload=true. Confirmă numărul acceptat și ofertele indexate, titlul (echivalent după decodarea entităților HTML), URL-ul canonic, CUI-ul, compania, București și regimul de lucru corespunzător. Peviitor poate adăuga Romania în location; verifică prezența localității, nu egalitatea exactă a listelor.
4. Verifică expirationdate după upload; backendul a ignorat acest câmp în proiectele reper. Dacă îl omite, raportul trebuie să indice limita, iar curățarea rămâne bazată pe sursa ANOFM.
5. Repetă publicarea și confirmă lipsa duplicatelor, pending gol și auditul. Rulează Deep Validate Jobs manual fără delete; ofertele active nu trebuie să fie candidate la ștergere.
6. După confirmarea celor două workflow-uri și a prezenței joburilor în peviitor, completează About: Description, Website https://peviitor-scrapers.github.io/softserve-romania-srl-python-scraper/ și exclusiv topics job-seeker-ro-spider peviitor-ro.
7. Confirmă separat evenimentul Scheduled: colectare 06:00 UTC, curățare 07:30 UTC (08:00/09:30 iarna, 09:00/10:30 vara în România). GitHub poate întârzia declanșările.

Nu s-a făcut commit/push și nu s-au publicat sau șters joburi reale în această etapă. Automatizarea este pregătită local, nu încă observată pe GitHub pentru acest proiect.
