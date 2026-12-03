"""Philosophy of mind cluster. Shares NATURAL (and atom G) with freewill.py.

Run: uv run mind.py
"""
from causation import PRODUCTION
from freewill import AXIOMS as FW_AXIOMS
from dictionary import atoms
from lattice import Axiom
from hub import NATONLY
from report import namer, report_cluster

ATOMS = atoms("Q", "N", "Dp", "C", "K", "O", "Od", "Pr", "G", "Z")

NATURAL = next(a for a in FW_AXIOMS if a.id == "NATURAL")

AXIOMS = [
    Axiom("QUALIA", "Phenomenal consciousness exists.", "Q", lambda w: w["Q"]),
    Axiom("GAP", 'If phenomenal consciousness exists, mental states are non-physical (zombie and knowledge arguments).',
          "Q → N", lambda w: not w["Q"] or w["N"],
          proof="lean/AuditMind.lean: MindAudit.GAP"),
    Axiom("MENTCAUSE", "Mental states cause behaviour.", "C", lambda w: w["C"]),
    Axiom("CLOSURE", "Every physical effect has a sufficient physical cause.", "K",
          lambda w: w["K"]),
    Axiom("NOIDENTITY", "Mental properties are not identical to physical ones (multiple "
                        "realizability).", "Dp", lambda w: w["Dp"],
          sources="Putnam 1967; Fodor 1974"),
    Axiom("EXCLUSION", 'If the physical world is causally closed, mental states cause behaviour, mental properties are distinct from physical ones or mental states are non-physical, and every other cause of an effect that has a sufficient cause is also sufficient, then behaviour systematically has two distinct sufficient causes, a mental one and a physical one.',
          "K ∧ C ∧ (Dp ∨ N) ∧ Pr → O",
          lambda w: not (w["K"] and w["C"] and (w["Dp"] or w["N"]) and w["Pr"]) or w["O"],
          proof="lean/Exclusion.lean: exclusion_production (fails without Pr for a "
                "multiply realized, supervenient mental property: "
                "exclusion_fails_difference_making)",
          sources="Kim 1998"),
    PRODUCTION,
    Axiom("GENUINEOVER", "If behaviour systematically has two distinct sufficient causes, a "
          "mental one and a physical one, it is overdetermined in the genuine sense: each cause "
          "could happen without the other and would then still bring it about.", "O → Od",
          lambda w: not w["O"] or w["Od"],
          sources="Kim 2005; denied by Bennett 2003",
          proof="lean/Exclusion.lean: OverAudit.GENUINEOVER"),
    Axiom("NOOVER", "Behaviour is not systematically overdetermined in the genuine sense.", "¬Od",
          lambda w: not w["Od"]),
    Axiom("BRIDGE", "If mental states are non-physical and cause behaviour, irreducible agent "
          "causation exists.",
          "N ∧ C → G", lambda w: not (w["N"] and w["C"]) or w["G"],
          proof="lean/AuditMind.lean: MindAudit.BRIDGE"),
    Axiom("PHYSAGENT", "If minds are physical, no irreducible agent causation exists.",
          "¬N → ¬G", lambda w: w["N"] or not w["G"],
          proof="lean/AuditMind.lean: MindAudit.PHYSAGENT"),
    Axiom("MINDNAT", "Non-physical mental states are non-natural.",
          "N → Z", lambda w: not w["N"] or w["Z"],
          sources="denied by Chalmers 1996",
          proof="lean/AuditMind.lean: MindAudit.MINDNAT"),
    NATURAL,
    NATONLY,
]

# Core views, keyed by the axiom they drop; modifiers for other drops.
LABELS = {
    frozenset({"QUALIA"}): "illusionism (Frankish, Dennett)",
    frozenset({"GAP"}): "physicalism that keeps consciousness",
    frozenset({"GAP", "NOIDENTITY"}): "reductive physicalism that keeps consciousness (Papineau 2002; Loar 1990)",
    frozenset({"GAP", "PRODUCTION"}): "non-reductive physicalism via difference-making (List & Menzies 2009; Yablo 1992)",
    frozenset({"GAP", "GENUINEOVER"}): "non-reductive physicalism, compatibilist reply: two sufficient causes, "
                                       "but not genuine overdetermination (Bennett 2003)",
    frozenset({"GAP", "NOOVER"}): "non-reductive physicalism with genuinely overdetermined behaviour",
    frozenset({"GAP", "MENTCAUSE"}): "non-reductive physicalism with epiphenomenal mental properties",
    frozenset({"NOIDENTITY"}): "type identity (Smart 1959; Place 1956; cf. Kim 2005)",
    frozenset({"MENTCAUSE"}): "epiphenomenalism: mental states cause no behaviour",
    frozenset({"CLOSURE"}): "the physical world is not causally closed",
    frozenset({"GAP", "CLOSURE"}): "physicalism without causal closure",
    frozenset({"EXCLUSION"}): "the exclusion inference fails",
    frozenset({"NOOVER"}): "mental and physical causes overdetermine behaviour",
    frozenset({"GENUINEOVER"}): "two sufficient causes, but not genuine overdetermination",
    frozenset({"PRODUCTION"}): "mental causation via difference-making",
    frozenset({"MINDNAT", "BRIDGE", "CLOSURE"}): "naturalistic interactionist dualism",
    # Exact sets: no phenomenal consciousness plus one causal drop.
    frozenset({"QUALIA", "CLOSURE"}): "illusionism without causal closure",
    frozenset({"QUALIA", "NOOVER"}): "illusionism with overdetermined behaviour",
    frozenset({"QUALIA", "GENUINEOVER"}): "illusionism with two sufficient causes, not genuine "
                                          "overdetermination",
    frozenset({"QUALIA", "MENTCAUSE"}): "illusionism and epiphenomenalism: no consciousness, "
                                        "and mental states cause no behaviour",
}
MODIFIERS = {
    "MINDNAT": "non-physical mental states could be natural",
    "NATONLY": "non-natural facts exist",
    "NATURAL": "mind as agent-cause",
    "BRIDGE": "mind not an agent-cause",
    "PHYSAGENT": "emergent agent causation (O'Connor)",
}
# EXCLUSION is proven (lean/Exclusion.lean), and no real holder rejects the inference itself;
# denying that causes compete is the PRODUCTION drop.
UNNAMED = {frozenset({"EXCLUSION"})}
NAME = namer(LABELS, MODIFIERS)
# Named views for dualist positions, keyed by the axioms they drop. Sources stay
# with their own view (export: one {view, sources} per core).
CORES = {frozenset(k): v for k, v in [
    # Chalmers 1996 does not hold agent causation: his core includes the BRIDGE drop, so the
    # agent-cause variants of naturalistic dualism stay unnamed (no holder).
    # Chalmers 1996 accepts causal closure (epiphenomenalism taken seriously), so his core is the
    # difference-making version; the closure-denying version is a LABELS name with no holder.
    ({"MINDNAT", "BRIDGE", "PRODUCTION"}, "naturalistic dualism (Chalmers 1996)"),
    # Substance dualism: non-natural minds act on the body; with or without agent causation.
    ({"CLOSURE", "NATONLY", "NATURAL"}, "substance dualism: the mind as agent-cause (Swinburne 1986; "
                                        "Swinburne 2013)"),
    ({"CLOSURE", "NATONLY", "BRIDGE"}, "interactionist dualism without agent causation (Descartes "
                                       "1641; Popper & Eccles 1977)"),
    ({"MENTCAUSE"}, "epiphenomenalism: mental states cause no behaviour (Huxley 1874; Jackson 1982)"),
]}
# Secondary choices of a named view: whether a non-physical mind that causes acts is an
# agent-cause (BRIDGE), and how naturalistic dualism answers the exclusion argument.
# Agent causation in the free-will sense (Chisholm 1964; O'Connor 2000) is about free
# acts, not dualist mental causation, so the line has no sources here. The causal
# answers have no dualist holder (List & Menzies 2009 and Yablo 1992 are non-reductive
# physicalists: see LABELS), so they are side lines, not main views.
SIDE = {frozenset(k): v for k, v in [
    ({"BRIDGE"}, "non-physical mental causes are events, not agent causation"),
    ({"NATURAL"}, "the mind is an agent-cause"),
    # Beside epiphenomenalism (no mental causes, so BRIDGE holds idly).
    ({"MINDNAT"}, "naturalistic dualism (Chalmers 1996)"),
    ({"CLOSURE"}, "interactionism: the physical world is not causally closed"),
    ({"PRODUCTION"}, "mental causation via difference-making"),
]}
# The nested Chalmers core keeps its difference-making line.
ALSO = {frozenset({"MINDNAT", "BRIDGE", "PRODUCTION"}): (SIDE[frozenset({"PRODUCTION"})],)}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
