"""Legal positivism cluster: the separability thesis, Hart against
Dworkin, the Radbruch formula and lex iniusta.

The argument from authority for exclusive positivism rests on what law
says of itself (atom Lc), not on whether any government has legitimate
authority, so it no longer shares atom Ah with politics. Run: uv run law.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Lw", "Pl", "Uj", "Tj", "Lc")

AXIOMS = [
    Axiom("POSITIVISM", "What the law is depends at bottom on social facts alone: the moral "
          "value of a rule matters to it only where an accepted social rule makes it matter (legal "
          "positivism).", "Lw", lambda w: w["Lw"],
          sources="Hart 1961; Raz 1979"),
    Axiom("PRINCIPLES", "In hard cases, judges are legally bound by moral principles, e.g. that "
          "no one may profit from his own wrong, whose force comes from their moral weight, not "
          "from their social source.", "Pl", lambda w: w["Pl"],
          sources="Dworkin 1967; Dworkin 1977"),
    Axiom("PRINCIPLESNOTSOCIAL", "If so, no accepted social rule fixes what the law is.",
          "Pl → ¬Lw", lambda w: not w["Pl"] or not w["Lw"],
          sources="Dworkin 1967",
          proof="lean/AuditSocial.lean: Law.PRINCIPLESNOTSOCIAL"),
    Axiom("RADBRUCH", 'What the law is does not depend on social facts alone: the moral value of a rule can matter to whether it is law even where no accepted social rule makes it matter.', "¬Lw", lambda w: not w["Lw"],
          sources="Radbruch 1946; Alexy 2002"),
    Axiom("LEXINIUSTA", "No unjust rule is valid law (lex iniusta non est lex); so whether a "
          "rule is law depends on its moral value.", "¬Lw ∧ ¬Uj",
          lambda w: not w["Lw"] and not w["Uj"],
          sources="Augustine, On Free Choice of the Will I.5; Aquinas, Summa Theologiae "
                  "I-II q.95 a.2; on the strong reading (Finnis 1980 reads it more weakly)",
          proof="lean/AuditSocial.lean: Law.LEXINIUSTA"),
    Axiom("UNJUSTLAWS", "Some valid laws are unjust.", "Uj", lambda w: w["Uj"],
          sources="Hart 1958; Hart 1961"),
    Axiom("THEORYDISAGREE", "Judges sometimes disagree about what makes a statement of law "
          "true, while agreeing on all the relevant social facts (theoretical disagreement).",
          "Tj", lambda w: w["Tj"],
          sources="Dworkin 1986"),
    Axiom("DISAGREENOTSOCIAL", "If so, no accepted social rule fixes what the law is: such a "
          "rule would end the disagreement.", "Tj → ¬Lw",
          lambda w: not w["Tj"] or not w["Lw"],
          sources="Dworkin 1986",
          proof="lean/AuditSocial.lean: Law.DISAGREENOTSOCIAL"),
    Axiom("LAWAUTHORITY", "Every legal system says of itself that it has legitimate authority.",
          "Lc", lambda w: w["Lc"],
          sources="Raz 1985"),
    Axiom("AUTHORITYSOURCES", "If every legal system says of itself that it has legitimate "
          "authority, it must be able to have it, so its laws must be identifiable without moral "
          "reasoning; then judges are not legally bound by principles whose force comes from "
          "moral weight (argument from authority).",
          "Lc → ¬Pl", lambda w: not w["Lc"] or not w["Pl"],
          sources="Raz 1979; Raz 1985",
          proof="lean/AuditSocial.lean: Law.AUTHORITYSOURCES"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"POSITIVISM", "UNJUSTLAWS"}): "strict natural law: no unjust rule is law (lex "
                                             "iniusta, on the strong reading; cf. Finnis 1980)",
    frozenset({"POSITIVISM", "LEXINIUSTA"}): "non-positivism: what the law is depends in part on "
                                             "moral value, though some laws are unjust "
                                             "(Dworkin 1986; Radbruch 1946; Alexy 2002)",
    frozenset({"PRINCIPLESNOTSOCIAL", "RADBRUCH", "LEXINIUSTA"}): "inclusive positivism: an "
        "accepted social rule can make moral principles part of the law (Hart 1994; "
        "Waluchow 1994; Coleman 2001)",
    frozenset({"PRINCIPLES", "RADBRUCH", "LEXINIUSTA"}): "exclusive positivism: moral principles "
        "bind judges only as standards outside the law (Raz 1979)",
}
MODIFIERS = {
    "PRINCIPLES": "in hard cases, moral principles do not bind judges as law",
    "THEORYDISAGREE": "judges' disagreement is about what the law ought to be, or is in error "
                      "(Leiter 2009)",
    "DISAGREENOTSOCIAL": "theoretical disagreement fits an accepted social rule",
    "LAWAUTHORITY": "law does not say of itself that it has legitimate authority",
    "AUTHORITYSOURCES": "law can have the authority it says it has even if finding it needs "
                        "moral reasoning",
}
NAME = namer(LABELS, MODIFIERS)
# Recognised views, keyed by the axioms they drop. The theoretical-disagreement argument
# (Dworkin 1986) is later than Hart 1961 and Raz 1979, so they are "see" on the cores that
# answer it; Hart 1994 (Postscript), Coleman 2001 and Shapiro 2011 reply to it.
CORES = {frozenset(k): v for k, v in [
    ({"POSITIVISM", "LEXINIUSTA", "AUTHORITYSOURCES"}, "law as integrity (Dworkin 1986)"),
    # Augustine, De libero arbitrio I.5; Aquinas, Summa Theologiae I-II q. 96 a. 4 ("cf.": he
    # calls an unjust law "a perversion of law"). Moral principles bind judges, and law claims
    # authority, so the argument from authority goes.
    ({"POSITIVISM", "UNJUSTLAWS", "AUTHORITYSOURCES"}, "strict natural law: no unjust rule is law (Augustine c. 395; cf. Aquinas c. 1270)"),
    ({"POSITIVISM", "LEXINIUSTA", "PRINCIPLES"}, "the argument from injustice: extreme injustice "
                                                 "is not law (Radbruch 1946; Alexy 2002)"),
    ({"PRINCIPLES", "RADBRUCH", "LEXINIUSTA", "DISAGREENOTSOCIAL"},
     "exclusive positivism (Shapiro 2011; see Raz 1979)"),
    ({"PRINCIPLES", "RADBRUCH", "LEXINIUSTA", "THEORYDISAGREE"},
     "exclusive positivism: the disagreement is about what the law ought to be (Leiter 2009)"),
    ({"PRINCIPLESNOTSOCIAL", "RADBRUCH", "LEXINIUSTA", "AUTHORITYSOURCES", "DISAGREENOTSOCIAL"},
     "inclusive positivism (Hart 1994; Coleman 2001; see Hart 1961; see Waluchow 1994)"),
    ({"PRINCIPLESNOTSOCIAL", "RADBRUCH", "LEXINIUSTA", "LAWAUTHORITY", "DISAGREENOTSOCIAL"},
     "inclusive positivism: law need not say of itself that it has legitimate authority (Kramer 1999)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
