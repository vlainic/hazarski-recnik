Ok, znas li knjigu Hazarski Recnik?

Da, znam. Milorad Pavić, 1984, "roman-leksikon" u obliku rečnika.

Radnja je oko hazarske polemike, kad je kagan trebalo da izabere veru. Tri "knjige" (hrišćanska, islamska, jevrejska) pričaju svaka svoju verziju, a čita se bilo kojim redosledom, kao enciklopedija. Postoje i "muško" i "žensko" izdanje, koja se razlikuju u jednom pasusu.

Zanimljivo je i s gamedev strane, jer je to skoro hipertekst pre interneta. Čitaš ga ili si ga čitao?

Procitao davno i napravio graf entiteta... kojim redosledom sam citao i sta je povezano...

Ja znam za Altair, sta bi jos moglo da mi posluzi za neku kul prezentaziju 3d/hiper-grafa za portfolio?

Moj pick je 3d-force-graph (vasturiano, three.js/WebGL). Čist JS, ubaciš JSON sa čvorovima i vezama, i dobiješ interaktivni 3D graf koji možeš direktno da embeduješ na portfolio sajt.

Za tvoj slučaj je kul zato što možeš da animiraš kameru da "prelete" tvoj redosled čitanja kroz graf, čvor po čvor. Boje i veličine čvorova možeš da vežeš za knjigu (hrišćanska/islamska/jevrejska) i za broj veza.

Ako hoćeš pravi hiper-graf (jedna veza koja spaja više entiteta odjednom, što leksikon-forma zapravo i jeste), strukturu napravi u Pythonu preko XGI ili HyperNetX, pa izvezi u JSON za 3d-force-graph. Hiperivice možeš da predstaviš kao dodatni čvor u sredini.

Ako je tvoj Altair onaj Python (Vega-Altair), on je samo 2D, pa ovo popunjava rupu.

is it difficult to implement this interactively in gh-page? I know altair is ez :)

Nope, it's easy. GitHub Pages is just static hosting, and 3d-force-graph is pure client-side JS, so there's no build step. It's one index.html plus a graph.json.

html
<script src="https://unpkg.com/3d-force-graph"></script>
<div id="g"></div>
<script>
fetch('graph.json').then(r => r.json()).then(data => {
  ForceGraph3D()(document.getElementById('g'))
    .graphData(data)          // {nodes:[{id, group}], links:[{source, target}]}
    .nodeAutoColorBy('group');
});
</script>

Workflow:

Build the graph in Python and dump it with plain json.dump as {"nodes": [...], "links": [...]}. Build the dicts manually, since networkx's exporter has changed its key names between versions.
Test locally with python -m http.server. Opening the file directly via file:// blocks fetch.
Push to a repo, then Settings → Pages → deploy from branch. Done.

The reading-order fly-through uses .cameraPosition({x,y,z}, lookAtNode, ms), called in a loop or timer over your sequence of nodes. That's the part that makes it portfolio-worthy.

cool! I just need to think what do I actually want to show... and how... I would like to who how connected/interconnected book entities are . . .

The headline of the visual should be one thing: the book is a network, not a sequence. I'd do it like this:

Node = entry/entity, size by number of cross-references (degree), so the hubs pop out immediately.
Color = which of the three books it belongs to. Entities that show up in more than one book become bridges between color clusters, and that's where "interconnected" becomes visible.
Two modes with a toggle: the full structure (force-directed, rotate freely) and your reading path, lighting up the nodes in the order you read them.

The reading path against the structure is the interesting part. Did you jump along the links, or did the graph pull you somewhere you didn't expect?

Do you already have the entities tagged by book, or is that part still to extract?

so this are my HazRec notes:

Hriscanski = ÷
1) Hazari§
1.1) Cirilo÷
1.1.1) Kagan§ > Ateh§ > Daubmanus×
1.1.2) Metodije÷ > {Lovci Snova÷} > Mokadasa al Safer(
1.1.2.1.4.2.3.2) Brankovic Adam÷ > Sevast Nikon÷, Skila Avekrije÷, A1÷
1.1.2.1.4.4) Stolpnik (Grgur Brankovic)÷
3.1) Celarevo÷ > Suk dr Isajlo÷
4) Hazarska polemika§

Islamski = (
1.1.2.1) Mokadasa al Safer( > Ateh§; ×-verzija
1.1.2.1.1) Kora Farabi ibn( > Al Bekri(
1.1.2.1.2) Ku(
1.1.2.1.3) Ibn Hadras(
1.1.2.1.4) Masudi( > Prstomet(, Koen×, Aksani Jabir ibn(, Grgur Brankovic÷
2) Hazari§
5) Hazarska polemika§ > Kagan§
7*) Muavija, dr Abukabir | Odlomak iz Basre | Zidar Muzike

Judejski = ×
1.1.1.1) Daubmanus×
1.1.2.1.4.2) Koen×
1.1.2.1.4.2.1) Lukarevic Efrosinija×
? Sabljak Pasa( -> [A1]
1.1.2.1.4.2.3) Halevi Jehuda× > Kagan§ > Ateh§ > Sangari Isak×, Brankovic Adam÷
1.1.2.1×) Mokadasa al Safer×
3) Hazari§ > Celarevo÷
6) Hazarska polemika§
8*) Hazarski cup | Liber Cosri > Tibon Jehida Ibn | Sulc dr Dorota | Veridbeni ugovor Koena &...

A1: Teoktist Nikoljski > Mustaj-beg Sabljak(

A2: sudjenje Dr Sulc {necitirano}

Cool notes, they map to a graph almost directly. My read of the notation (correct me where I'm off):

÷ ( × = Christian / Islamic / Judaic, and § = shared across all three (Hazari, Kagan, Ateh, the polemic).
The marker after a name is the entity's own book. The section header is the book you were reading in. So Ateh§ or Grgur Brankovic÷ inside the Islamic section is a cross-book hop.
The dotted number is a tree address, i.e. your reading path (1.1.2.1.4.2.3 has the parent chain 1.1.2.1.4.2, and so on).
> is a cross-reference, and -> points to a side note (A1).
The same entity recurs across books (Mokadasa al Safer as ( and ×, Brankovic as ÷ in two places), so it should be one node with several appearances.

That gives you two edge layers: tree edges (derived from the ID prefixes) and reference edges (>). Your "how interconnected" metric then falls out directly: the share of reference edges that cross book colors. You can toggle the two layers in the viz.

Three things I'd need to parse it properly:

Is the dotted number your reading order, or the position in the book?
What do { }, ? and | mean? My guess is {} is a mention only, ? is uncertain, and | groups unlinked entries (7*, 8*).
Should A1 and A2 be nodes or annotations?

If you confirm, I can write the parser that turns this into graph.json.

{} -> my comment at the end, but not sue what I meant with "Lovci na Snove", maybe because they appear EVERYHWERE trough the book
| -> unconnected nodes
[A1] is just like "mentions this, but I did not read it then"
A1 and A2 are annexes at the end outside religion-wise books

Parser and viewer coming, running on your notes now.

Parse looks right, with one bug: annex A1 is picking up a book from its section, so a link to it counts as cross-book. Fixing that.

Parser and viewer are done, and your notes parse cleanly into 40 entities and 39 links. I haven't opened index.html in a browser, only checked the parse. Serve it with python -m http.server, because fetch fails on file://.

What the parse shows

Cross-book share: only 3 of 22 references cross book colors. Two are Masudi pointing to Koen and to Grgur Brankovic. The third is Lovci Snova pointing to Mokadasa.
Hubs: Mokadasa al Safer and Masudi have the most connections (7 each), followed by Kagan, Ateh and Brankovic Adam (5 each).
Bridges: Mokadasa is the only entity that appears under two different book markers, so it's colored purple. Stolpnik is merged into Grgur Brankovic as an alias.
Unlinked and annexes: the | entries are isolated nodes, Sabljak Pasa -> A1 is a dashed-style "unread" link, and A1 and A2 are gray annex nodes.

How I treated the open points

Dotted numbers: I used them as tree addresses (parent = id minus last segment), so the viewer shows structure. If you also have your actual reading order, I can add the fly-through.
Lovci Snova: I made it a "ubiquitous" node linked only where you wrote it, not connected everywhere.

Viewer: nodes are sized by degree. Cross-book links are orange. You can toggle the tree, the references, or cross-book links only, and clicking a node flies the camera to it.

Index
Code
·HTML
Graph
Code
·JSON
Parse hazrec
Code
·PY

dont do code... I mean thanks for parser, but I do not need that now :P

now I remember what I wanted to do:

to make full directional graph for whole book
then show mine
and finally have other ppl put their order and get nice visual :)

Nice plan, and it works as one layered idea: the full graph is "all possible paths", yours is one path through it, and everyone else's are more paths.

The part I'd think hardest about is #3. GitHub Pages has no backend, so I'd skip accounts and storage. Let people enter their reading order (pick entries from a list in order), draw their path client-side, and encode the order in the URL so they can share their own link. It's zero infrastructure. If you later want an aggregate view, like "which hops did most people take", you can collect submissions through a simple form.

The visual that could make it a good portfolio piece: compare each reader's path to the book's link structure.

How often did people follow a cross-reference, versus jump to a random entry or just read linearly?
With several paths overlaid, edges get brighter the more readers took them.
Each reader gets a "followed links vs wandered" score.

The big workload is #1. Your notes only cover what you read. The full directional graph needs every entry and its cross-references, and that's data entry, not code. Is the whole book already extracted somewhere, or would you build it by hand?

yeah, no storage... just live session and download option

That works, and it keeps the whole thing static. I'd offer two downloads:

PNG of the 3D view, which is the shareable image people will actually post.
A small JSON of their reading order, which they can re-upload later to restore their path.

The JSON also gives you the multi-reader overlay for free. If people send you their files, you can load several at once and get the "most-taken hops" heatmap without any server.

Next step is the full book data from #1. Want to work out how to structure that first?

153853961-Milorad-Pavić-Hazarski-rečnik.pdf

look -> there is whole PDF... can you make json mapping what chapter/entity has what? Including intro & appendices

Reading the PDF now to see how it's laid out.

The PDF is the full book, 312 pages. It's the "Ženski primerak" (female copy). I'll pull the text layer and check how the entries and cross-reference symbols come out.

Still on it. The PDF has a text layer, but the cross-reference symbols (✝ ☪ ✡ ∇) are tiny inline images, about 2,600 of them. I'm classifying them and attaching each to the word it follows, so the JSON gets real links. I'll only put structure in it (entry titles, book, page, links), none of the book's text.

Quick update: most of the PDF's symbols didn't survive the conversion. Only about 70 pages still have them as images, so I can't read all the cross-references from symbols. I'm now pulling the clean structure (intro, three books, every entry headword with its page, appendices) and I'll mark any links I infer as "inferred", separate from the confirmed ones.

Found the book's own index at the end ("Popis odrednica"). I'm using it as ground truth to map every entry to its book and page range, plus the intro, both appendices and the closing note.

Almost done. All three books are mapped (14 + 16 + 14 entries), plus the front matter, Appendix I and II, the closing note and the index. I'm fixing the last odd item, then validating and sending the JSON.

structure.json is done: every entry mapped to its book and page range, checked for order and ranges. It holds titles, order and page numbers only, none of the book's text. I spot-checked ranges against the book's own index, not against every page.

What's in it

Front matter (pp. 1–20): the covers, the 1691 Lexicon Cosri title page, the epigraph, and "Prethodne napomene" with its 4 numbered sections (pp. 6–19).
Crvena / Christian (pp. 21–114): 14 entries.
Zelena / Islamic (pp. 115–187): 16 entries.
Žuta / Hebrew (pp. 188–280): 14 entries.
Back matter: Appendix I (p. 281, your A1), Appendix II (p. 301, your A2), the "Završna napomena" (p. 308) and the "Popis odrednica" index (pp. 310–312).

Each entry has an id, an entity slug, start_page, end_page and its sub-pieces (such as "Povest o Adamu Ruhaniju"). A separate list shows which entities appear in more than one book:

All three books: Ateh, Kagan, Hazari, Hazarska polemika.
Two books: Mokadasa al Safer, in Zelena and Žuta.

Page numbers are PDF page numbers. An entry's end_page can equal the next entry's start_page.

What's missing: the cross-reference arrows. The ✝ ☪ ✡ ∇ symbols are tiny images, and only about 70 of the 312 pages still have them in this PDF. Without them, a full directional graph can't be built from the symbols alone.

Two oddities: "Sanela, Tobacco Road" and "BABAC" appear at the very end of the index but nowhere in the body, so I kept them as unclassified tail items. Also, the "Veridbeni ugovor Koena" and the "P.S." from Halevi's section are sub-pieces inside Ateh and Šulc, not entries of their own.

For the arrows, I can scan each entry for mentions of other entries' names and mark those links "inferred", separate from the symbol-based ones. It's noisier than the symbols, but gives you a first directional graph for #1. Want me to do that?

Structure
Code
·JSON

this is bad... where are linked/mentioned entities?

Fair, that file only has structure. I'm now scanning every entry's text for mentions of the other entries and building the directional links, marked as name-matched.

Added the links: hazarski_recnik_map.json has the same structure plus the mentions, and replaces the previous file. All links come from name matching, not from the book's own symbols.

What's new

mentions (198 records): "this entry/appendix names that entity", with the count, the pages, and a cross_book flag. 48 of the 198 cross books.
entity_links (180 links): the same thing merged across books (Ateh in all three books becomes one node), directional, with counts. This is what the 3D graph needs.
Sources scanned: every entry, Appendix I and II, the closing note and the intro.

Does it match your notes? It recovers 17 of 21 links I checked against your reading notes. The 4 misses are probably links that exist only as a symbol (like Metodije → Lovci Snova → Mokadasa), so they have no name in the text to match.

Strongest hubs

Kagan is named 136 times.
Ćirilo follows with 84.
Sevast Nikon has 66.
Daubmanus has 56.
Koen has 53.

Caveats

I skipped "Hazari" as a target, since the word is on nearly every page.
Bare first names (Nikon, Avram, Konstantin) can over-match. If a count looks too high, I'd check that link first.
Counts are mentions, not the author's deliberate cross-references.

Want me to feed this into the 3D viewer next, with cross-book links highlighted?

Hazarski recnik map
Code
·JSON

this is too convoluted... just make map as so it goes:
{BOOK/INTRO/APP : {TITLE/ID: [link1, link2]}}... no need for all metadata that is already in structure.json :P

Done, hazarski_links.json is the simple map you described:

{ "crvena": { "ateh": ["kagan", "cirilo", "daubmanus-joanes"], ... },
  "zelena": {...}, "zuta": {...},
  "intro": {...}, "appendix": {...} }
Sections: intro, crvena, zelena, zuta and appendix (Appendix I, Appendix II, and the closing note).
Keys and links: keys are the entry slugs from structure.json. Links are other entry slugs, ordered with the most-mentioned first, and every link points to a key that exists in the file.
Cross-book links: a link like crvena → masudi-jusuf means Masudi exists in a different book, and the section it lives in is whichever one has that key.
Teoktist: he has no entry of his own, so mentions of him point to appendix_I, which is his appendix.
Hazarski links
Code
·JSON

I remember why Lovci na Snove are special, cause they are mentioned in Metodie, but not marked:

Good catch. My pattern wanted "lovci snova", but the text says "lovaca na snove". I'm widening the pattern and regenerating.

Pattern fixed and hazarski_links.json regenerated. Your chain Metodije → Lovci Snova → Mokadasa al Safer is now in the data.

That also explains why you remember them being everywhere. Lovci snova are now mentioned in 14 sections across all three books, plus Appendix I. The entries that mention them include Metodije, Hazari, Ateh, Kagan, Masudi, Mokadasa, Odlomak iz Basre and Koen.

The scan can't tell which mentions the author marked with a symbol. For these it's the opposite of Kagan and Ateh, which get the ∇ in your screenshot. Because they're a hub that's never marked, I'd render Lovci snova as a distinct "unmarked ubiquitous" node in the viewer, like the {} you used in your notes.

Hazarski links