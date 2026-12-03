"""Causation cluster: the exclusion principle, difference-making, simple dependence,
transfer, and preemption.

PRODUCTION (id kept) is the step of the exclusion argument that beside a
sufficient cause another cause can only be a second sufficient cause (Kim). Kim's
own wording, "no effect has two distinct sufficient causes unless it is
overdetermined", is GENUINEOVER in mind.py (O → Od); this claim is the step that
makes a mental cause a second sufficient cause (lean/Exclusion.lean). It is not Hall's
production concept, on which both of two overdetermining causes produce the
effect. Mind imports it for Kim's exclusion argument.

DIFFMAKING (atom Ww) is difference-making in general: every cause makes a
difference to its effect, perhaps only with some facts held fixed (influence,
intervention). SIMPLEDEP (atom Cf) is simple counterfactual dependence
(lean/Metaphysics.lean: Causation.Cf), a special case (SIMPLEISDIFF, proven), so
PREEMPTFAIL is proved from that definition. Interventionist and influence views keep
DIFFMAKING and reject SIMPLEDEP. TRANSFER (atom Th) is the positive process view:
causation is the transfer of a conserved quantity (Salmon, Dowe).
Run: uv run causation.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Pr", "Ww", "Cf", "Pe", "Th")

PRODUCTION = Axiom("PRODUCTION", "If an effect has a sufficient cause, every other cause of it is "
                   "also a sufficient cause of it.",
                   "Pr", lambda w: w["Pr"],
                   sources="cf. Kim 1998; cf. Kim 2005 (a reconstructed step of the exclusion argument)")

AXIOMS = [
    PRODUCTION,
    Axiom("DIFFMAKING", "Causation is difference-making: every cause makes a difference to its "
          "effect, in some cases only when some other facts are kept the same.", "Ww",
          lambda w: w["Ww"],
          sources="Lewis 2000; Woodward 2003; Hitchcock 2001"),
    Axiom("NOCOMPETE", "If causation is difference-making, sufficient causes need not compete.", "Ww → ¬Pr",
          lambda w: not w["Ww"] or not w["Pr"],
          sources="List & Menzies 2009; Yablo 1992",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOCOMPETE"),
    Axiom("SIMPLEDEP", "Causation is simple counterfactual dependence: c causes e exactly when, "
          "had c not happened, e would not have happened.", "Cf",
          lambda w: w["Cf"],
          sources="Hume 1748 (second definition); the simple analysis is discussed in Lewis 1973"),
    Axiom("SIMPLEISDIFF", "If causation is simple counterfactual dependence, causation is "
          "difference-making.", "Cf → Ww", lambda w: not w["Cf"] or w["Ww"],
          proof="lean/Metaphysics.lean: Causation.SIMPLEISDIFF"),
    Axiom("PREEMPTION", "Preempting causes need not make a difference.", "Pe",
          lambda w: w["Pe"]),
    Axiom("PREEMPTFAIL", "If preempting causes need not make a difference, causation is not "
          "simple counterfactual dependence.", "Pe → ¬Cf",
          lambda w: not w["Pe"] or not w["Cf"],
          proof="lean/Metaphysics.lean: Causation.PREEMPTFAIL"),
    # Proved from the simple definition: Cf is counterfactual dependence.
    Axiom("TRANSFER", "Causation is the transfer of a conserved quantity, such as energy, from "
          "cause to effect.", "Th", lambda w: w["Th"],
          sources="Salmon 1984; Dowe 2000"),
    Axiom("PROCESSNOTDIFF", "If causation is the transfer of a conserved quantity, causation is "
          "not difference-making.", "Th → ¬Ww", lambda w: not w["Th"] or not w["Ww"],
          sources="Dowe 2000",
          proof="lean/AuditMetaphysics.lean: MetaAudit.PROCESSNOTDIFF"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PRODUCTION": "causes do not compete",
    "DIFFMAKING": "causation is not difference-making",
    "NOCOMPETE": "difference-makers still compete",
    "SIMPLEDEP": "causation is not simple dependence",
    "SIMPLEISDIFF": "simple dependence without difference-making",
    "PREEMPTION": "preemptors do make a difference (influence: Lewis 2000)",
    "PREEMPTFAIL": "simple dependence survives preemption",
    "TRANSFER": "causation is not a transfer of a conserved quantity",
    "PROCESSNOTDIFF": "transfer of a conserved quantity is difference-making",
}.items()}
NAME = namer(LABELS)

# Familiar views: exclusion with difference-making causes (keeps PRODUCTION and drops
# NOCOMPETE, whatever its account of preemption and transfer); production and exclusion (Kim 2005,
# ch. 2: exclusion uses causation as production, not dependence), the maximal drop
# {DIFFMAKING, SIMPLEDEP}; the difference-making views; then the process theory, a variant of
# production that also rejects PRODUCTION (REJECTS).
CORES = {frozenset(k): v for k, v in [
    ({"NOCOMPETE"}, "exclusion with difference-making causes: causes compete (cf. Kim 1998)"),
    ({"DIFFMAKING", "SIMPLEDEP"}, "production and exclusion: causation is production, not "
                                  "difference-making, and causes compete (Kim 2005)"),
    ({"SIMPLEDEP", "PRODUCTION", "TRANSFER"}, "interventionist difference-making: not simple "
                                              "dependence (Woodward 2003; Hitchcock 2001)"),
    ({"PREEMPTION", "PRODUCTION", "TRANSFER"}, "causation as influence (Lewis 2000)"),
    ({"DIFFMAKING", "SIMPLEDEP", "PRODUCTION"}, "process theory: causation is a physical process, "
                                                "not difference-making (Salmon 1984; Dowe 2000)"),
]}

# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # Lewis 2000: influence (how, when and whether the effect happens), not simple
    # whether-dependence, is the analysis.
    ({"PREEMPTION", "PRODUCTION", "TRANSFER"}, {"SIMPLEDEP"}),
    # Salmon 1984, Dowe 2000: two overdetermining processes both transmit a conserved
    # quantity, so both are causes; process theorists deny the exclusion principle. The key
    # holds its extra, so this is a variant core: production and exclusion keeps its position.
    ({"DIFFMAKING", "SIMPLEDEP", "PRODUCTION"}, {"PRODUCTION"}),
]}

# Second choices of exclusion with difference-making causes (it takes no stand on them), shown
# as side lines; the first of each pair gives the main form.
SIDE = {frozenset(k): v for k, v in [
    ({"SIMPLEDEP"}, "causation is not simple dependence"),
    ({"PREEMPTION"}, "preemptors do make a difference"),
    ({"PREEMPTFAIL"}, "simple dependence survives preemption"),
    ({"TRANSFER"}, "causation is not a transfer of a conserved quantity"),
    ({"PROCESSNOTDIFF"}, "transfer of a conserved quantity is difference-making"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
