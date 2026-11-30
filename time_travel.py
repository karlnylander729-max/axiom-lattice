"""Time travel cluster: the grandfather paradox. Encodes the argument
that a time traveller both can and cannot kill his grandfather, the
reply that 'can' is relative to the facts held fixed, and the worry
that presentism leaves no past to travel to (it bites only with
presentism, which this debate does not assert).

Shares atom Pz (presentism) with persistence. Run: uv run time_travel.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Tt", "Gk", "Gu", "Pz")

AXIOMS = [
    Axiom("TIMETRAVEL", "Time travel into the past is possible.", "Tt", lambda w: w["Tt"],
          sources="Gödel 1949; Lewis 1976"),
    Axiom("CANKILL", "If so, a time traveller with a gun, the skill and the chance can kill his "
          "grandfather before his father was conceived.", "Tt → Gk",
          lambda w: not w["Tt"] or w["Gk"],
          sources="Lewis 1976",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CANKILL"),
    Axiom("CANNOTKILL", "If so, the time traveller cannot kill him, since the grandfather in fact "
          "lived to have children: the past cannot be changed.", "Tt → Gu",
          lambda w: not w["Tt"] or w["Gu"],
          sources="Lewis 1976",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CANNOTKILL"),
    Axiom("NOBOTH", "No one both can and cannot do the same thing: 'can' is not relative to which "
          "facts are held fixed.", "¬(Gk ∧ Gu)", lambda w: not (w["Gk"] and w["Gu"]),
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOBOTH"),
    Axiom("NOPASTTOVISIT", "If only the present exists, time travel into the past is impossible.",
          "Pz → ¬Tt", lambda w: not w["Pz"] or not w["Tt"],
          sources="Grey 1999; contested: Keller & Nelson 2001",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOPASTTOVISIT"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "TIMETRAVEL": "time travel into the past is impossible (Hawking 1992)",
    "CANKILL": "the traveller cannot kill him: if he tried, something would stop him (Vihvelin 1996)",
    "CANNOTKILL": "the traveller arrives in another history, which he can change (branching histories: "
                  "Deutsch 1991)",
    "NOBOTH": "compossibility: he can kill him relative to some facts and cannot relative to "
              "more (Lewis 1976)",
    "NOPASTTOVISIT": "presentist time travel (Keller & Nelson 2001)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
