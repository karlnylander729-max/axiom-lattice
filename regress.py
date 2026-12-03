"""Structure of justification cluster: the regress of reasons.

Imports EXTKNOW (atom Kw) from epistemology: if nothing ends the regress,
we know nothing. Shares atom Hr with justification, where reliabilism
denies it. Run: uv run regress.py
"""
import epistemology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

EXTKNOW = next(a for a in epistemology.AXIOMS if a.id == "EXTKNOW")

ATOMS = atoms("Kw", "Js", "Fo", "Cr", "Iy", "Hr", "Ob")

AXIOMS = [
    EXTKNOW,
    Axiom("KNEEDSJ", "Knowing ordinary facts needs justified beliefs.", "Kw → Js",
          lambda w: not w["Kw"] or w["Js"],
          proof="lean/AuditEpistemology.lean: AEKnow.KNEEDSJ"),
    Axiom("REGRESS", "If some beliefs are justified, chains of justifying reasons end in basic "
          "beliefs, go in a circle, or go on forever.", "Js → Fo ∨ Cr ∨ Iy",
          lambda w: not w["Js"] or w["Fo"] or w["Cr"] or w["Iy"],
          sources="Sextus Empiricus c. 200 (the modes of Agrippa)",
          proof="lean/AuditEpistemology.lean: AEKnow.REGRESS"),
    Axiom("HASREASON", "A belief is justified only if the subject has a reason for it.", "Hr",
          lambda w: w["Hr"]),
    Axiom("ONLYBELIEFS", "Only beliefs can be reasons for beliefs.", "Ob", lambda w: w["Ob"],
          sources="Sellars 1956; Davidson 1986"),
    Axiom("NOBASIC", "If justification needs reasons and only beliefs are reasons, no belief is "
          "justified without support from other beliefs.", "Hr ∧ Ob → ¬Fo",
          lambda w: not (w["Hr"] and w["Ob"]) or not w["Fo"],
          proof="lean/AuditEpistemology.lean: AEKnow.NOBASIC"),
    Axiom("ISOLATION", "Coherence alone cannot justify: a coherent system of beliefs can have "
          "no connection with the world.", "¬Cr", lambda w: not w["Cr"],
          sources="discussed in BonJour 1985"),
    Axiom("FINITEMIND", "Finite minds cannot have an infinite chain of reasons.", "¬Iy",
          lambda w: not w["Iy"],
          sources="discussed in Klein 1999"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "EXTKNOW": "regress skepticism (cf. Sextus Empiricus, who suspends judgment)",
    "KNEEDSJ": "knowledge without justification",
    "REGRESS": "chains end in beliefs that need no justification (hinge epistemology: "
               "Wittgenstein 1969)",
    "HASREASON": "externalist foundationalism: reliable processes justify basic beliefs "
                 "(Armstrong 1973; Goldman 1979)",
    "ONLYBELIEFS": "experiential foundationalism, classical or modest: experience "
                   "justifies basic beliefs (Fumerton 1995; Pryor 2000)",
    "NOBASIC": "self-justifying beliefs (Chisholm 1966)",
    "ISOLATION": "coherence alone can justify",
    "FINITEMIND": "infinitism (Klein 1999)",
}.items()}
NAME = namer(LABELS)
# Named view on an exact drop set: the single-drop label says only what the drop says.
CORES = {frozenset(k): v for k, v in [
    ({"ISOLATION"}, "coherentism (BonJour 1985; Lehrer 1990)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
