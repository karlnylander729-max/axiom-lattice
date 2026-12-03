"""Communitarianism cluster: the unencumbered self and the priority of the
right over the good. Liberal egalitarians, libertarians and
communitarians come apart here.

Shares atom Ca (talents as a common asset) with self-ownership.
Run: uv run communitarianism.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Rg", "Cm", "Ca")

AXIOMS = [
    Axiom("PRIORITYRIGHT", "The principles of justice can be justified without relying on any "
          "comprehensive view of the good life (the priority of the right over the good).", "Rg",
          lambda w: w["Rg"],
          sources="Rawls 1971; Rawls 1993"),
    Axiom("UNENCUMBERED", "The right can come before the good only if the self comes before its "
          "ends: a person can stand back from any attachment and revise it (the unencumbered "
          "self).",
          "Rg → ¬Cm", lambda w: not w["Rg"] or not w["Cm"],
          sources="Sandel 1982",
          proof="lean/AuditSocial.lean: Justice.UNENCUMBERED"),
    Axiom("CONSTITUTIVE", "Some of a person's attachments, e.g. to family, community or nation, "
          "partly make up who the person is: the person cannot stand back from them and revise "
          "them (constitutive attachments).", "Cm", lambda w: w["Cm"],
          sources="Sandel 1982; MacIntyre 1981"),
    Axiom("COMMONASSET", "The distribution of natural talents is a common asset, whose "
          "benefits all members of society may share.", "Ca", lambda w: w["Ca"],
          sources="Rawls 1971; Rawls 1999; Rawls 2001"),
    Axiom("ASSETCOMMUNITY", "The distribution of talents can be a common asset only if a community partly makes up "
          "the people who have them: they cannot stand back from that attachment and revise it.", "Ca → Cm", lambda w: not w["Ca"] or w["Cm"],
          sources="Sandel 1982",
          proof="lean/AuditSocial.lean: Justice.ASSETCOMMUNITY"),
]

# Core views, keyed by the axioms they drop.
LABELS = {
    frozenset({"PRIORITYRIGHT"}): "communitarianism: justice rests on a shared view of the good "
                                  "(Sandel 1982; MacIntyre 1981; Walzer 1983)",
    frozenset({"UNENCUMBERED"}): "political liberalism: the priority of the right needs no view "
                                 "of the self (Rawls 1985; Rawls 1993)",
    frozenset({"CONSTITUTIVE", "ASSETCOMMUNITY"}): "egalitarian liberalism: we can revise any "
                                                   "attachment, and sharing talents needs no "
                                                   "constitutive community (Kymlicka 1989)",
    frozenset({"CONSTITUTIVE", "COMMONASSET"}): "libertarian liberalism: we can revise any "
                                                "attachment, and our talents are our own "
                                                "(see Nozick 1974)",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
