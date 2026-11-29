"""Personal identity cluster: fission, what matters, animals and souls.

Shares atom N (mental states are non-physical) with mind.
Run: uv run identity.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ps", "Fi", "Ib", "Mt", "Ab", "So", "N")

AXIOMS = [
    Axiom("PSYCH", "Psychological continuity suffices for survival.", "Ps",
          lambda w: w["Ps"],
          sources="Locke 1694"),
    Axiom("FISSION", "Fission is possible.", "Fi", lambda w: w["Fi"]),
    Axiom("BRANCH", 'If psychological continuity suffices for survival and fission is possible, the original survives fission as both later people.',
          "Ps ∧ Fi → Ib", lambda w: not (w["Ps"] and w["Fi"]) or w["Ib"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.BRANCH"),
    Axiom("ONEONE", "No one can be identical to two distinct people.", "¬Ib",
          lambda w: not w["Ib"],
          proof="lean/Metaphysics.lean: Fission.ONEONE"),
    Axiom("FISSIONGOOD", "Fission is about as good as ordinary survival.", "Mt",
          lambda w: w["Mt"],
          sources="Parfit 1984"),
    Axiom("IDMATTERS", "Only identity keeps what matters.", "Mt → Ib",
          lambda w: not w["Mt"] or w["Ib"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.IDMATTERS"),
    Axiom("ANIMAL", "We are human animals.", "Ab", lambda w: w["Ab"],
          sources="Olson 1997"),
    Axiom("ANIMALBIO", "Animals persist by biology, not psychology.", "Ab → ¬Ps",
          lambda w: not w["Ab"] or not w["Ps"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.ANIMALBIO"),
    Axiom("SOUL", "We are immaterial souls.", "So", lambda w: w["So"],
          sources="Swinburne 1984"),
    Axiom("SOULNOTPSY", "Souls persist by soul identity, not psychology.", "So → ¬Ps",
          lambda w: not w["So"] or not w["Ps"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULNOTPSY"),
    Axiom("SOULNONPHYS", "If we are souls, the mental is non-physical.", "So → N",
          lambda w: not w["So"] or w["N"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULNONPHYS"),
    Axiom("ONEKIND", "We are not both animals and immaterial souls.", "¬(Ab ∧ So)",
          lambda w: not (w["Ab"] and w["So"]),
          proof="lean/Metaphysics.lean: Mereology.ONEKIND"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PSYCH": "psychology does not suffice",
    "FISSION": "fission is impossible",
    "BRANCH": "no-branching clause or multiple occupancy (Parfit, Shoemaker; Lewis)",
    "ONEONE": "the original is both",
    "IDMATTERS": "identity is not what matters (Parfit)",
    "FISSIONGOOD": "fission is worse than ordinary survival",
    "ANIMAL": "we are not animals",
    "ANIMALBIO": "animals persist psychologically",
    "SOUL": "no souls",
    "SOULNOTPSY": "souls persist psychologically",
    "ONEKIND": "we are both animal and soul",
}.items()}
LABELS[frozenset({"ANIMAL", "SOUL"})] = (
    "we are neither animals nor souls (constitution view: Baker 2000)")
NAME = namer(LABELS)

# Familiar views, in textbook order: what we are, then fission, then what matters.
# A position is named when these cover its drops (export.matched_cores).
CORES = {frozenset(k): v for k, v in [
    ({"PSYCH", "SOUL"}, "animalism (Olson 1997; Snowdon 2014)"),
    ({"ANIMAL", "SOUL"}, "constitution view (Baker 2000)"),
    ({"ANIMAL", "PSYCH"}, "soul view (Swinburne 1984)"),
    ({"BRANCH"}, "psychological continuity view (Locke 1694; Parfit 1984; Shoemaker 1984)"),
    ({"BRANCH", "IDMATTERS"}, "psychological continuity view: fission keeps what matters "
                              "(no-branching clause: Parfit 1984; multiple occupancy: Lewis 1976)"),
    ({"IDMATTERS"}, "identity is not what matters (Parfit 1984)"),
    ({"FISSIONGOOD"}, "identity is what matters (Johnston 1997)"),
]}
# Lewis 1976 holds that identity matters and that fission is not bad: before fission two
# people share one body (multiple occupancy). He keeps ONEONE and FISSIONGOOD, so in this
# encoding he rejects BRANCH and IDMATTERS (Ib reads "the original survives as both", which
# presupposes one original). He is cited only on that core, never where fission is worse.


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
