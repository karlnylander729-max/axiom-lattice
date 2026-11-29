"""Ought implies can cluster: self-made inability, moral dilemmas and
determinism.

Shares atom L (leeway) with free will. Run: uv run ought_can.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Oi", "Gi", "Si", "Wd", "L", "Dl", "Gm")

AXIOMS = [
    Axiom("OIC", "Ought implies can: one ought to do something only if one can do it.", "Oi",
          lambda w: w["Oi"],
          sources="cf. Kant 1781"),
    Axiom("GUIDEOUGHT", "A moral ought must be able to guide the choice of the one it applies "
          "to.", "Gi", lambda w: w["Gi"]),
    Axiom("GUIDEOIC", "An ought that cannot be carried out cannot guide choice, so ought implies "
          "can.", "Gi → Oi", lambda w: not w["Gi"] or w["Oi"],
          proof="lean/AuditEthics.lean: EthOught.GUIDEOIC"),
    Axiom("SELFDISABLED", "Someone who has made himself unable to keep a promise still ought "
          "to keep it.", "Si", lambda w: w["Si"],
          sources="Sinnott-Armstrong 1984"),
    Axiom("SELFDISABLEDOIC", "If so, one can be obliged to do what one cannot do.", "Si → ¬Oi",
          lambda w: not w["Si"] or not w["Oi"],
          sources="Sinnott-Armstrong 1984",
          proof="lean/AuditEthics.lean: EthOught.SELFDISABLEDOIC"),
    Axiom("WRONGDOING", "Some people act wrongly.", "Wd", lambda w: w["Wd"]),
    Axiom("OICLEEWAY", "If ought implies can, one acts wrongly only if one could have done "
          "otherwise.", "Oi ∧ ¬L → ¬Wd", lambda w: not (w["Oi"] and not w["L"]) or not w["Wd"],
          sources="Haji 2002; cf. Widerker 1991",
          proof="lean/AuditEthics.lean: EthOught.OICLEEWAY"),
    Axiom("DILEMMAS", "Genuine moral dilemmas exist.", "Dl", lambda w: w["Dl"],
          sources="Williams 1965; Marcus 1980"),
    Axiom("AGGLOMERATION", "If one ought to do each of two things, one ought to do both.", "Gm",
          lambda w: w["Gm"]),
    Axiom("OICDILEMMA", "If ought implies can and oughts combine, no genuine moral dilemma "
          "exists: one would be obliged to do both things and could not.", "Oi ∧ Gm → ¬Dl",
          lambda w: not (w["Oi"] and w["Gm"]) or not w["Dl"],
          sources="Williams 1965; McConnell 1978",
          proof="lean/Logic.lean: Dilemma.OICDILEMMA"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "OIC": "ought does not imply can",
    "GUIDEOUGHT": "an ought need not guide",
    "GUIDEOIC": "an ought can guide toward the impossible",
    "SELFDISABLED": "self-made inability cancels the ought",
    "SELFDISABLEDOIC": "the ought held while one still could (time-indexed ought implies can)",
    "WRONGDOING": "no one acts wrongly",
    "OICLEEWAY": "wrongdoing without leeway",
    "DILEMMAS": "no genuine moral dilemmas",
    "AGGLOMERATION": "oughts do not combine (Williams 1965)",
    "OICDILEMMA": "dilemmas with combined oughts",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"SELFDISABLEDOIC"}, "time-indexed ought implies can (Zimmerman 1996)"),
    ({"AGGLOMERATION"}, "oughts do not combine (Williams 1965)"),
    ({"DILEMMAS"}, "no genuine moral dilemmas (McConnell 1978; Conee 1982)"),
    ({"OIC"}, "ought does not imply can (Sinnott-Armstrong 1984; Graham 2011)"),
    ({"SELFDISABLED"}, "strict ought implies can: self-made inability cancels the ought "
                       "(Howard-Snyder 2006)"),
]}
# Secondary for those who deny ought implies can: which link to guidance they give up.
SIDE = {frozenset(k): v for k, v in [
    ({"GUIDEOUGHT"}, "an ought need not guide"),
    ({"GUIDEOIC"}, "an ought can guide toward the impossible"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
