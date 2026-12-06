# Ti Amo Rompino — app Mac

Sorpresa a schermo intero: pulsante lampeggiante **CLICCA QUI**, poi **TI AMO, DAL TUO ROMPINO** con cuori ♥ ❤️.

L’icona dell’app è un cuore rosa su sfondo bordeaux.

## Come aprirla (semplice)

**Opzione A — consigliata:** sul Mac apri `TiAmoRompino.app.tgz` (doppio clic → Estrai), poi **doppio clic** sull’app estratta con l’icona a cuore.

**Opzione B:** dopo il clone, **doppio clic** su **`TiAmoRompino.app`** (icona a forma di cuore).

Parte a schermo intero: niente Terminale per l’uso normale.

`Esc` esce dallo schermo intero · `Cmd+Q` chiude.

### Se macOS blocca l’apertura (Gatekeeper)

Tasto destro sull’app → **Apri** → conferma.  
Oppure: **Impostazioni di Sistema → Privacy e sicurezza → Apri comunque**.

Solo se ancora non parte, una volta nel Terminale (dalla root del repo):

```bash
chmod +x TiAmoRompino.app/Contents/MacOS/TiAmoRompino
xattr -cr TiAmoRompino.app
./scripts/build-mac-app.sh
```

Poi di nuovo doppio clic sull’icona.

### Requisiti

- Preferibile **Python 3 con tkinter** (`brew install python-tk` se manca).
- Se Python/tkinter non c’è, l’app apre comunque l’anteprima HTML nel browser.

## Anteprima browser (senza installare nulla)

Apri `preview/index.html` in Safari/Chrome.

## Contenuto

| Percorso | Cosa |
| --- | --- |
| `TiAmoRompino.app.tgz` | Archivio pronto (preserva i permessi → doppio clic) |
| `TiAmoRompino.app/` | App Mac con icona cuore |
| `icon/AppIcon.icns` | Icona macOS (cuore) |
| `app.py` | Sorgente fullscreen |
| `preview/index.html` | Anteprima HTML |
| `scripts/build-mac-app.sh` | Sistemazione opzionale sul Mac |

## Nota

App preparata offline, **non firmata** da Apple: al primo avvio può servire “Apri comunque”.
