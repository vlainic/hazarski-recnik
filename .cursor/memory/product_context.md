# Product context

## Audience

- Primary: author showcasing how they read the book and how entities connect.
- Secondary: other readers who want to map their own path and share an image or JSON file.

## What "interconnected" means in the UI

- **Node** = lexicon entry / entity (merged across books when the same person or topic appears in Crvena, Zelena, Žuta).
- **Size** = prominence (degree / how often other entries name this one).
- **Color** = book affinity: Crvena (Christian), Zelena (Islamic), Žuta (Hebrew), plus shared entries (all three books), two-book (Mokadasa), uvod, prilozi.
- **Bridges** = entities that appear in more than one book (e.g. Ateh, Kagan, Hazari, Hazarska polemika; Mokadasa in Zelena and Žuta).

Full-book chart is about **38** merged nodes; mention edges ~**184**, plus reading-order chain edges in Altair build (panel stat higher). **Krug** shows one node per index slot (tri/dual entries appear 3× or 2×).

## Three viewers (same data, different drawing)

| Page | Look | Selection | Mokadasa |
|------|------|-----------|----------|
| `index3D.html` | Dark 3D galaxy, particle streams, book-colored threads | Camera / panel | Dual-book kind (teal) |
| `index2Dr.html` | Dark 2D ReGraph web, thin gray links | Click **ghosts** non-neighbors | Split disc (zelena / žuta) |
| `index2Da.html` | Dark 2D Altair network; gray thin arrows; hover **tooltips**; Draw Reading Path panel | Click **rings** the node; graph stays fully visible | Split disc (two books); **2× on Krug**; tri-knige **3× on Krug** (white \| book) |

Do **not** copy ghost fade from ReGraph onto Altair. Do **not** restyle `index2Dr.html` when changing the Altair page.

## Special entities

- **Lovci snova** — mentioned everywhere but often not marked with the book's symbol; treat as an "unmarked ubiquitous" hub when given a dedicated slug (not in the full-book map yet).
- **Annexes** A1 / A2 — outside the three religious books; muted gray (`appendix`).
- **Mokadasa al Safer** — one merged node (`mokadasa-al-safer`); two books, not three.
- **Veridbeni ugovor Koena** — yellow-book contract block inside Ateh's pages; its own slug `veridbeni-ugovor-koena`.

## Interaction goals

- Click node → panel shows title, books, degree (3D also flies the camera).
- Layouts: 3D Galaksija / Sila / Po knjigama; ReGraph Organski / Po knjigama / Radijalno; Altair Krug / Ljuske / Swimlane / Sugiyama / Luk (Arc) / Shells / Sila / Opruga / Spektralni / Kamada–Kawai.
- Pages link to each other (Altair ↔ ReGraph ↔ 3D).
- **Draw Reading Path (Altair; SR "Nacrtaj put čitanja"):** Order presets Empty / Book order / Vlainic path / Custom. Drag rows between Path and Unused. Indent a Path row by dragging sideways. Path hops thicken existing arrows; missing hops show as dashed arrows. Vlainic rows carry black start/end marks in their discs.
- Later: full structure vs reference vs cross-book-only; reading-path overlay on 3D / ReGraph; PNG + path JSON.

## Tone

Portfolio-worthy, literate, respectful of the book; Serbian labels for book names where appropriate (Crvena knjiga, Zelena knjiga, Žuta knjiga).
