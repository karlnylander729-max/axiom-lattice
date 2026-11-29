"""Philosophy of mind cluster. Shares NATURAL (and atom G) with freewill.py.

Run: uv run mind.py
"""
from causation import PRODUCTION
from freewill import AXIOMS as FW_AXIOMS
from dictionary import atoms
from lattice import Axiom
from hub import NATONLY
from report import namer, report_cluster

ATOMS = atoms("Q", "N", "Dp", "C", "K", "O", "Pr", "G", "Z")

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
    Axiom("EXCLUSION", 'If the physical world is causally closed, mental states cause behaviour, mental properties are distinct from physical ones or mental states are non-physical, and causes compete, then behaviour is systematically overdetermined.',
          "K ∧ C ∧ (Dp ∨ N) ∧ Pr → O",
          lambda w: not (w["K"] and w["C"] and (w["Dp"] or w["N"]) and w["Pr"]) or w["O"],
          proof="lean/Exclusion.lean: exclusion_production (fails without Pr for a "
                "multiply realized, supervenient mental property: "
                "exclusion_fails_difference_making)",
          sources="Kim 1998"),
    PRODUCTION,
    Axiom("NOOVER", "Behaviour is not systematically overdetermined.", "¬O",
          lambda w: not w["O"]),
    Axiom("BRIDGE", "If mental states are non-physical and cause behaviour, irreducible agent "
          "causation exists (contested).",
          "N ∧ C → G", lambda w: not (w["N"] and w["C"]) or w["G"],
          proof="lean/AuditMind.lean: MindAudit.BRIDGE"),
    Axiom("PHYSAGENT", "If minds are physical, no irreducible agent causation exists "
          "(contested: emergentists deny).",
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
    frozenset({"GAP", "NOOVER"}): "non-reductive physicalism, compatibilist reply: two sufficient causes, "
                                  "but not genuine overdetermination (Bennett 2003)",
    frozenset({"GAP", "MENTCAUSE"}): "non-reductive physicalism with epiphenomenal mental properties",
    frozenset({"NOIDENTITY"}): "type identity (Smart 1959; Place 1956; cf. Kim 2005)",
    frozenset({"MENTCAUSE"}): "epiphenomenalism: mental states cause no behaviour",
    frozenset({"CLOSURE"}): "interactionism: the physical world is not causally closed",
    frozenset({"GAP", "CLOSURE"}): "physicalism without causal closure",
    frozenset({"GAP", "EXCLUSION"}): "non-reductive physicalism that rejects exclusion",
    frozenset({"EXCLUSION"}): "reject exclusion",
    frozenset({"NOOVER"}): "mental and physical causes overdetermine behaviour",
    frozenset({"PRODUCTION"}): "mental causation via difference-making",
    # Exact sets: no phenomenal consciousness plus one causal drop.
    frozenset({"QUALIA", "CLOSURE"}): "illusionism without causal closure",
    frozenset({"QUALIA", "NOOVER"}): "illusionism with overdetermined behaviour",
    frozenset({"QUALIA", "MENTCAUSE"}): "illusionism and epiphenomenalism: no consciousness, "
                                        "and mental states cause no behaviour",
}
MODIFIERS = {
    "MINDNAT": "naturalistic dualism: natural in the law-governed sense (Chalmers)",
    "NATONLY": "non-naturalist dualism",
    "NATURAL": "mind as agent-cause",
    "BRIDGE": "mind not an agent-cause",
    "PHYSAGENT": "emergent agent causation (O'Connor)",
}
NAME = namer(LABELS, MODIFIERS)
# Named views for dualist positions, keyed by the axioms they drop. Sources stay
# with their own view (export: one {view, sources} per core). Difference-making
# without competition has no dualist holder (List & Menzies 2009 and Yablo 1992
# are non-reductive physicalists: see LABELS), so that core has no sources.
CORES = {frozenset(k): v for k, v in [
    ({"MINDNAT"}, "naturalistic dualism (Chalmers 1996)"),
    ({"CLOSURE"}, "interactionism: the physical world is not causally closed"),
    # Substance dualism: non-natural minds act on the body; with or without agent causation.
    ({"CLOSURE", "NATONLY", "NATURAL"}, "substance dualism: the mind as agent-cause (Swinburne 1986; "
                                        "Swinburne 2013)"),
    ({"CLOSURE", "NATONLY", "BRIDGE"}, "interactionist dualism without agent causation (Descartes "
                                       "1641; Popper & Eccles 1977)"),
    ({"MENTCAUSE"}, "epiphenomenalism: mental states cause no behaviour (Huxley 1874; Jackson 1982)"),
    ({"PRODUCTION"}, "mental causation via difference-making"),
]}
# Secondary: whether a non-physical mind that causes acts is an agent-cause (BRIDGE).
# Agent causation in the free-will sense (Chisholm 1964; O'Connor 2000) is about free
# acts, not dualist mental causation, so the line has no sources here.
SIDE = {frozenset(k): v for k, v in [
    ({"NATURAL"}, "the mind is an agent-cause"),
    ({"BRIDGE"}, "non-physical mental causes are events, not agent causation"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
