"""Libet cluster: does conscious will initiate action?

Shares atoms S (source freedom) with free will and C (mental causation)
with mind. Imports SOURCE from free will, so the veto view (free won't)
is a real response. Run: uv run libet.py
"""
import freewill
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

SOURCE = next(a for a in freewill.AXIOMS if a.id == "SOURCE")

ATOMS = atoms("Lb", "Cw", "S", "C", "Vt")

AXIOMS = [
    Axiom("RPPRECEDES", "The readiness-potential starts before the reported time of "
                   "conscious choice.",
          "Lb", lambda w: w["Lb"],
          sources="Libet 1983"),
    Axiom("RPINITIATES", "If the readiness potential starts before the reported time of "
          "conscious choice, conscious choices do not start our acts.",
          "Lb → ¬Cw", lambda w: not w["Lb"] or not w["Cw"],
          proof="lean/AuditMind.lean: MindAudit.RPINITIATES"),
    Axiom("CONSCIOUSWILL", "Conscious choices start our acts.", "Cw",
          lambda w: w["Cw"]),
    SOURCE,
    Axiom("SOURCEWILL", "Source freedom needs conscious will to start or veto "
          "our acts (contested).", "S → Cw ∨ Vt", lambda w: not w["S"] or w["Cw"] or w["Vt"],
          sources="Libet 1999; contested",
          proof="lean/AuditMind.lean: MindAudit.SOURCEWILL"),
    Axiom("VETONEURO", "Unconscious brain activity comes before the veto too, so the veto is "
          "not conscious will either.", "¬Vt", lambda w: not w["Vt"]),
    Axiom("WILLCAUSE", "If conscious choices start acts, mental states cause "
          "behaviour.", "Cw → C", lambda w: not w["Cw"] or w["C"],
          proof="lean/AuditMind.lean: MindAudit.WILLCAUSE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "RPPRECEDES": "the timing reports are unreliable (Banks & Isham 2009)",
    "RPINITIATES": "the readiness potential is not a choice (Mele 2009; Schurger 2012: neural noise)",
    "CONSCIOUSWILL": "conscious choices do not start our acts",
    "SOURCE": "no source freedom",
    "SOURCEWILL": "source freedom without conscious start or veto",
    "VETONEURO": "a conscious veto exists",
    "WILLCAUSE": "conscious start without mental causation",
}.items()}
LABELS |= {frozenset(k): v for k, v in [
    ({"CONSCIOUSWILL", "VETONEURO"}, "conscious will acts only by veto (free won't: Libet 1999)"),
    ({"CONSCIOUSWILL", "SOURCE"}, "conscious will is an illusion (Wegner 2002)"),
    ({"CONSCIOUSWILL", "SOURCEWILL"}, "free will without a conscious start (Dennett 2003)"),
]}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
