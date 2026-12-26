# Black Pearl Bandwebsite – Anleitung für KI-Assistenten

Astro + Tailwind, statisch, GitHub Pages. Privates Projekt. Antworten auf Deutsch.

## Regeln
- Keine Fakten erfinden (Termine, Songs, Kontakte, Texte). Unbekanntes bleibt `<Offen label="…" />` bzw. `null`.
- Mitglieder nur mit Vornamen nennen.
- Das Repo ist öffentlich: keine Passwörter, nichts Privates außer dem, was auf der Seite stehen soll.
- Keine externen Skripte, Schriften oder Cookies. YouTube erst nach Klick (youtube-nocookie).
- Animationen nur mit transform/opacity und immer mit `prefers-reduced-motion`.
- Pfade immer über `url()` aus `src/url.ts`.

## Wo ändere ich was? (`src/data/`)
| Wunsch | Datei | Format |
|---|---|---|
| Neuer Termin | `termine.json` | `{"datum":"JJJJ-MM-TT","uhrzeit":"20:00","titel":"…","ort":"…","link":"https://…"}` (uhrzeit, link optional) |
| Vergangene Auftrittsorte | `auftritte.json` → `bisher` | `{"ort":"…","detail":"…","url":"https://…"}` |
| Song | `repertoire.json` | `{"titel":"…","youtube":"VIDEO_ID"}` |
| Video | `videos.json` | `{"id":"VIDEO_ID","titel":"…","bild":"foto-name"}` |
| Telefon, E-Mail | `site.json` | Telefon `+43 …`; WhatsApp nutzt dieselbe Nummer. Adressen auf `@blackpearl-band.at`: `kontakt.email` = Booking, `verantwortlich.email` = Impressum, `datenschutzEmail` = Datenschutz (Domain registriert, Postfächer noch einzurichten) |
| Bandmitglieder, Genres | `mitglieder.json`, `genres.json` | |
| Galerie | `galerie.json` + `fotos.json` | Am Handy: `"breit": true` = ganze Zeile, `pos` = Bildausschnitt. Halbe Kacheln paarweise halten, sonst bleibt ein Loch. Bilder als `public/img/fotos/<name>-400|640|960|1280.webp` (WebP, Qualität ca. 76), Breiten in `fotos.json` |

Impressum/Datenschutz: `src/pages/`.

## Befehle
- `npm run dev` lokal ansehen
- `npm run build` Prüfbuild (OFFEN gelb sichtbar)
- `npm run build:live` wie der Workflow; bricht bei OFFEN ab
- `npm run vorschau` Vorschau mit relativen Pfaden in `preview/`

Push auf `main` veröffentlicht die Seite: als Vorschau (noindex), bis die Repo-Variable `LIVE` auf `true` steht. Vorher dann `npm run build:live` ausführen.
