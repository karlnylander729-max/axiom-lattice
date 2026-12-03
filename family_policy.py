"""Marriage and family policy cluster: whether the government ought to give married couples tax or
benefit advantages, and whether it ought to pay a universal child benefit.

The claims are about policy. None of them says that any kind of family, or any group of people, is
worth more or less than another. Facts and values are separate claims. Whether marriage itself
makes parents more likely to stay together and their children better off (Caf), and whether tax and
benefit advantages change who marries (Cag), are empirical. The values are state neutrality (He),
that the cost of raising children ought to be shared by all citizens (Cai) and reciprocity (Eb).
The child benefit half has no disputed fact: it is a question of values.

Imports NEUTRALITY (atom He) from theology in public life and RECIPROCITY (atom Eb) from basic
income. Run: uv run family_policy.py
"""
import basic_income
import public_theology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NEUTRALITY = next(a for a in public_theology.AXIOMS if a.id == "NEUTRALITY")
RECIPROCITY = next(a for a in basic_income.AXIOMS if a.id == "RECIPROCITY")

ATOMS = atoms("Cae", "Caf", "He", "Cag", "Cah", "Cai", "Eb")

AXIOMS = [
    Axiom("MARRIAGEPREMIUM", "The government ought to give married couples advantages in tax or "
          "benefits that couples who are not married do not get.", "Cae", lambda w: w["Cae"]),
    Axiom("MARRIAGECAUSE", "Marriage itself makes parents more likely to stay together, and their "
          "children better off, than the same parents would be if they raised their children without "
          "marrying.", "Caf", lambda w: w["Caf"],
          sources="Waite & Gallagher 2000; criticized by Crawford, Goodman & Greaves 2013"),
    Axiom("MARRIAGEBRIDGE", "If marriage itself makes parents more likely to stay together and their "
          "children better off, the government ought to give married couples advantages in tax or "
          "benefits that couples who are not married do not get.", "Caf → Cae",
          lambda w: not w["Caf"] or w["Cae"],
          proof="lean/AuditSociety.lean: Family.MARRIAGEBRIDGE"),
    NEUTRALITY,
    Axiom("NEUTRALMARRIAGE", "If the government ought to favour none of the views of the good life "
          "that its citizens hold, it need not give married couples advantages in tax or benefits "
          "that couples who are not married do not get: marriage is one view of how to live among "
          "others.", "He → ¬Cae", lambda w: not w["He"] or not w["Cae"],
          sources="Metz 2010; Brake 2012",
          proof="lean/AuditSociety.lean: Family.NEUTRALMARRIAGE"),
    Axiom("SMALLEFFECT", "Advantages in tax or benefits for married couples lead few couples to marry, "
          "or to stay married, who would not have done so without them.", "Cag",
          lambda w: w["Cag"]),
    Axiom("SMALLBAR", "If advantages in tax or benefits for married couples lead few couples to "
          "marry or to stay married who would not have done so without them, the government need not "
          "give married couples such advantages.", "Cag → ¬Cae",
          lambda w: not w["Cag"] or not w["Cae"],
          proof="lean/AuditSociety.lean: Family.SMALLBAR"),
    Axiom("CHILDBENEFIT", "The government ought to pay parents a regular sum of money for each child "
          "they raise, whatever the parents' income and whether or not they work (universal child "
          "benefit).", "Cah", lambda w: w["Cah"]),
    Axiom("SHAREDCOST", "The cost of raising children ought to be shared by all citizens, not carried "
          "by parents alone, since everyone depends on the next generation.", "Cai",
          lambda w: w["Cai"],
          sources="Folbre 1994; criticized by Rakowski 1991"),
    Axiom("SHAREDBRIDGE", "If the cost of raising children ought to be shared by all citizens, the "
          "government ought to pay parents a regular sum of money for each child they raise, whatever "
          "the parents' income and whether or not they work: the money is for the child.",
          "Cai → Cah", lambda w: not w["Cai"] or w["Cah"],
          proof="lean/AuditSociety.lean: Family.SHAREDBRIDGE"),
    RECIPROCITY,
    Axiom("RECIPROCITYCHILD", "If people who are able to work and who live on what others produce "
          "ought to contribute something in return, the government need not pay parents a regular "
          "sum for each child whatever the parents' income and whether or not they work: parents who "
          "are able to work and do not would get it without giving anything in return.", "Eb → ¬Cah",
          lambda w: not w["Eb"] or not w["Cah"],
          proof="lean/AuditSociety.lean: Family.RECIPROCITYCHILD"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "MARRIAGEPREMIUM": "the government need not give married couples tax or benefit advantages",
    "MARRIAGECAUSE": "marriage itself does not make parents more likely to stay together",
    "MARRIAGEBRIDGE": "a good effect of marriage does not call for tax or benefit advantages",
    "NEUTRALITY": "the government may favour some views of the good life over others",
    "NEUTRALMARRIAGE": "support for marriage is consistent with state neutrality",
    "SMALLEFFECT": "tax and benefit advantages lead more than a few couples to marry or stay married",
    "SMALLBAR": "a small effect on marriage does not rule out tax or benefit advantages",
    "CHILDBENEFIT": "the government need not pay a universal child benefit",
    "SHAREDCOST": "the cost of raising children is for parents to carry",
    "SHAREDBRIDGE": "a shared cost of raising children does not call for a universal child benefit",
    "RECIPROCITY": "those able to work need not contribute in return for what they get",
    "RECIPROCITYCHILD": "reciprocity does not rule out a universal child benefit",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Two halves that share no claim: marriage and
# child benefit; a name joins one view of each. The answers on how much advantages change who
# marries are SIDE cores.
# Galston 1991 argues for favouring marriage on principle, not from how many couples the
# advantages move: cf. only on the version that rejects SMALLBAR (RSI round 3).
# Headline fairness (round 4): SMALLBAR comes before SMALLEFFECT in SIDE, so the unsourced
# within-neutrality view leads with the version that grants the small effect, which studies of
# marriage penalties and bonuses mostly find.
CORES = {frozenset(k): v for k, v in [
    ({"NEUTRALMARRIAGE"}, "support for marriage within neutrality: the reason is the good of "
                          "children, not a view of how adults ought to live"),
    ({"NEUTRALITY", "SMALLBAR"}, "support for marriage: the government may favour marriage as a good "
                                 "way to live (cf. Galston 1991)"),
    ({"NEUTRALITY"}, "support for marriage: the government may favour marriage as a good way to live"),
    ({"MARRIAGEPREMIUM", "MARRIAGECAUSE"}, "no marriage premium: marriage itself does not make "
                                           "parents more likely to stay together"),
    ({"MARRIAGEPREMIUM", "MARRIAGEBRIDGE"}, "no marriage premium, even if marriage helps children: "
                                            "a good effect does not call for tax or benefit "
                                            "advantages (cf. Metz 2010; Brake 2012)"),
    # Round 6 symmetry: versions of the no-premium views whose holders also reject state
    # neutrality (no source; Metz and Brake argue from neutrality).
    ({"MARRIAGEPREMIUM", "MARRIAGECAUSE", "NEUTRALITY"}, "no marriage premium: marriage itself does "
                                                         "not make parents more likely to stay "
                                                         "together"),
    ({"MARRIAGEPREMIUM", "MARRIAGEBRIDGE", "NEUTRALITY"}, "no marriage premium, even if marriage "
                                                          "helps children: a good effect does not "
                                                          "call for tax or benefit advantages"),
    ({"RECIPROCITYCHILD"}, "a universal child benefit: the money is for the child, who owes nothing "
                           "in return (cf. Folbre 1994)"),
    ({"RECIPROCITY"}, "a universal child benefit; those able to work need not contribute in return"),
    ({"CHILDBENEFIT", "SHAREDCOST"}, "no universal child benefit: the cost of raising children is "
                                     "for parents to carry (Rakowski 1991)"),
    ({"CHILDBENEFIT", "SHAREDBRIDGE"}, "no universal child benefit, though the cost of children is "
                                       "shared: it may be shared in other ways, such as help for "
                                       "poorer families"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"SMALLBAR"}, "a small effect on marriage does not rule out tax or benefit advantages"),
    ({"SMALLEFFECT"}, "tax and benefit advantages lead more than a few couples to marry or stay married"),
]}
# Galston's core holds a SIDE claim; ALSO keeps its line under it.
ALSO = {frozenset({"NEUTRALITY", "SMALLBAR"}): (SIDE[frozenset({"SMALLBAR"})],),
        **{frozenset({"MARRIAGEPREMIUM", c, "NEUTRALITY"}): (LABELS[frozenset({"NEUTRALITY"})],)
           for c in ["MARRIAGECAUSE", "MARRIAGEBRIDGE"]}}
# Round 6 symmetry: the marriage-premium views have versions that reject state neutrality; a
# no-premium view keeps it only because keeping it is consistent. Holders who reject it (they
# oppose a premium for other reasons) get a variant core each (export.variant_drops).
REJECTS = {frozenset({"MARRIAGEPREMIUM", c, "NEUTRALITY"}): frozenset({"NEUTRALITY"})
           for c in ["MARRIAGECAUSE", "MARRIAGEBRIDGE"]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
