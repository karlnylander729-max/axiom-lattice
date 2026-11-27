"""Death cluster: Epicurus and Lucretius on whether death is bad.

Shares atom So with personal identity. Run: uv run death.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Db", "Hx", "Ed", "Pb", "So", "Ig")

AXIOMS = [
    Axiom("DEATHBAD", "Death is bad for the one who dies.", "Db", lambda w: w["Db"]),
    Axiom("HARMNEEDSSUBJ", "A harm needs a subject who exists when it happens.", "Db → Hx",
          lambda w: not w["Db"] or w["Hx"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.HARMNEEDSSUBJ"),
    Axiom("NOSOULENDS", "If we are not souls, death ends our existence.", "¬So → Ed",
          lambda w: w["So"] or w["Ed"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOSOULENDS"),
    Axiom("NOSUBJECT", "If death ends us, no subject exists when it harms.", "Ed → ¬Hx",
          lambda w: not w["Ed"] or not w["Hx"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOSUBJECT"),
    Axiom("SYMMETRY", "If death is bad, prenatal non-existence is too.",
          "Db → Pb", lambda w: not w["Db"] or w["Pb"],
          sources="Lucretius",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SYMMETRY"),
    Axiom("NOPRENATAL", "Prenatal non-existence is not bad for us.", "¬Pb",
          lambda w: not w["Pb"]),
    Axiom("SOULSURVIVE", "If we are souls, death does not end us.", "So → ¬Ed",
          lambda w: not w["So"] or not w["Ed"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULSURVIVE"),
    Axiom("NOSOUL", "We are not immaterial souls.", "¬So", lambda w: not w["So"]),
    Axiom("MORELIFE", "If death is bad, more life would always be good, even an endless one.",
          "Db → Ig", lambda w: not w["Db"] or w["Ig"],
          sources="bridge: assumes death is bad only as a loss of goods; cf. Williams 1973",
          proof="lean/AuditMetaphysics.lean: MetaAudit.MORELIFE"),
    Axiom("TEDIUM", "An immortal life would become tedious and not be good.",
          "¬Ig", lambda w: not w["Ig"],
          sources="Williams 1973"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "DEATHBAD": "death is not bad (Epicurus)",
    "HARMNEEDSSUBJ": "harm without a present subject (deprivation account: Nagel)",
    "NOSOULENDS": "we survive death without souls (resurrection: van Inwagen)",
    "NOSUBJECT": "the harm of death is eternal, or before death (Feldman 1991; Pitcher 1984)",
    "SYMMETRY": "past and future non-existence differ (Brueckner & Fischer 1986; cf. Nagel)",
    "NOPRENATAL": "prenatal non-existence is bad too",
    "SOULSURVIVE": "souls can perish",
    "NOSOUL": "we are souls who survive death (Swinburne)",
    "MORELIFE": "death is bad now, but immortality would be worse (Williams)",
    "TEDIUM": "immortality could be good (Fischer)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
