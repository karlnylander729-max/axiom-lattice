"""Survival cases: teletransportation and mind uploading. Does one survive
being rebuilt from new cells, or being run on a computer?

The psychological view says yes to both; the duplication argument (a
replica made while the original lives is not the original, so the
replica is not the original when the original dies) says no; animalism
says the animal dies. Uploading adds a premise about machine
consciousness, and gradual uploading tests whether the speed of
replacement matters.

Imports PSYCH (atom Ps) and ANIMAL (atom Ab) from identity. A conscious
brain emulation (Uk) is a conscious digital computer (Kd, shared with
other_minds), so uploading meets the arguments against machine
consciousness. Run: uv run survival.py
"""
import identity
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

PSYCH = next(a for a in identity.AXIOMS if a.id == "PSYCH")
ANIMAL = next(a for a in identity.AXIOMS if a.id == "ANIMAL")

ATOMS = atoms("Ps", "Ab", "Tu", "Tv", "Uk", "Ue", "Ug", "Kd")

AXIOMS = [
    PSYCH,
    ANIMAL,
    Axiom("REPLICACONTINUOUS", "The replica that a teletransporter builds from new cells is "
          "psychologically continuous with the person scanned.", "Tu", lambda w: w["Tu"],
          sources="Parfit 1984, ch. 10"),
    Axiom("TELEPSYCH", 'If psychological continuity suffices for personal identity over time and the replica is psychologically continuous with the original, the person survives teletransportation.', "Ps ∧ Tu → Tv",
          lambda w: not (w["Ps"] and w["Tu"]) or w["Tv"],
          proof="lean/Experience.lean: Survival.TELEPSYCH"),
    Axiom("DUPLICATION", "A replica made while the original still lives is not the original; "
          "whether a later person is the original cannot depend on whether a rival exists; so the "
          "replica is never the original.", "¬Tv", lambda w: not w["Tv"],
          sources="Williams 1956-57; Parfit 1984, ch. 10 (branch-line case); Wiggins 1980; "
                  "Noonan 1989 (only x and y)"),
    Axiom("ANIMALTELE", "If we are human animals, teletransportation ends us: the animal is "
          "destroyed.", "Ab → ¬Tv", lambda w: not w["Ab"] or not w["Tv"],
          sources="Olson 1997",
          proof="lean/AuditMetaphysics.lean: MetaAudit.ANIMALTELE"),
    Axiom("UPLOADCONSCIOUS", "A computer emulation of a human brain would be conscious.", "Uk",
          lambda w: w["Uk"],
          sources="Chalmers 2010"),
    Axiom("UPLOADPSYCH", "If psychological continuity suffices for personal identity over time and "
          "a brain emulation would be conscious, the person survives uploading that destroys the brain.", "Ps ∧ Uk → Ue",
          lambda w: not (w["Ps"] and w["Uk"]) or w["Ue"],
          sources="Chalmers 2010",
          proof="lean/AuditMetaphysics.lean: MetaAudit.UPLOADPSYCH"),
    Axiom("UPLOADTELE", "Uploading that destroys the brain is teletransportation into a computer: "
          "whoever survives it survives teletransportation.", "Ue → Tv",
          lambda w: not w["Ue"] or w["Tv"],
          sources="Chalmers 2010",
          proof="lean/AuditMetaphysics.lean: MetaAudit.UPLOADTELE"),
    Axiom("GRADUAL", "If a brain emulation would be conscious, the person survives uploading in which "
          "computer parts replace the neurons one at a time: no single step ends the person.",
          "Uk → Ug", lambda w: not w["Uk"] or w["Ug"],
          sources="Chalmers 2010",
          proof="lean/AuditMetaphysics.lean: MetaAudit.GRADUAL"),
    Axiom("SAMEEND", 'Both kinds of uploading end with the same kind of computer state, so whoever survives gradual uploading also survives destructive uploading.', "Ug → Ue",
          lambda w: not w["Ug"] or w["Ue"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SAMEEND"),
    Axiom("ANIMALUPLOAD", 'If we are human animals, even gradual uploading ends us: a computer is no animal.', "Ab → ¬Ug", lambda w: not w["Ab"] or not w["Ug"],
          sources="Olson 1997",
          proof="lean/AuditMetaphysics.lean: MetaAudit.ANIMALUPLOAD"),
    Axiom("EMULATIONDIGITAL", "A computer emulation of a human brain runs on a possible digital "
          "computer: if the emulation would be conscious, some possible digital computer is "
          "conscious by running the right program.", "Uk → Kd", lambda w: not w["Uk"] or w["Kd"],
          sources="Chalmers 2010",
          proof="lean/AuditMetaphysics.lean: MetaAudit.EMULATIONDIGITAL"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PSYCH": "psychological continuity does not suffice",
    "ANIMAL": "we are not animals",
    "REPLICACONTINUOUS": "the replica is not psychologically continuous: continuity needs its "
                         "ordinary cause",
    "TELEPSYCH": "continuity suffices in general, but not in teletransportation",
    "DUPLICATION": "teletransportation is survival: who the replica is can depend on whether a "
                   "rival exists (closest continuer: Nozick 1981; Parfit 1984)",
    "ANIMALTELE": "an animal could survive teletransportation",
    "UPLOADCONSCIOUS": "an upload would not be conscious, so uploading is death (biological view: "
                       "Searle 1992)",
    "UPLOADPSYCH": "continuity and machine consciousness without survival of uploading",
    "UPLOADTELE": "uploading that destroys the brain is survival, though teletransportation is not",
    "GRADUAL": "even slow uploading is death",
    "SAMEEND": "slow uploading is survival, and uploading that destroys the brain is death "
               "(cf. Chalmers 2010)",
    "ANIMALUPLOAD": "an animal could survive slow replacement by computer parts",
    "EMULATIONDIGITAL": "a brain emulation could be conscious, but no digital computer could",
}.items()}
NAME = namer(LABELS)

# Familiar views, in textbook order: what we are, then teletransportation, then uploading.
CORES = {frozenset(k): v for k, v in [
    ({"PSYCH", "GRADUAL"}, "animalism (Olson 1997)"),
    ({"PSYCH", "UPLOADCONSCIOUS"}, "animalism and biological naturalism (Olson 1997; Searle 1992)"),
    ({"ANIMAL"}, "psychological continuity view (Locke 1694; Parfit 1984)"),
    # Parfit 1984 (ch. 10) names the narrow criterion but holds the wide one (any cause): not a holder.
    ({"REPLICACONTINUOUS"}, "narrow psychological criterion: continuity needs its ordinary cause (see Unger 1990)"),
    ({"DUPLICATION"}, "closest-continuer view (Nozick 1981)"),
    ({"UPLOADCONSCIOUS"}, "biological naturalism (Searle 1992)"),
    # Chalmers 2010 is optimistic about gradual uploading and undecided about destructive uploading: "see".
    ({"SAMEEND", "UPLOADPSYCH"}, "only gradual uploading is survival (see Chalmers 2010)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
