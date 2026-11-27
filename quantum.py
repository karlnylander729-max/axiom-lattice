"""Quantum mechanics cluster: the measurement problem. Encodes the
trilemma (a complete wave function, linear dynamics, determinate
outcomes), the preferred frame that hidden variables need, the theorem
against an epistemic wave function, and the probability problem for
many worlds.

Shares atom Qr (irreducible chance) with sufficient reason.
Run: uv run quantum.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Wq", "Lq", "Dq", "Hq", "We", "Fv", "Os", "Qr", "Bq")

AXIOMS = [
    Axiom("COMPLETE", "The wave function of a system describes all of its physical properties.",
          "Wq", lambda w: w["Wq"],
          sources="Maudlin 1995 (premise 1.A)"),
    Axiom("LINEAR", "The wave function always changes by the linear dynamics, never by collapse.",
          "Lq", lambda w: w["Lq"],
          sources="Maudlin 1995 (premise 1.B)"),
    Axiom("DETERMINATE", "Every measurement has a single determinate outcome.", "Dq",
          lambda w: w["Dq"],
          sources="Maudlin 1995 (premise 1.C)"),
    Axiom("MEASUREMENTPROBLEM", "If the wave function is complete and always changes linearly, "
          "a measurement leaves the device in a sum of states, each showing a different outcome, "
          "so it has no single determinate outcome.", "¬(Wq ∧ Lq ∧ Dq)",
          lambda w: not (w["Wq"] and w["Lq"] and w["Dq"]),
          sources="Maudlin 1995",
          proof="lean/Metaphysics.lean: Quantum.MEASUREMENTPROBLEM"),
    Axiom("INCOMPLETE", "If the wave function is not complete, either further variables complete "
          "it, e.g. the locations of particles, or it does not describe a physical state at all.",
          "¬Wq → Hq ∨ We", lambda w: w["Wq"] or w["Hq"] or w["We"],
          proof="lean/AuditScience.lean: SciQuantum.INCOMPLETE"),
    Axiom("FOLIATION", "Hidden variables that reproduce the predictions of quantum mechanics need "
          "a preferred frame of simultaneity.", "Hq → Fv",
          lambda w: not w["Hq"] or w["Fv"],
          sources="Maudlin 2011; cf. Bell 1964 (nonlocality)",
          proof="lean/AuditScience.lean: SciQuantum.FOLIATION"),
    Axiom("NOFRAME", "No preferred frame of simultaneity exists: relativity treats all frames "
          "alike.", "¬Fv", lambda w: not w["Fv"],
          sources="Einstein 1905"),
    Axiom("PSIONTIC", "If the wave function were only information about real physical states, "
          "then, given that systems prepared independently have independent states, quantum "
          "predictions would fail; so it is not only information about such states.",
          "We → ¬Os", lambda w: not w["We"] or not w["Os"],
          sources="Pusey, Barrett & Rudolph 2012",
          proof="lean/AuditScience.lean: SciQuantum.PSIONTIC"),
    Axiom("REALSTATES", "The systems that quantum mechanics describes have real physical states.",
          "Os", lambda w: w["Os"]),
    Axiom("COLLAPSECHANCE", "If the wave function collapses, the collapse picks its outcome by "
          "irreducible chance.", "¬Lq → Qr", lambda w: w["Lq"] or w["Qr"],
          sources="Ghirardi, Rimini & Weber 1986",
          proof="lean/AuditScience.lean: SciQuantum.COLLAPSECHANCE"),
    Axiom("PROBRULE", "The probabilities that quantum mechanics gives for measurement outcomes "
          "are genuine probabilities of what will happen.", "Bq", lambda w: w["Bq"]),
    Axiom("BRANCHPROBABILITY", "If measurements have no single outcome, every outcome happens, "
          "so the probabilities are not probabilities of what will happen.", "¬Dq → ¬Bq",
          lambda w: w["Dq"] or not w["Bq"],
          sources="Albert 2010; Price 2010",
          proof="lean/AuditScience.lean: SciQuantum.BRANCHPROBABILITY"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"LINEAR"}): "collapse theories: the wave function sometimes collapses "
                           "(GRW: Ghirardi, Rimini & Weber 1986; Penrose 1996)",
    frozenset({"COMPLETE", "NOFRAME"}): "hidden variables: particles have exact locations, with "
                                        "a preferred frame (pilot wave: Bohm 1952; Dürr, Goldstein "
                                        "& Zanghì 1992)",
    frozenset({"COMPLETE", "REALSTATES"}): "epistemic view: the wave function is an agent's "
                                           "information, not a physical state (QBism: Fuchs 2010)",
    frozenset({"COMPLETE", "PSIONTIC"}): "epistemic view with real states beneath it (Spekkens "
                                         "2007; Leifer 2014)",
    frozenset({"COMPLETE", "FOLIATION"}): "hidden variables without a preferred frame",
    frozenset({"COMPLETE", "INCOMPLETE"}): "the wave function is incomplete, and nothing "
                                           "completes it",
    frozenset({"DETERMINATE", "BRANCHPROBABILITY"}): "many worlds: every outcome happens, in "
        "branches, and probability is subjective uncertainty about which branch (Everett 1957; "
        "Saunders 1998; Vaidman 1998; Wallace 2012)",
    frozenset({"DETERMINATE", "PROBRULE"}): "many worlds: rational weights over branches, not "
        "probabilities (Deutsch 1999; Greaves 2004)",
    frozenset({"MEASUREMENTPROBLEM"}): "no measurement problem",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
