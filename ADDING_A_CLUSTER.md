# Adding a cluster

Every rule here is enforced by a test or by review. Follow them in order.

## 1. Design
- A cluster is one debate: 4–12 axioms, at least one internal conflict,
  and ideally one link to an existing cluster (an imported axiom, or an
  atom shared through the dictionary).
- Positions are about **ideas, never people**. Philosophers appear only in
  `sources=` (axioms) or in a trailing parenthetical of a label
  ("idea (Name 1999)"), which `report.split_label` hides from display.
- Axiom ids are idea names (NOEVILIFBEST), never person names (MACKIE).
- Prefer encoding a famous argument as: premises + a conditional bridge.
  Mark nothing as proven unless a Lean theorem proves it (`proof=`).

## 2. Dictionary first (dictionary.py)
- Add each new atom to `ATOMS`. Check the name is unused: the test
  `test_dictionary_has_no_duplicate_keys` rejects repeats, and Python
  silently keeps the last duplicate otherwise.
- Atom texts are short English statements. Every word must be a defined
  TERM, a vocabulary.PRIMITIVE, a LOGICAL or FUNCTION word, or a NAME
  (`uv run vocabulary.py` must report 0 uncovered).
- Technical words get a TERMS entry: (definition, source[, Lean pointer]).
  Definitions use only covered words and form no cycle. Never invent a
  citation; leave the source "" if unsure.
- Never use a word in `vocabulary.BANNED` (e.g. claim, want, occur,
  require, action, decide, link, welfare); use its canonical word.
- A shared atom must keep one meaning everywhere; reuse an existing atom
  only if its text says exactly what you mean.

## 3. The cluster file
- Copy the shape of an existing small cluster (e.g. induction.py):
  docstring (what it shares), `ATOMS = atoms(...)`, `AXIOMS = [...]`,
  `LABELS` (one name per dropped axiom, or exact sets via namer),
  `NAME = namer(LABELS)`, `report_cluster` main.
- `formula` text must agree with the `holds` lambda (tested in every
  world). Use only → ∧ ∨ ¬ ( ) and atom names.
- Import shared axioms with `next(a for a in other.AXIOMS if a.id == ...)`.
- Run `uv run <cluster>.py`: 0 "unnamed" positions, every label an idea.
- **Label rule (review round 2).** A label keyed to a single dropped axiom
  describes only what that drop says ("we are not animals"), never a whole
  doctrine. The namer joins single-drop labels, so doctrine names in them
  produce contradictions ("illusionism, interactionist dualism"). Put
  doctrine names and people only on labels keyed to an exact set of drops.
  Read every composite name the cluster prints and check it is coherent.

## 4. Register and classify
- Add the module to `joint.py` (import + CLUSTERS).
- Add it to `subfields.py`: one subfield in SUBFIELDS and an idea title
  in TITLES (never a person's name).
- Add every new atom to `depth.ATOM_STATUS` (defined / posit / normative /
  empirical / thesis, with a one-sentence reason) and every new axiom id
  to `depth.AXIOM_KIND` (proven / consistent / definitional / premise).
- Update `breadth.py`: set the status and clusters of the survey
  questions the cluster covers.

## 5. Verify
- `uv run test_lattice.py` — all ok.
- `uv run vocabulary.py` — 0 uncovered, no cycles.
- `uv run depth.py` — no problems.
- `uv run joint.py > ATLAS.txt` and `uv run dictionary.py > DICTIONARY.md`.
- `uv run export.py` (site/data.js; a test fails if it is stale).
- Existing conflicts must not change unless you meant to change them.
