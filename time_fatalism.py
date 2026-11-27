"""Time and fatalism cluster: logical, metaphysical and theological fatalism.

Shares LEEWAY (atom L) and KEEPPAST (atom Kp) with free will, and THEISM
(atom Y) with theology. Built on the primitives in lean/NoChoice.lean:
fatalism needs a necessitating past fact that is wholly about the past and
protected by KEEPPAST.
Run: uv run time_fatalism.py
"""
import freewill
import theology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

LEEWAY = next(a for a in freewill.AXIOMS if a.id == "LEEWAY")
THEISM = next(a for a in theology.AXIOMS if a.id == "THEISM")
KEEPPAST = next(a for a in freewill.AXIOMS if a.id == "KEEPPAST")

ATOMS = atoms("Bi", "Fx", "Et", "Fk", "Ht", "Hb", "L", "Y", "Kp")

AXIOMS = [
    Axiom("BIVALENCE", "Future contingents are already true or false.", "Bi",
          lambda w: w["Bi"]),
    Axiom("TRUTHFIX", "If it was already true that I will do A, that truth is wholly about "
          "the past, and the past is kept, A is fixed (sea battle).", "Bi ∧ Ht ∧ Kp → Fx",
          lambda w: not (w["Bi"] and w["Ht"] and w["Kp"]) or w["Fx"],
          proof="lean/NoChoice.lean: fatalism_primitive (needs Ht: fatalism_needs_about_past)"),
    Axiom("PASTTRUTH", "Past truths about future acts are wholly about the past.", "Ht",
          lambda w: w["Ht"]),
    KEEPPAST,
    Axiom("ETERNAL", "The future is as real as the present (block universe).", "Et",
          lambda w: w["Et"]),
    Axiom("ETERNALBIV", "In a block universe, statements about the future are already true "
          "or false.", "Et → Bi", lambda w: not w["Et"] or w["Bi"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.ETERNALBIV"),
    Axiom("OMNISCIENT", 'If God exists, God foreknows every future act.', "Y → Fk",
          lambda w: not w["Y"] or w["Fk"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.OMNISCIENT"),
    Axiom("FOREFIX", "Infallible foreknowledge that is wholly about the past, with the past "
                     "kept, fixes the future.", "Fk ∧ Hb ∧ Kp → Fx",
          lambda w: not (w["Fk"] and w["Hb"] and w["Kp"]) or w["Fx"],
          proof="lean/NoChoice.lean: fatalism_primitive (fallible belief fails: fallible_fails)",
          sources="Pike"),
    Axiom("PASTBELIEF", "God's past beliefs are wholly about the past.", "Hb",
          lambda w: w["Hb"]),
    Axiom("FIXNOLEEWAY", "If no one has a choice about the future, no one could do "
          "otherwise.", "Fx → ¬L", lambda w: not w["Fx"] or not w["L"],
          proof="lean/NoChoice.lean: fixed_no_leeway (by definition)"),
    LEEWAY,
    THEISM,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LEEWAY": "fatalism",
    "FIXNOLEEWAY": "reject the no-choice semantics (leeway)",
    "KEEPPAST": "power over the past (backtracking)",
    "BIVALENCE": "open future: no truth-values yet (Aristotle, Łukasiewicz)",
    "TRUTHFIX": "reject the no-choice semantics (truth)",
    "PASTTRUTH": "past truths about the future are soft facts (Ockham; Adams 1967)",
    "ETERNAL": "presentism or growing block (Broad)",
    "ETERNALBIV": "block universe without fixed future truths",
    "OMNISCIENT": "open theism (Hasker)",
    "FOREFIX": "reject the no-choice semantics (foreknowledge)",
    "PASTBELIEF": "God's beliefs are soft facts, or not past at all (Ockham; Plantinga; Boethius)",
    "THEISM": "atheism",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
