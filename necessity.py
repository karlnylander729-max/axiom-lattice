"""Necessary connection cluster: the causal half of Hume's skepticism.
Every idea is copied from an impression, and we have no impression of a
necessary connection in causes and effects themselves; so we cannot know
that causes necessitate their effects. Regularity theorists accept that
there is no such connection; sceptical realists accept that it exists but
is unknowable; realists about powers or governing laws reject the copy
principle or the missing impression.

Shares atom Hl with laws.py (SUMMARYLAWS): if causes necessitate their
effects, laws do not only summarize what happens. Shares atom Nj with
induction.py (NOINDJUST): knowing necessary connections would justify
induction. No link to causation.py: production versus difference-making
is a different question from whether causes necessitate.
Run: uv run necessity.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


ATOMS = atoms("Na", "Kk", "Id", "Io", "Hl", "Nj")

AXIOMS = [
    Axiom("CAUSALNECESSITY", "Causes necessitate their effects: given the cause, the effect must "
          "happen.", "Na", lambda w: w["Na"],
          sources="Armstrong 1983; Ellis 2001; Bird 2007"),
    Axiom("KNOWABLENECESSITY", "If causes necessitate their effects, we can know that they do.",
          "Na → Kk", lambda w: not w["Na"] or w["Kk"],
          sources="denied by G. Strawson 1989 and J. P. Wright 1983 (sceptical realism)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.KNOWABLENECESSITY"),
    Axiom("KNOWNEEDSIDEA", "We can know of necessary connection only if we have an idea of it as a "
          "feature of causes and effects themselves.", "Kk → Id",
          lambda w: not w["Kk"] or w["Id"],
          proof="lean/Experience.lean: Necessity.KNOWNEEDSIDEA"),
    Axiom("COPYPRINCIPLE", "Every idea is copied from an impression; so we have that idea only if "
          "we have an impression of necessary connection in causes and effects themselves.",
          "Id → Io", lambda w: not w["Id"] or w["Io"],
          sources="Hume 1739, 1.1.1; Hume 1748, §2",
          proof="lean/AuditMetaphysics.lean: MetaAudit.COPYPRINCIPLE"),
    Axiom("NOIMPRESSION", "Observing causes, we perceive only one event followed by another, never "
          "a connection between them; the only impression is our feeling of expecting the effect.",
          "¬Io", lambda w: not w["Io"],
          sources="Hume 1739, 1.3.14; Hume 1748, §7"),
    Axiom("NECESSITYGOVERNS", "If causes necessitate their effects, laws do not only summarize "
          "what happens.", "Na → ¬Hl", lambda w: not w["Na"] or not w["Hl"],
          sources="Armstrong 1983",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NECESSITYGOVERNS"),
    Axiom("NECESSITYINDUCTION", "If we can know that causes necessitate their effects, there is a "
          "non-circular justification of inductive inference.", "Kk → Nj",
          lambda w: not w["Kk"] or w["Nj"],
          sources="Hume 1748, §4; Armstrong 1983",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NECESSITYINDUCTION"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CAUSALNECESSITY": "causes do not necessitate their effects (regularity theory, "
                       "traditional reading: Hume 1748)",
    "KNOWABLENECESSITY": "sceptical realism: necessary connections exist but we cannot know them "
                         "(G. Strawson 1989; J. P. Wright 1983)",
    "KNOWNEEDSIDEA": "knowledge of necessity without an idea of it",
    "COPYPRINCIPLE": "some ideas are not copied from impressions (rationalism)",
    "NOIMPRESSION": "we perceive causation itself, e.g. in pushing (Fales 1990)",
    "NECESSITYGOVERNS": "causes necessitate their effects, yet laws only summarize what happens",
    "NECESSITYINDUCTION": "known necessary connections that leave induction unjustified",
}.items()}
# KNOWNEEDSIDEA is proven and has no holder who rejects the inference: the label stays a label.
# The relative-idea reading (G. Strawson 1989) is on the KNOWABLENECESSITY drop.
UNNAMED = {frozenset({"KNOWNEEDSIDEA"})}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
