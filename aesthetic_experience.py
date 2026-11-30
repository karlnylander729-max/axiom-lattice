"""Aesthetic experience cluster: is it pleasure, perception, or a kind of
its own? Each answer faces its classic objection: painful experiences of
tragedy, non-perceptual experiences of novels and proofs, and the finding
that introspection shows no special state.

No shared atoms. Run: uv run aesthetic_experience.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ae", "Av", "Ax", "Tb", "Lj", "Nq")

AXIOMS = [
    Axiom("AESTHETICKINDS", "Aesthetic experience is pleasure taken in attending to an object "
          "for its own sake, or perceptual attention to its form and sensible qualities, or a "
          "kind of experience different from every other.", "Ae ∨ Av ∨ Ax",
          lambda w: w["Ae"] or w["Av"] or w["Ax"],
          proof="lean/AuditScience.lean: SciAesthetic.AESTHETICKINDS"),
    Axiom("TRAGEDY", "Some aesthetic experiences, e.g. of tragedy, are painful and not pleasant.",
          "Tb", lambda w: w["Tb"]),
    Axiom("TRAGEDYPLEASURE", "If aesthetic experience is pleasure, no aesthetic experience is "
          "painful and not pleasant.", "Ae → ¬Tb", lambda w: not w["Ae"] or not w["Tb"],
          proof="lean/Experience.lean: Aesthetic.TRAGEDYPLEASURE"),
    Axiom("LITERATURE", "Some aesthetic experiences, e.g. of novels or of mathematical proofs, "
          "include no perception of sensible qualities.", "Lj", lambda w: w["Lj"]),
    Axiom("LITERATUREPERCEPTION", "If aesthetic experience is perceptual attention, every "
          "aesthetic experience includes perception.", "Av → ¬Lj",
          lambda w: not w["Av"] or not w["Lj"],
          proof="lean/Experience.lean: Aesthetic.LITERATUREPERCEPTION"),
    Axiom("NOSPECIALSTATE", "Introspection finds no special kind of experience in attending to "
          "art, only ordinary attention.", "Nq", lambda w: w["Nq"],
          sources="Dickie 1964"),
    Axiom("SPECIALSTATE", "If aesthetic experience is a kind of its own, introspection would find "
          "it.", "Ax → ¬Nq", lambda w: not w["Ax"] or not w["Nq"],
          proof="lean/AuditScience.lean: SciMain.SPECIALSTATE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "AESTHETICKINDS": "no single kind of aesthetic experience",
    "TRAGEDY": "pleasure: tragic experience is pleasant after all, by conversion or as a mixed "
              "feeling (Hume 1757)",
    "TRAGEDYPLEASURE": "pleasure, of a kind that can be painful",
    "LITERATURE": "perception, taken widely: novels and proofs are attended to in "
                  "quasi-perceptual imagining",
    "LITERATUREPERCEPTION": "perception in a wide sense that includes imagining",
    "NOSPECIALSTATE": "sui generis: a distinct aesthetic emotion (Bell 1914)",
    "SPECIALSTATE": "sui generis, though introspection does not reveal it",
}.items()}
# Both rejected claims are proven, and each label only restates its sibling (a painful pleasure
# is pleasant: the TRAGEDY drop; wide perception is the LITERATURE drop): labels, not views.
UNNAMED = {frozenset({"TRAGEDYPLEASURE"}), frozenset({"LITERATUREPERCEPTION"})}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
