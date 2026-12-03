"""Meaning of life cluster: subjectivism, objectivism and nihilism about
meaning in life.

Shares atom Y (God exists) with theology. Whether a meaningful life needs God
(atom Mj) is its own atom, so rejecting that need does not assert that God does
not exist. Run: uv run meaning_of_life.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ml", "Mo", "Sy", "Ci", "Y", "Mj", "Vo")

AXIOMS = [
    Axiom("MEANINGFUL", "Some people live a meaningful life.", "Ml", lambda w: w["Ml"]),
    Axiom("SISYPHUS", "If meaning needs no objective value, Sisyphus, who loves rolling his "
          "stone, lives a meaningful life.", "¬Mo → Sy", lambda w: w["Mo"] or w["Sy"],
          sources="Taylor 1970",
          proof="lean/AuditEthics.lean: EthLife.SISYPHUS"),
    Axiom("NOTSISYPHUS", "Even if he loves it, Sisyphus does not live a meaningful life.", "¬Sy",
          lambda w: not w["Sy"],
          sources="cf. Wolf 2010"),
    Axiom("NOOBJVALUE", "If a meaningful life needs engagement with things of objective "
          "value, no life is meaningful.", "Mo → ¬Ml", lambda w: not w["Mo"] or not w["Ml"],
          sources="cf. Mackie 1977",
          proof="lean/AuditEthics.lean: EthLife.NOOBJVALUE"),
    Axiom("COSMICNEED", "A life is meaningful only if what we do matters when seen against the "
          "whole universe.", "Ml → ¬Ci", lambda w: not w["Ml"] or not w["Ci"],
          proof="lean/AuditEthics.lean: EthLife.COSMICNEED"),
    Axiom("COSMIC", "Nothing we do matters when seen against the whole universe.", "Ci",
          lambda w: w["Ci"],
          sources="cf. Nagel 1971"),
    Axiom("GODNEED", "A meaningful life needs God.", "Mj", lambda w: w["Mj"],
          sources="cf. Tolstoy 1882; Cottingham 2003"),
    Axiom("MEANINGGOD", "If a meaningful life needs God and some people live a meaningful life, "
          "God exists.", "Mj ∧ Ml → Y", lambda w: not (w["Mj"] and w["Ml"]) or w["Y"],
          proof="lean/AuditEthics.lean: EthLife.MEANINGGOD"),
    Axiom("GODVALUE", "A meaningful life needs God only if objective value needs God: God "
          "matters to meaning as the source of objective value.", "Mj → Vo",
          lambda w: not w["Mj"] or w["Vo"],
          sources="cf. Cottingham 2003",
          proof="lean/AuditEthics.lean: EthLife.GODVALUE"),
    Axiom("NOGODVALUE", "Objective value does not need God: some things would have objective "
          "value even if God did not exist.", "¬Vo", lambda w: not w["Vo"],
          sources="Wielenberg 2005; Wolf 2010"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MEANINGFUL": "nihilism: no life is meaningful",
    "SISYPHUS": "meaning without objective value, yet not from love alone",
    "NOTSISYPHUS": "subjectivism (Taylor 1970)",
    "NOOBJVALUE": "objectivism, including the hybrid view (Wolf 2010; Metz 2013)",
    "COSMICNEED": "meaning needs no cosmic significance (cf. Nagel 1971)",
    "COSMIC": "what we do matters on the cosmic scale (cf. Kahane 2014)",
    "GODNEED": "meaning does not need God",
    "MEANINGGOD": "meaning needs the idea of God, not God's existence",
    "GODVALUE": "God matters to meaning in another way, such as immortality or purpose",
    "NOGODVALUE": "objective value needs God",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop: the objective-value answer, the subjective one and
# the theistic one. The secular views drop GODNEED in the logic: objective value does not need
# God, and meaning needs God only through value.
CORES = {frozenset(k): v for k, v in [
    ({"COSMICNEED", "NOOBJVALUE", "GODNEED"}, "objectivism, including the hybrid view: meaning needs "
                                   "engagement with things of objective value (Wolf 2010; "
                                   "Metz 2013)"),
    ({"COSMICNEED", "NOTSISYPHUS", "GODNEED"}, "subjectivism: meaning comes from loving what one does "
                                    "(Taylor 1970)"),
    ({"COSMIC", "NOOBJVALUE", "NOGODVALUE"}, "the theistic view: God gives life objective and cosmic "
                               "meaning (Cottingham 2003)"),
    # Nihilism stays unnamed: a named position needs a sure holder (ENCODING_REVIEW.md).
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
