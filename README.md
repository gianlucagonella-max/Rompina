# Ti Amo Rompino — sorpresa (HTML)

Pagina gialla: pulsante lampeggiante **CLICCA QUI** → clic → **TI AMO, DAL TUO ROMPINO** con cuori ♥ ❤️.

Tutto in **un solo file HTML/CSS/JS**. Funziona **offline**, senza server e senza Python.

## Uso più semplice (qualsiasi browser)

1. Apri `preview/index.html` (o, nell’app, `TiAmoRompino.app/Contents/Resources/index.html`).
2. **Doppio clic** sul file, oppure trascinalo in Safari / Chrome / Firefox, oppure `file://…`.
3. Clicca **CLICCA QUI**.

Niente installazione. Niente server. Stesso risultato su Mac/Windows/Linux.

`Esc` esce dallo schermo intero (se il browser lo consente).

## Opzionale: app Mac (solo comodità)

L’app **non** contiene logica diversa: apre lo **stesso** `index.html` in Safari.

1. **Scarica** [`TiAmoRompino.app.tgz`](./TiAmoRompino.app.tgz) da `main`.
2. **Doppio clic** sul `.tgz` → Estrai.
3. **Cancella** ogni vecchia `TiAmoRompino.app`.
4. **Doppio clic** sulla nuova app (icona cuore).

### Gatekeeper

Tasto destro → **Apri** → conferma.  
Oppure: Impostazioni di Sistema → Privacy e sicurezza → **Apri comunque**.

```bash
xattr -cr TiAmoRompino.app
chmod +x TiAmoRompino.app/Contents/MacOS/TiAmoRompino
```

### Reinstallazione

Se una versione precedente non funzionava:

1. Chiudi Safari.
2. **Elimina** la vecchia `TiAmoRompino.app`.
3. Riscarica `TiAmoRompino.app.tgz` da `main`, estrai, **doppio clic** — oppure apri direttamente `preview/index.html`.

## Test automatici

Verificano `file://` (niente server):

```bash
npm ci
npx playwright install --with-deps chromium
npm test
```

## Contenuto

| Percorso | Cosa |
| --- | --- |
| `preview/index.html` | **La sorpresa** — aprilo nel browser |
| `TiAmoRompino.app/Contents/Resources/index.html` | Stessa UI (copia sincronizzata) |
| `TiAmoRompino.app.tgz` | App Mac opzionale → estrai → doppio clic |
| `TiAmoRompino.app/` | Launcher bash che apre l’HTML in Safari |
| `optional/app-tkinter.py` | Vecchio tkinter, **non usato** |
| `tests/e2e/` | Playwright su `file://` |
| `scripts/build-mac-app.sh` | Sync Resources sul Mac |

## Nota

L’app Mac non è firmata da Apple: al primo avvio può servire “Apri comunque”.  
Per la sorpresa basta comunque aprire l’HTML nel browser.
