# Lesson decks

One 18-slide deck per unit in `/slides`, in the teacher's lesson format (no school logo): cover, Do Now + answers, Learning Outcome / To Know, Key Ideas, Going Deeper, Formulas, I Do x3, We Do + answers, You Do + answers, Common Mistakes and Real Life, Exit Ticket + answers, Thank You.

- `content/c1-c4.py`: original lesson content and diagrams per unit (`dia.py` is the diagram kit)
- `prep.py WORKDIR [ids]`: merges it with `studyguides.json` and `supabase/seed.sql`, draws the diagrams (needs matplotlib)
- `SKILL=<pptx skill dir> node build.js WORKDIR [ids]`: builds the decks (pptxgenjs, react-icons, sharp)
- `python3 fixpara.py WORKDIR/out/*.pptx`: required after every build
- `check.py`: recomputes the numeric steps in the content

Then convert to PDF with LibreOffice and export `slides/<id>/1.jpg` to `18.jpg` at 1280x720. If the number of slides changes, update `pages` in `addDecks()` and the slide links in `feedback()` in `index.html`.
Notation: initial velocity vᵢ (never u), net force F_net (never ΣF), g = 9.8 m/s².

`extra.py` is the content of the earlier 8-slide decks; the build no longer uses it.
