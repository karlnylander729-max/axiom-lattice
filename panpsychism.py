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
          sources="Nagel 1979; G. Strawson 2006"),
    Axiom("PANPSYCHISMARGUMENT", "We are made of fundamental physical things; so if we are "
          "conscious and consciousness cannot arise from what wholly lacks it, those things have "
          "conscious experience.", "Q ∧ Ny → Ph",
          lambda w: not (w["Q"] and w["Ny"]) or w["Ph"],
          sources="Nagel 1979; G. Strawson 2006",
          proof="lean/AuditMind.lean: MindAudit.PANPSYCHISMARGUMENT"),
    Axiom("MICROCOMBINATION", "If fundamental physical things have experience, our experiences "
          "arise by combining theirs.", "Ph → Kj", lambda w: not w["Ph"] or w["Kj"],
          sources="Goff 2009; Chalmers 2017",
          proof="lean/AuditMind.lean: MindAudit.MICROCOMBINATION"),
    Axiom("COMBINATIONPROBLEM", 'Our experiences do not arise by combining the experiences of our physical parts.', "¬Kj", lambda w: not w["Kj"],
          sources="James 1890; Goff 2009"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "QUALIA": "illusionism: phenomenal consciousness does not exist; it only seems to (Dennett "
              "1991; Frankish 2016)",
    "NOEMERGENCE": "consciousness can arise from things that wholly lack it",
    "PANPSYCHISMARGUMENT": "consciousness comes from a non-physical source, e.g. a soul "
                           "(Descartes 1641; Swinburne 1986)",
    "MICROCOMBINATION": "non-constitutive panpsychism: our experiences do not combine from "
                        "micro-experiences; they derive from the cosmos's experience, or emerge "
                        "from micro-experience (cosmopsychism: Goff 2017)",
    "COMBINATIONPROBLEM": "constitutive panpsychism: experiences combine (G. Strawson 2006; "
                          "Roelofs 2019; cf. Chalmers 2017)",
}.items()}
NAME = namer(LABELS)
# Named view on the exact drop: the doctrine names live here, not on the single-drop label, so
# that a reader who also drops QUALIA is not named a dualist.
CORES = {frozenset(k): v for k, v in [
    ({"NOEMERGENCE"}, "emergence: consciousness arises from what lacks it: from protophenomenal "
                      "properties, from physical properties, or as a new non-physical property "
                      "(panprotopsychism: Chalmers 2015; emergent dualism: Hasker 1999)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
