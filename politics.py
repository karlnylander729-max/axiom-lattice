"""Political philosophy cluster: authority, autonomy and consent.

Shares atom S (source freedom) with free will, via Kant's link between
autonomy and freedom. Run: uv run politics.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Au", "Ah", "Cn", "S")

AXIOMS = [
    Axiom("AUTONOMY", "We have a duty to act on our own moral judgment.", "Au",
          lambda w: w["Au"]),
    Axiom("AUTHORITY", "Some states have legitimate authority.", "Ah", lambda w: w["Ah"]),
    Axiom("AUTONOMYNOAUTH", "A duty of autonomy rules out a duty to obey.", "Au → ¬Ah",
          lambda w: not w["Au"] or not w["Ah"],
          sources="Wolff",
          proof="lean/AuditSocial.lean: Politics.AUTONOMYNOAUTH"),
    Axiom("CONSENT", "Authority needs consent.", "Ah → Cn",
          lambda w: not w["Ah"] or w["Cn"],
          sources="Locke",
          proof="lean/AuditSocial.lean: Politics.CONSENT"),
    Axiom("NOCONSENT", "Most citizens never consented.", "¬Cn",
          lambda w: not w["Cn"],
          sources="Hume"),
    Axiom("AUTONOMYSOURCE", "A duty of autonomy (to act only on one's own judgment) presupposes "
          "source freedom (contested).", "Au → S",
          lambda w: not w["Au"] or w["S"], sources="Wolff 1970; Kant",
          proof="lean/AuditSocial.lean: Politics.AUTONOMYSOURCE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "AUTONOMY": "no duty of autonomy",
    "AUTHORITY": "philosophical anarchism (a priori: Wolff 1970; a posteriori: Simmons 1979)",
    "AUTONOMYNOAUTH": "authority helps us act on our own reasons (service conception: Raz 1986)",
    "CONSENT": "authority without consent (fair play: Hart; natural duty: Rawls)",
    "NOCONSENT": "tacit consent (Locke)",
    "AUTONOMYSOURCE": "autonomy without source freedom",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
