# Ricettario Max Pro

App in italiano per la friggitrice ad aria Ninja Air Fryer Max Pro da 6,2 L (AF180EU): 322 ricette con foto, funzione, temperatura e minuti. Ci sono filtri per ricette veloci, facili e più elaborate, le raccolte Light e Regionali, il timer, i preferiti, le note e la lista della spesa.

## Avvio

L'app è una pagina statica. Dalla cartella principale:

    python3 -m http.server 8123

Poi apri http://localhost:8123. Aprire `index.html` con un doppio clic non basta, perché la pagina carica `ricette.json`.

Fuori da Claude preferiti, note e spesa restano salvati solo nel browser in uso.

## Installarla sul telefono

Una volta online su un indirizzo https (per esempio con GitHub Pages), l'app si installa e si apre a schermo intero. Su iPhone: Safari, Condividi, "Aggiungi alla schermata Home". Su Android: Chrome, menu, "Installa app". Dopo la prima apertura le ricette si leggono anche senza internet; le foto si vedono se sono già state aperte.

## Contenuto

- `index.html`: l'app
- `ricette.json`: le ricette, generate dallo script (non modificarle a mano)
- `i/`: le foto, numerate come le ricette
- `manifest.webmanifest`, `sw.js`, `icone/`: installazione sul telefono e uso senza internet
- `strumenti/ricette.txt`: il testo delle ricette, una per riga
- `strumenti/foto.json`: le foto disponibili, con autore e licenza
- `strumenti/costruisci.py`: genera `ricette.json` e scarica le foto mancanti
- `strumenti/prova.js`: controllo nel browser con Playwright

## Aggiungere una ricetta

Aggiungi una riga **in fondo** a `strumenti/ricette.txt`, così i numeri delle foto non cambiano, poi esegui `python3 strumenti/costruisci.py` (per le foto nuove serve Pillow). I campi, separati da `|`, sono:

    id|Titolo|categoria|fasi|preparazione+riposo|dosi|foto|ingredienti|passaggi|consiglio|raccolta

- **categoria:** S sfizi, V verdure, P pollo, C carne, F pesce, U primi e uova, L pane, D dolci, N snack
- **fasi:** `A200/14~8` significa Air Fry a 200 °C per 14 minuti, da girare dopo 8. A Air Fry, X Max Crisp (senza gradi), R Roast, B Bake, H Reheat, D Dehydrate; più fasi si uniscono con `+`
- **ingredienti e passaggi:** separati da `;`
- **consiglio:** può iniziare con la temperatura al cuore, per esempio `°75`
- **raccolta:** `L` per Light, `R:Sicilia` per una regione, oppure vuoto

Non cambiare gli id esistenti: preferiti e note sono collegati a quelli.

## Fonti

App personale, non realizzata né approvata da Ninja. Le 15 ricette segnate con `*` riprendono dosi e tempi del ricettario ufficiale AF180EU; le altre sono state scritte per l'app a partire dalle tabelle Ninja e non sono state provate in cucina.

Le foto sono di autori Flickr con licenza CC BY 2.0, ritagliate e ridimensionate. I nomi degli autori sono nella Guida dell'app.
