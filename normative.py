"""Normative concepts cluster: which of reason, value, ought and fit is the
most basic normative concept.

Shares atom Ac with normative ethics. Run: uv run normative.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Rf", "Vf", "Of", "Tf", "Wk", "Ac")

AXIOMS = [
    Axiom("SOMEBASIC", "Some normative concept is more basic than all the others.",
          "Rf ∨ Vf ∨ Of ∨ Tf", lambda w: w["Rf"] or w["Vf"] or w["Of"] or w["Tf"],
          proof="lean/AuditEthics.lean: EthCore.SOMEBASIC"),
    Axiom("BUCKPASSING", "Being good is having features that give reasons to respond in "
          "favour, so value is not the most basic.", "¬Vf", lambda w: not w["Vf"],
          sources="Scanlon 1998"),
    Axiom("OUGHTREASON", "What one ought to do is what one has most reason to do, so ought is "
          "not the most basic.", "¬Of", lambda w: not w["Of"],
          sources="Parfit 2011; Scanlon 2014"),
    Axiom("REASONEXPLAIN", "A reason is a fact that explains why one ought, so reasons are not "
          "the most basic.", "¬Rf", lambda w: not w["Rf"],
          sources="Broome 2004; Broome 2013"),
    Axiom("WRONGKIND", "A demon who will punish us unless we admire him gives us reason to "
          "admire him, though he is not admirable.", "Wk", lambda w: w["Wk"],
          sources="Crisp 2000; Rabinowicz & Rønnow-Rasmussen 2004"),
    Axiom("WKRFIT", "So only reasons of the right kind ground value, and only fit marks out "
          "the right kind: reasons are not the most basic.", "Wk → ¬Rf",
          lambda w: not w["Wk"] or not w["Rf"],
          sources="cf. Chappell 2012; McHugh & Way 2016",
          proof="lean/AuditEthics.lean: EthCore.WKRFIT"),
    Axiom("FITACTS", "Fit concerns attitudes, not acts, so it cannot ground what we ought to do.",
          "¬Tf", lambda w: not w["Tf"]),
    Axiom("CONSPRIORITY", "Act consequentialism defines the right from the good, so ought is "
          "not the most basic.", "Ac → ¬Of", lambda w: not w["Ac"] or not w["Of"],
          sources="cf. Rawls 1971",
          proof="lean/AuditEthics.lean: EthCore.CONSPRIORITY"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"SOMEBASIC"}): "no most basic concept (pluralism)",
    frozenset({"BUCKPASSING"}): "value-first (Moore 1903)",
    frozenset({"OUGHTREASON"}): "ought-first (Wedgwood 2007; Broome 2013)",
    frozenset({"FITACTS"}): "fittingness-first (Chappell 2012; McHugh & Way 2016)",
    frozenset({"REASONEXPLAIN"}): "reasons-first (Scanlon 2014; Parfit 2011; Schroeder 2021)",
    frozenset({"CONSPRIORITY"}): "consequentialism with ought basic",
}
MODIFIERS = {
    "WRONGKIND": "the demon gives reasons only to desire to admire (Parfit 2011)",
    "WKRFIT": "the right kind of reasons marked out without fit (Schroeder 2010)",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
