"""Well-being cluster: hedonism, desire satisfaction and the objective list.

Shares MACHINE and MACHINEHD (atoms Hd, Em) with hedonism.
Run: uv run wellbeing.py
"""
import hedonism
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

MACHINE = next(a for a in hedonism.AXIOMS if a.id == "MACHINE")
MACHINEHD = next(a for a in hedonism.AXIOMS if a.id == "MACHINEHD")

ATOMS = atoms("Hd", "Dw", "Ol", "Em", "Sg", "Rz")

AXIOMS = [
    Axiom("THREEVIEWS", "Well-being is experience (hedonism), desire satisfaction, or having "
          "the things on an objective list.", "Hd ∨ Dw ∨ Ol",
          lambda w: w["Hd"] or w["Dw"] or w["Ol"],
          sources="Parfit 1984",
          proof="lean/AuditEthics.lean: EthWell.THREEVIEWS"),
    MACHINE,
    MACHINEHD,
    Axiom("STRANGER", "If I desire that a stranger I met recover, and he does without my ever "
          "learning of it, my life goes no better.", "¬Sg", lambda w: not w["Sg"],
          sources="Parfit 1984"),
    Axiom("DESIRESTRANGER", "On the desire theory, that satisfied desire makes my life go "
          "better.", "Dw → Sg", lambda w: not w["Dw"] or w["Sg"],
          sources="Parfit 1984",
          proof="lean/AuditEthics.lean: EthWell.DESIRESTRANGER"),
    Axiom("RESONANCE", "Nothing is good for a person unless it engages what that person cares "
          "about, or would care about.", "Rz", lambda w: w["Rz"],
          sources="Railton 1986"),
    Axiom("LISTALIEN", "On the objective list, goods benefit a person who does not care about "
          "them and never would.", "Ol → ¬Rz", lambda w: not w["Ol"] or not w["Rz"],
          sources="cf. Railton 1986",
          proof="lean/AuditEthics.lean: EthWell.LISTALIEN"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "THREEVIEWS": "neither of the three pure views: a hybrid of enjoying the good, or "
                  "nature-fulfilment (Kagan 2009; Kraut 2007; see Parfit 1984)",
    "MACHINE": "hedonism: plug in (Crisp 2006)",
    "MACHINEHD": "hedonism, with reasons against plugging in that are not about well-being",
    "STRANGER": "unrestricted desire satisfaction",
    "DESIRESTRANGER": "desire satisfaction restricted to desires about one's own life "
                      "(Overvold 1980; see Parfit 1984)",
    "RESONANCE": "objective list theory (Finnis 1980; Fletcher 2013)",
    "LISTALIEN": "an objective list whose goods need engagement",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
