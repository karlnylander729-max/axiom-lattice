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
    Axiom("EXCLUSION", 'If causes compete, then mental causation, causal closure, and mental properties that are distinct from physical ones or non-physical together mean that behaviour is overdetermined.',
          "K ∧ C ∧ (Dp ∨ N) ∧ Pr → O",
          lambda w: not (w["K"] and w["C"] and (w["Dp"] or w["N"]) and w["Pr"]) or w["O"],
          proof="lean/Exclusion.lean: exclusion_production (fails without Pr for a "
                "multiply realized, supervenient mental property: "
                "exclusion_fails_difference_making)",
          sources="Kim 1998"),
    PRODUCTION,
    Axiom("NOOVER", "Behaviour is not systematically overdetermined.", "¬O",
          lambda w: not w["O"]),
    Axiom("BRIDGE", "Non-physical mental causation of acts is irreducible agency "
          "(contested).",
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
    frozenset({"GAP", "NOIDENTITY"}): "reductive physicalism that keeps consciousness (Papineau, Loar)",
    frozenset({"GAP", "PRODUCTION"}): "non-reductive physicalism via difference-making (List & Menzies; Yablo)",
    frozenset({"GAP", "NOOVER"}): "non-reductive physicalism with harmless overdetermination (Bennett)",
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


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
