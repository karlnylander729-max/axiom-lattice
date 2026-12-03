"""Personal identity cluster: fission, what matters, animals, souls and brains.

Shares atom N (mental states are non-physical) with mind, and imports ENDURANCE
(atom Tp) from persistence: multiple occupancy (two people share one body before a
fission) needs people with temporal parts.
Run: uv run identity.py
"""
import persistence
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ENDURANCE = next(a for a in persistence.AXIOMS if a.id == "ENDURANCE")

ATOMS = atoms("Ps", "Fi", "On", "Ib", "Mt", "Ab", "So", "N", "Bv", "Tp")

AXIOMS = [
    Axiom("PSYCH", "Psychological continuity suffices for personal identity over time.", "Ps",
          lambda w: w["Ps"],
          sources="Locke 1694"),
    Axiom("FISSION", "Fission is possible.", "Fi", lambda w: w["Fi"]),
    Axiom("ONEORIGINAL", "In fission, exactly one person exists before the fission: the "
          "original.", "On", lambda w: w["On"],
          sources="denied by Lewis 1976 (multiple occupancy)"),
    Axiom("BRANCH", "If psychological continuity suffices for personal identity over time, "
          "fission is possible, and exactly one person exists before the fission, the original "
          "is identical to both later people.",
          "Ps ∧ Fi ∧ On → Ib", lambda w: not (w["Ps"] and w["Fi"] and w["On"]) or w["Ib"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.BRANCH"),
    Axiom("ONEONE", "No one can be identical to two distinct people.", "¬Ib",
          lambda w: not w["Ib"],
          proof="lean/Metaphysics.lean: Fission.ONEONE"),
    Axiom("FISSIONGOOD", "Fission is about as good as ordinary survival.", "Mt",
          lambda w: w["Mt"],
          sources="Parfit 1984"),
    Axiom("IDMATTERS", "If fission keeps what matters in survival and exactly one person exists "
          "before the fission, the original is identical to both later people.", "Mt ∧ On → Ib",
          lambda w: not (w["Mt"] and w["On"]) or w["Ib"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.IDMATTERS"),
    ENDURANCE,
    Axiom("SHAREDSTAGES", "If more than one person exists before a fission, objects persist by "
          "having temporal parts.", "¬On → Tp", lambda w: w["On"] or w["Tp"],
          sources="Lewis 1976",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SHAREDSTAGES"),
    Axiom("ANIMAL", "We are human animals.", "Ab", lambda w: w["Ab"],
          sources="Olson 1997"),
    Axiom("ANIMALBIO", "Animals persist by biology, not psychology.", "Ab → ¬Ps",
          lambda w: not w["Ab"] or not w["Ps"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.ANIMALBIO"),
    Axiom("SOUL", "We are immaterial souls.", "So", lambda w: w["So"],
          sources="Swinburne 1984"),
    Axiom("SOULNOTPSY", "If we are souls, we persist by soul identity, not psychology.", "So → ¬Ps",
          lambda w: not w["So"] or not w["Ps"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULNOTPSY"),
    Axiom("SOULNONPHYS", "If we are souls, the mental is non-physical.", "So → N",
          lambda w: not w["So"] or w["N"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULNONPHYS"),
    Axiom("ONEKIND", "We are not both animals and immaterial souls.", "¬(Ab ∧ So)",
          lambda w: not (w["Ab"] and w["So"]),
          proof="lean/Metaphysics.lean: Mereology.ONEKIND"),
    Axiom("BRAIN", "We go where our brain goes: personal identity over time consists in "
          "having the same brain.", "Bv", lambda w: w["Bv"],
          sources="Nagel 1986; McMahan 2002"),
    Axiom("BRAINPSY", "If we go where our brain goes, psychological continuity does not suffice "
          "for personal identity over time.", "Bv → ¬Ps", lambda w: not w["Bv"] or not w["Ps"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.BRAINPSY"),
    Axiom("ANIMALBRAIN", "If we are human animals, we do not go where our brain goes.",
          "Ab → ¬Bv", lambda w: not w["Ab"] or not w["Bv"],
          sources="Olson 1997",
          proof="lean/AuditMetaphysics.lean: MetaAudit.ANIMALBRAIN"),
    Axiom("SOULBRAIN", "If we are immaterial souls, we do not go where our brain goes.",
          "So → ¬Bv", lambda w: not w["So"] or not w["Bv"],
          sources="Swinburne 1984",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULBRAIN"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PSYCH": "psychology does not suffice",
    "FISSION": "fission is impossible",
    "ONEORIGINAL": "two people share one body before fission (multiple occupancy: Lewis 1976)",
    "BRANCH": "no-branching clause (Parfit, Shoemaker)",
    "ONEONE": "the original is both",
    "IDMATTERS": "identity is not what matters (Parfit)",
    "FISSIONGOOD": "fission is worse than ordinary survival",
    "ENDURANCE": "people have temporal parts",
    "SHAREDSTAGES": "two people share one body, without temporal parts",
    "ANIMAL": "we are not animals",
    "ANIMALBIO": "animals persist psychologically",
    "SOUL": "no souls",
    "SOULNOTPSY": "souls persist psychologically",
    "ONEKIND": "we are both animal and soul",
    "BRAIN": "we do not simply go where our brain goes",
    "BRAINPSY": "the brain and psychology both suffice",
    "ANIMALBRAIN": "the animal goes where its brain goes",
    "SOULBRAIN": "a soul goes where its brain goes",
}.items()}
LABELS[frozenset({"ANIMAL", "SOUL"})] = (
    "we are neither animals nor souls (constitution view: Baker 2000)")
NAME = namer(LABELS)

# Familiar views, in textbook order: what we are, then fission, then what matters.
# A position is named when these cover its drops (export.matched_cores). Every view but
# the physical continuity view rejects BRAIN.
CORES = {frozenset(k): v for k, v in [
    ({"PSYCH", "SOUL", "BRAIN"}, "animalism (Olson 1997; Snowdon 2014)"),
    ({"ANIMAL", "PSYCH", "BRAIN"}, "soul view (Swinburne 1984)"),
    ({"ANIMAL", "PSYCH", "SOUL"}, "physical continuity view: we go where our brain goes "
                                  "(Nagel 1986; McMahan 2002)"),
    ({"ANIMAL", "SOUL", "BRAIN", "BRANCH"}, "psychological continuity view (Locke 1694; Parfit 1984; "
                                            "Shoemaker 1984)"),
    ({"BRANCH", "IDMATTERS", "ANIMAL", "SOUL", "BRAIN"}, "psychological continuity view: fission "
                                                         "keeps what matters (no-branching clause: "
                                                         "Parfit 1984)"),
    ({"ONEORIGINAL", "ENDURANCE", "ANIMAL", "SOUL", "BRAIN"},
     "multiple occupancy: two people share one body before fission, as persons with temporal "
     "parts (Lewis 1976)"),
    ({"IDMATTERS"}, "identity is not what matters (Parfit 1984)"),
    ({"FISSIONGOOD"}, "identity is what matters (Johnston 1997)"),
]}
# The constitution view (Baker 2000) shares the drops of the psychological continuity view
# (we are not animals, souls or brains), but Baker ties persistence to the same first-person
# perspective, not to psychological continuity, so it is a rival line beside that view, not a
# main view whose plain line would join the continuity sentence.
ALSO = {frozenset({"ANIMAL", "SOUL", "BRAIN", "BRANCH"}): (
    "constitution view: we are persons that an animal body makes up, not the animal itself "
    "(cf. Baker 2000)",)}
# Lewis 1976 holds that identity matters and that fission is not bad: before fission two
# people share one body (multiple occupancy), each a whole with temporal parts. He keeps
# PSYCH, BRANCH, ONEONE, FISSIONGOOD and IDMATTERS and rejects ONEORIGINAL and ENDURANCE
# (and, as a psychological view, ANIMAL, SOUL and BRAIN). The core holds all five drops, so
# the psychological continuity core inside it does not join the name; nor does it join
# Parfit's, which holds the same drops plus IDMATTERS.


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
