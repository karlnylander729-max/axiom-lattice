"""Other minds cluster: which beings are conscious? Encodes rival criteria
as arguments about two hard cases, a digital computer with a brain's
functional organization and fish: organizational invariance, the
biological view and integrated information theory for the first, the
argument from analogy and the cortex view for the second.

Shares atom Fn (functionalism) with machine_minds: functionalism implies
organizational invariance. Run: uv run other_minds.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Og", "Fn", "Bs", "Kd", "Iu", "Di", "Fr", "Fu", "Ce")

AXIOMS = [
    Axiom("ORGANIZATIONALINVARIANCE", 'By the laws of nature, any system with the same fine-grained functional organization as a conscious being is conscious.', "Og",
          lambda w: w["Og"],
          sources="Chalmers 1996 (fading qualia)"),
    Axiom("FUNCTIONALORGANIZATION", "If mental states are functional roles, a functional "
          "duplicate of a conscious being is conscious.", "Fn → Og",
          lambda w: not w["Fn"] or w["Og"],
          proof="lean/Experience.lean: Machine.FUNCTIONALORGANIZATION"),
    Axiom("BRAINSIMULATION", "Some possible digital computer has the same fine-grained functional "
          "organization as a human brain.", "Bs", lambda w: w["Bs"]),
    Axiom("ORGANIZEDCOMPUTER", "If so, given organizational invariance, some possible digital "
          "computer is conscious by running the right program.", "Og ∧ Bs → Kd",
          lambda w: not (w["Og"] and w["Bs"]) or w["Kd"],
          proof="lean/Experience.lean: Machine.ORGANIZEDCOMPUTER"),
    Axiom("BIOLOGICALVIEW", "Running a program alone does not make a digital computer "
          "conscious: consciousness needs causal powers like those of brains.", "¬Kd",
          lambda w: not w["Kd"],
          sources="cf. Searle 1980; Searle 1992"),
    Axiom("IIT", "A system is conscious exactly when it has integrated information.", "Iu",
          lambda w: w["Iu"],
          sources="Tononi 2004"),
    Axiom("DIGITALINTEGRATION", "A digital computer, running any program, has almost no "
          "integrated information.", "Di", lambda w: w["Di"],
          sources="Tononi & Koch 2015"),
    Axiom("IITCOMPUTER", "If so, given integrated information theory, no possible digital "
          "computer is conscious by running a program.", "Iu ∧ Di → ¬Kd",
          lambda w: not (w["Iu"] and w["Di"]) or not w["Kd"],
          sources="Tononi & Koch 2015",
          proof="lean/Experience.lean: Machine.IITCOMPUTER"),
    Axiom("FISHPAIN", "Fish respond to injury as we do in pain: they trade pain against reward, "
          "and painkillers change their behaviour.", "Fr", lambda w: w["Fr"],
          sources="Sneddon 2003"),
    Axiom("ANALOGY", "Beings that behave as we do when we are conscious are conscious (argument "
          "from analogy).", "Fr → Fu", lambda w: not w["Fr"] or w["Fu"],
          sources="Mill 1865",
          proof="lean/AuditMind.lean: MindAudit.ANALOGY"),
    Axiom("CORTEX", "Only animals with a cortex like ours are conscious.", "Ce",
          lambda w: w["Ce"],
          sources="Key 2016"),
    Axiom("CORTEXFISH", "Fish have no cortex like ours, so they are not conscious.", "Ce → ¬Fu",
          lambda w: not w["Ce"] or not w["Fu"],
          proof="lean/AuditMind.lean: MindAudit.CORTEXFISH"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"ORGANIZATIONALINVARIANCE"}): "biological or integrated-information criterion: "
                                             "functional organization does not fix "
                                             "consciousness (Searle 1992; Tononi & Koch 2015)",
    frozenset({"BRAINSIMULATION"}): "no digital computer can match a brain's functional "
                                    "organization",
    frozenset({"ORGANIZEDCOMPUTER"}): "a matching computer would still not be conscious",
    frozenset({"BIOLOGICALVIEW", "IIT"}): "functional criterion: a digital computer with a brain's "
                                          "organization would be conscious (Chalmers 1996)",
    frozenset({"BIOLOGICALVIEW", "DIGITALINTEGRATION"}): "functional criterion with integrated "
                                                         "information in computers",
    frozenset({"BIOLOGICALVIEW", "IITCOMPUTER"}): "functional criterion that keeps integrated "
                                                  "information theory",
}
MODIFIERS = {
    "FISHPAIN": "fish do not respond as we do in pain",
    "ANALOGY": "behaviour is no sure sign of consciousness",
    "CORTEX": "consciousness without a cortex, so fish are conscious (Merker 2007; Birch 2020)",
    "CORTEXFISH": "fish have structures that do a cortex's work",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop: one per answer on computers, then on fish.
CORES = {frozenset(k): v for k, v in [
    ({"BIOLOGICALVIEW", "IIT"}, "strong AI (Chalmers 1996; Dennett 1991)"),
    # Two rival views share this drop set (they disagree on what besides function matters).
    ({"ORGANIZATIONALINVARIANCE"}, "consciousness depends on physical make-up, not functional "
                                   "organization (biological naturalism: Searle 1992; integrated "
                                   "information theory: Tononi 2004; Tononi & Koch 2015)"),
    ({"BRAINSIMULATION"}, "the brain's working cannot be computed (Penrose 1989; Penrose 1994)"),
    ({"CORTEX"}, "the subcortical view of consciousness (Merker 2007)"),
    ({"ANALOGY"}, "fish do not feel pain (Key 2016)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
