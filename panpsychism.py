"""Panpsychism cluster: the argument from no radical emergence and the
combination problem.

Shares QUALIA (atom Q) with mind. Run: uv run panpsychism.py
"""
import mind
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

QUALIA = next(a for a in mind.AXIOMS if a.id == "QUALIA")

ATOMS = atoms("Q", "Ny", "Ph", "Kj")

AXIOMS = [
    QUALIA,
    Axiom("NOEMERGENCE", "Consciousness cannot arise from things that wholly lack it.", "Ny",
          lambda w: w["Ny"],
          sources="Nagel 1979; Strawson 2006"),
    Axiom("PANPSYCHISMARGUMENT", "We are made of fundamental physical things; so if we are "
          "conscious and consciousness cannot arise from what wholly lacks it, those things have "
          "conscious experience.", "Q ∧ Ny → Ph",
          lambda w: not (w["Q"] and w["Ny"]) or w["Ph"],
          sources="Nagel 1979; Strawson 2006",
          proof="lean/AuditMind.lean: MindAudit.PANPSYCHISMARGUMENT"),
    Axiom("MICROCOMBINATION", "If fundamental physical things have experience, our experiences "
          "arise by combining theirs.", "Ph → Kj", lambda w: not w["Ph"] or w["Kj"],
          sources="Goff 2009; Chalmers 2017",
          proof="lean/AuditMind.lean: MindAudit.MICROCOMBINATION"),
    Axiom("COMBINATIONPROBLEM", "The experiences of many subjects cannot combine to make up the "
          "experience of one further subject.", "¬Kj", lambda w: not w["Kj"],
          sources="James 1890; Goff 2009"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "QUALIA": "illusionism: there is no consciousness to explain",
    "NOEMERGENCE": "emergence: consciousness arises from non-conscious matter (physicalism or "
                   "emergent dualism)",
    "PANPSYCHISMARGUMENT": "consciousness comes from a non-physical source, e.g. a soul",
    "MICROCOMBINATION": "cosmopsychism: the cosmos is conscious, and our experiences derive from "
                        "its experience (Goff 2017)",
    "COMBINATIONPROBLEM": "constitutive panpsychism: experiences combine (Strawson 2006; Goff 2017; "
                          "Roelofs 2019; cf. Chalmers 2017)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
