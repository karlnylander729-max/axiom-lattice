"""Rational disagreement cluster: uniqueness, permissivism and conciliation.

No shared atoms. Run: uv run disagreement.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Un", "Lu", "Eq", "Mg")

AXIOMS = [
    Axiom("REASONABLEDIS", 'Some evidence does not make exactly one attitude toward a proposition rational.', "¬Un",
          lambda w: not w["Un"],
          sources="Rosen 2001"),
    Axiom("PERMLUCK", "If evidence allows more than one rational attitude, luck alone can fix "
          "which one we hold.", "¬Un → Lu", lambda w: w["Un"] or w["Lu"],
          sources="White 2005",
          proof="lean/AuditEpistemology.lean: AEDisagree.PERMLUCK"),
    Axiom("NOLUCK", "Luck alone cannot fix which rational attitude we hold.", "¬Lu",
          lambda w: not w["Lu"],
          sources="White 2005"),
    Axiom("EQUALWEIGHT", "On learning that an epistemic peer disagrees, one ought to give the "
          "peer's view the same weight as one's own (conciliationism).", "Eq", lambda w: w["Eq"],
          sources="Elga 2007; Christensen 2007"),
    Axiom("METADISAGREE", "Epistemic peers disagree about how to respond to disagreement.",
          "Mg", lambda w: w["Mg"]),
    Axiom("SELFUNDERMINE", "If peers disagree about conciliationism, applied to itself it tells "
          "us to give it up, so it cannot be correct.", "¬(Eq ∧ Mg)",
          lambda w: not (w["Eq"] and w["Mg"]),
          sources="Elga 2010",
          proof="lean/AuditEpistemology.lean: AEDisagree.SELFUNDERMINE"),
    Axiom("PERMSTEAD", "If evidence allows more than one rational attitude, a disagreeing peer "
          "can be as rational as oneself, so one need not move toward the peer's view.",
          "¬Un → ¬Eq", lambda w: w["Un"] or not w["Eq"],
          proof="lean/AuditEpistemology.lean: AEDisagree.PERMSTEAD"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"REASONABLEDIS"}): "uniqueness: no rational disagreement on shared evidence "
                                  "(Feldman 2007; White 2005)",
    frozenset({"PERMLUCK"}): "permissivism without luck",
    frozenset({"NOLUCK"}): "permissivism: luck in rational attitudes is harmless",
}
MODIFIERS = {
    "EQUALWEIGHT": "steadfastness (Kelly 2005)",
    "METADISAGREE": "no peer disagreement about disagreement",
    "SELFUNDERMINE": "conciliationism exempts itself (Elga 2010)",
    "PERMSTEAD": "conciliation without uniqueness (Christensen 2016)",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: one per answer on uniqueness, one per answer on peer disagreement.
CORES = {frozenset(k): v for k, v in [
    ({"REASONABLEDIS"}, "uniqueness (Feldman 2007; White 2005)"),
    ({"PERMLUCK"}, "interpersonal permissivism (Kelly 2014; Schoenfield 2014)"),
    ({"NOLUCK"}, "intrapersonal permissivism (Jackson 2021)"),
    ({"SELFUNDERMINE"}, "conciliationism (Elga 2007; Christensen 2007)"),
    ({"PERMSTEAD", "SELFUNDERMINE"}, "conciliationism without uniqueness (Christensen 2016)"),
    ({"EQUALWEIGHT"}, "the steadfast view (Kelly 2005; van Inwagen 1996)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
