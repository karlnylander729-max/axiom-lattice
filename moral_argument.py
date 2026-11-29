"""Moral argument cluster: if moral facts hold independently of human
attitudes, what makes them hold? Theists answer God; naturalist realists
answer natural facts; non-theist non-naturalists answer that they are
brute necessary truths.

Shares atom T (moral facts independent of attitudes) with metaethics, and
GODNONNAT and NATONLY (atoms Y, Z) with theology and the hub. With
OPENQ (moral facts are non-natural), the joint map also finds the clash
between moral realism and naturalism without God.
Run: uv run moral_argument.py
"""
import theology
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

GODNONNAT = next(a for a in theology.AXIOMS if a.id == "GODNONNAT")

ATOMS = atoms("T", "Bm", "Y", "Z")

AXIOMS = [
    Axiom("MORALFACTS", "Some moral facts hold independently of human attitudes: some acts are "
          "wrong whatever anyone believes or desires.", "T", lambda w: w["T"],
          sources="R. M. Adams 1999; Evans 2013"),
    Axiom("MORALGROUND", 'If moral facts hold independently of human attitudes, then God exists or these facts are brute necessary truths: nothing outside them makes them hold.', "T → Y ∨ Bm", lambda w: not w["T"] or w["Y"] or w["Bm"],
          sources="R. M. Adams 1999; Evans 2013",
          proof="lean/AuditTheology.lean: TheoGod.MORALGROUND"),
    Axiom("NOBRUTEMORALS", "Moral facts are not brute: their authority over us needs something "
          "that makes them hold.", "¬Bm", lambda w: not w["Bm"],
          sources="R. M. Adams 1999; Evans 2013; denied by Wielenberg 2014"),
    GODNONNAT,
    NATONLY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MORALFACTS": "no moral facts independent of attitudes (anti-realism or error theory)",
    "MORALGROUND": "naturalist moral realism: natural facts make moral facts hold (Boyd 1988; "
                   "Brink 1989)",
    "NOBRUTEMORALS": "godless normative realism: moral facts are brute necessary truths "
                     "(Wielenberg 2014)",
    "GODNONNAT": "naturalistic theism (see Spinoza 1677)",
    "NATONLY": "moral argument for God: God makes moral facts hold (R. M. Adams 1999; Evans 2013)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
