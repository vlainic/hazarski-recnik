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
| `index3D.html` | Dark 3D; Galaxy or Sphere shape × 8 rules; hairline grey links; particles colored by endpoint; Draw Reading Path panel; draggable nodes | Camera fly-to + white edges | Dual-book kind (teal) |
| `index2Dr.html` | Dark 2D ReGraph web, thin gray links (no arrows); same layouts as Altair; **draggable** nodes; Draw Reading Path panel | Click **ghosts** non-neighbors | Split disc (zelena / žuta); **2× / 3× on Circle** slot layouts |
| `index2Da.html` | Dark 2D Altair network; gray thin arrows; hover **tooltips**; Draw Reading Path panel; nodes fixed | Click **rings** the node; graph stays fully visible | Split disc (two books); **2× on Krug**; tri-knige **3× on Krug** (white \| book) |

Do **not** copy ghost fade from ReGraph onto Altair. Altair and ReGraph share layout and path-panel logic, so a change to one usually needs checking on the other; keep ReGraph's ghost and no-arrow drawing intact.

## Special entities

- **Lovci snova** — mentioned everywhere but often not marked with the book's symbol; treat as an "unmarked ubiquitous" hub when given a dedicated slug (not in the full-book map yet).
- **Annexes** A1 / A2 — outside the three religious books; muted gray (`appendix`).
- **Mokadasa al Safer** — one merged node (`mokadasa-al-safer`); two books, not three.
- **Veridbeni ugovor Koena** — yellow-book contract block inside Ateh's pages; its own slug `veridbeni-ugovor-koena`.

## Interaction goals

- Click node → panel shows title, books, degree (3D also flies the camera).
- Layouts: 3D = Shape (Galaksija / Sfera) × Rule (Swimlane, Sugiyama, Arc, Shells, Force, Spring, Spectral, Kamada–Kawai). ReGraph and Altair share Circle / Shells / Swimlane / Sugiyama / Arc / Force / Spring / Spectral / Kamada–Kawai (ReGraph allows drag + conditional refresh).
- Pages link to each other (Altair ↔ ReGraph ↔ 3D).
- **Draw Reading Path (Altair + ReGraph; SR "Nacrtaj put čitanja"):** Order presets Empty / Book order / Vlainic path / Custom. Drag rows between Path and Unused. Indent a Path row by dragging sideways. Path hops thicken links; missing hops show dashed (Altair: dashed arrows; ReGraph: dashed lines). Vlainic rows carry black start/end marks in their discs.
- Later: full structure vs reference vs cross-book-only; reading-path overlay on 3D; PNG + path JSON.

## Tone

Portfolio-worthy, literate, respectful of the book; Serbian labels for book names where appropriate (Crvena knjiga, Zelena knjiga, Žuta knjiga).
