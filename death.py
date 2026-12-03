"""Death cluster: Epicurus and Lucretius on whether death is bad.

Shares atom So with personal identity. Run: uv run death.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Db", "Hx", "Ed", "Pb", "So", "Ig")

AXIOMS = [
    Axiom("DEATHBAD", "Death is bad for the one who dies.", "Db", lambda w: w["Db"]),
    Axiom("HARMNEEDSSUBJ", 'If death is bad for the one who dies, the subject exists when death harms them.', "Db → Hx",
          lambda w: not w["Db"] or w["Hx"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.HARMNEEDSSUBJ"),
    Axiom("NOSOULENDS", "If we are not souls, death ends our existence.", "¬So → Ed",
          lambda w: w["So"] or w["Ed"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOSOULENDS"),
    Axiom("NOSUBJECT", "If death ends the subject's existence, the subject does not exist when death harms them.", "Ed → ¬Hx",
          lambda w: not w["Ed"] or not w["Hx"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOSUBJECT"),
    Axiom("SYMMETRY", "If death is bad, prenatal non-existence is too.",
          "Db → Pb", lambda w: not w["Db"] or w["Pb"],
          sources="Lucretius c. 50 BC",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SYMMETRY"),
    Axiom("NOPRENATAL", "Prenatal non-existence is not bad for us.", "¬Pb",
          lambda w: not w["Pb"]),
    Axiom("SOULSURVIVE", "If we are souls, death does not end us.", "So → ¬Ed",
          lambda w: not w["So"] or not w["Ed"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOULSURVIVE"),
    Axiom("NOSOUL", "We are not immaterial souls.", "¬So", lambda w: not w["So"]),
    Axiom("MORELIFE", 'If death is bad for the one who dies, an immortal life would be good for the one whose life it is.',
          "Db → Ig", lambda w: not w["Db"] or w["Ig"],
          sources="bridge: assumes death is bad only as a loss of goods; cf. Williams 1973",
          proof="lean/AuditMetaphysics.lean: MetaAudit.MORELIFE"),
    Axiom("TEDIUM", "An immortal life would not be good for the one who lives it.",
          "¬Ig", lambda w: not w["Ig"],
          sources="Williams 1973"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "DEATHBAD": "death is not bad (Epicurus c. 300 BC)",
    "HARMNEEDSSUBJ": "harm without a present subject (deprivation account: Nagel 1970)",
    "NOSOULENDS": "we survive death without souls (resurrection: van Inwagen 1978)",
    "NOSUBJECT": "the harm of death is eternal, or before death (Feldman 1991; Pitcher 1984)",
    "SYMMETRY": "past and future non-existence differ (Brueckner & Fischer 1986; cf. Nagel 1970)",
    "NOPRENATAL": "prenatal non-existence is bad too",
    "SOULSURVIVE": "souls can perish",
    "NOSOUL": "we are souls who survive death (Swinburne 1986)",
    "MORELIFE": "death is bad now, but immortality would be worse (Williams 1973)",
    "TEDIUM": "immortality could be good (Fischer 1994)",
}.items()}
NAME = namer(LABELS)

# Familiar views, in textbook order: the harm and its subject, survival, symmetry, immortality.
CORES = {frozenset(k): v for k, v in [
    ({"HARMNEEDSSUBJ"}, "harm without a present subject (deprivation account: Nagel 1970)"),
    ({"NOSUBJECT"}, "the harm of death is eternal, or before death (Feldman 1991; Pitcher 1984)"),
    ({"NOSOUL"}, "we are souls who survive death (Swinburne 1986)"),
    ({"NOSOULENDS"}, "we survive death without souls (resurrection: van Inwagen 1978)"),
    ({"SYMMETRY"}, "past and future non-existence differ (Brueckner & Fischer 1986; cf. Nagel 1970)"),
    ({"NOPRENATAL"}, "prenatal non-existence is bad too (Feldman 1991)"),
    ({"MORELIFE"}, "death is bad now, but immortality would be worse (Williams 1973)"),
    ({"TEDIUM"}, "immortality could be good (Fischer 1994)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
