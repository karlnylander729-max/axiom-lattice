"""School choice and elite schools cluster: whether the government ought to give parents school
vouchers, and whether it is permissible for the law to allow private and selective schools.

Facts and values are separate claims. Whether pupils who use vouchers learn more (Jh), whether
vouchers sort the pupils who need least help into private schools (Jr), and whether private and
selective schools give better chances than equally able pupils get elsewhere (Ou) are empirical.
The values are the parents' right to choose how their children are brought up and taught (Vj)
and fair equality of opportunity (Oe). «Permissible» and «wrong» in PRIVATESCHOOLS are moral
words about the law: the question is whether allowing such schools is right, not whether it is
legal now.

Imports FAIROPPORTUNITY (atom Oe) from healthcare (inheritance tax shares it). PARENTSRIGHT (atom
Vj) lives here; theology in public life and social media and children import it.
Run: uv run school_choice.py
"""
import healthcare
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

FAIROPPORTUNITY = next(a for a in healthcare.AXIOMS if a.id == "FAIROPPORTUNITY")

ATOMS = atoms("Nu", "Vj", "Jh", "Oe", "Jr", "Oq", "Ou")

AXIOMS = [
    Axiom("VOUCHERS", "The government ought to give parents the public money that pays for their "
          "child's schooling as a school voucher, which they may spend at any school they choose, "
          "public or private (school vouchers).", "Nu", lambda w: w["Nu"],
          sources="Friedman 1955; criticized by Ladd 2002"),
    Axiom("PARENTSRIGHT", "Parents have a right to choose how their own children are brought up and "
          "taught, including in the parents' own beliefs and values, within limits that protect the "
          "children from serious harm.", "Vj", lambda w: w["Vj"],
          sources="UN 1948; criticized by Gutmann 1987"),
    Axiom("CHOICEVOUCHER", "If parents have a right to choose how their own children are brought up "
          "and taught, the government ought to give parents school vouchers that they may spend at "
          "any school, public or private: otherwise only parents who can pay fees can use "
          "such a right.", "Vj → Nu", lambda w: not w["Vj"] or w["Nu"],
          sources="Coons & Sugarman 1978; criticized by Gutmann 1987",
          proof="lean/AuditSociety.lean: Schools.CHOICEVOUCHER"),
    Axiom("VOUCHERGAINS", "Pupils who use school vouchers to move from public schools to private "
          "schools learn more, on average, than they would have learned if they had stayed in the "
          "public schools.", "Jh", lambda w: w["Jh"],
          sources="Howell & Peterson 2002; contrary evidence: Abdulkadiroğlu, Pathak & Walters 2018 (Louisiana)"),
    Axiom("GAINSVOUCHER", "If pupils who use school vouchers to move to private schools learn more "
          "than they would have learned in public schools, the government ought to give parents "
          "school vouchers.", "Jh → Nu", lambda w: not w["Jh"] or w["Nu"],
          proof="lean/AuditSociety.lean: Schools.GAINSVOUCHER"),
    FAIROPPORTUNITY,
    Axiom("SORTING", "School vouchers lead private schools to fill their places with the pupils who "
          "need least help, and leave public schools with more of the pupils who need most help.",
          "Jr", lambda w: w["Jr"],
          sources="Epple & Romano 1998; Hsieh & Urquiola 2006"),
    Axiom("SORTINGBAR", "If justice needs people with the same talents and effort to have the same "
          "chances in life, and school vouchers leave public schools with more of the pupils who "
          "need most help, the government need not give parents school vouchers.", "Oe ∧ Jr → ¬Nu",
          lambda w: not (w["Oe"] and w["Jr"]) or not w["Nu"],
          sources="cf. Ladd 2002",
          proof="lean/AuditSociety.lean: Schools.SORTINGBAR"),
    Axiom("PRIVATESCHOOLS", "It is permissible for the law to allow private schools and selective "
          "schools, even where they give a better education than the schools open to all.", "Oq",
          lambda w: w["Oq"]),
    Axiom("ELITEEDGE", "Private and selective schools give their pupils better chances of places at "
          "the best universities, and of jobs that pay well, than pupils of the same ability get at "
          "the schools open to all.", "Ou", lambda w: w["Ou"],
          sources="Green, Machin, Murphy & Zhu 2012; contrary evidence on selective state schools: "
                  "Abdulkadiroğlu, Angrist & Pathak 2014"),
    Axiom("EDGEBAR", "If justice needs people with the same talents and effort to have the same "
          "chances in life, and private and selective schools give their pupils better chances than "
          "pupils of the same ability get at the schools open to all, it is wrong for the law to "
          "allow private and selective schools.", "Oe ∧ Ou → ¬Oq",
          lambda w: not (w["Oe"] and w["Ou"]) or not w["Oq"],
          sources="Swift 2003",
          proof="lean/AuditSociety.lean: Schools.EDGEBAR"),
    Axiom("PARENTSELITE", "If parents have a right to choose how their own children are brought up "
          "and taught, it is permissible for the law to allow private and selective schools.",
          "Vj → Oq", lambda w: not w["Vj"] or w["Oq"],
          proof="lean/AuditSociety.lean: Schools.PARENTSELITE"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "VOUCHERS": "the government need not give parents school vouchers",
    "PARENTSRIGHT": "parents have no right to choose how their children are brought up and taught, the parents' own beliefs and values included, even within limits that protect the children from serious harm",
    "CHOICEVOUCHER": "a parents' right to choose does not call for school vouchers",
    "VOUCHERGAINS": "pupils who use vouchers do not learn more",
    "GAINSVOUCHER": "gains for the pupils who use vouchers do not call for vouchers",
    "FAIROPPORTUNITY": "justice does not need fair equality of opportunity",
    "SORTING": "vouchers do not leave public schools with more of the pupils who need most help",
    "SORTINGBAR": "sorting of pupils does not rule out vouchers",
    "PRIVATESCHOOLS": "the law ought to bar private schools, selective schools, or both",
    "ELITEEDGE": "private and selective schools give no better chances than equal ability gets elsewhere",
    "EDGEBAR": "better chances for some pupils do not make private and selective schools wrong",
    "PARENTSELITE": "a parents' right to choose does not cover private and selective schools",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. The voucher answers are the main cores; the
# answers on the gains of voucher pupils and on the better chances of elite schools are SIDE cores.
# PRIVATESCHOOLS (Oq) bundles private and selective schools, so its negation is weak: bar private
# schools, selective ones, or both. A voucher holder (vouchers spend at private schools) who rejects
# Oq can only mean «bar selective schools»: the two SIDE cores on PRIVATESCHOOLS say so (audit N3:
# a link claim Nu → Oq would hold only on the strong reading, and would make a 13th claim).
# Sources sit only on the version their authors hold (RSI round 3): Coons & Sugarman keep private
# schools, parents' choice and the better chances of elite schools, and deny that these make such
# schools wrong (EDGEBAR); Gutmann 1987 grants the better chances, allows private schools and
# rejects vouchers on principle, not on test scores (GAINSVOUCHER). Swift 2003 and Brighouse &
# Swift 2014 argue against private and selective schools, not about vouchers or their test scores:
# «cf.», on the version that rejects the bridge (GAINSVOUCHER). Other versions show no source.
# Headline fairness (round 4): in SIDE each bridge comes before its fact (GAINSVOUCHER before
# VOUCHERGAINS, EDGEBAR before ELITEEDGE), so the unsourced views lead with the version that
# grants the facts (the better chances of elite schools are hardly disputed).
CORES = {frozenset(k): v for k, v in [
    ({"FAIROPPORTUNITY"}, "school choice: vouchers, and private and selective schools; justice does "
                          "not need fair equality of opportunity (cf. Friedman 1955)"),
    ({"SORTING", "EDGEBAR"}, "school vouchers: they need not leave public schools with more of the "
                             "pupils who need most help (Coons & Sugarman 1978)"),
    ({"SORTING"}, "school vouchers: they need not leave public schools with more of the pupils who "
                  "need most help"),
    ({"SORTINGBAR"}, "school vouchers, even if they leave public schools with more of the pupils who "
                     "need most help"),
    ({"VOUCHERS", "PARENTSRIGHT", "GAINSVOUCHER", "EDGEBAR"},
     "no school vouchers: how children are brought up and taught is not for parents alone to choose "
     "(see Gutmann 1987)"),
    ({"VOUCHERS", "PARENTSRIGHT"}, "no school vouchers: how children are brought up and taught is "
                                   "not for parents alone to choose"),
    ({"VOUCHERS", "CHOICEVOUCHER"}, "no school vouchers: parents may choose a school, but public "
                                    "money need not follow their choice"),
    ({"VOUCHERS", "PARENTSRIGHT", "PRIVATESCHOOLS"}, "public schools for all: no vouchers, and no "
                                                     "private or selective schools"),
    ({"VOUCHERS", "CHOICEVOUCHER", "PRIVATESCHOOLS", "PARENTSELITE", "GAINSVOUCHER"},
     "public schools for all: fair equality of opportunity limits what parents may choose, so no "
     "vouchers, and no private or selective schools (cf. Swift 2003; cf. Brighouse & Swift 2014)"),
    ({"VOUCHERS", "CHOICEVOUCHER", "PRIVATESCHOOLS", "PARENTSELITE"},
     "public schools for all: fair equality of opportunity limits what parents may choose, so no "
     "vouchers, and no private or selective schools"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"PRIVATESCHOOLS", "PARENTSELITE"}, "but the law ought to bar selective schools, and a parents' "
                                         "right to choose does not cover them"),
    ({"PRIVATESCHOOLS", "PARENTSRIGHT"}, "but the law ought to bar selective schools, and parents have no "
                                         "right to choose how their children are brought up and taught, the parents' own beliefs and values included, "
                                         "even within limits that protect the children from serious harm"),
    ({"GAINSVOUCHER"}, "gains for the pupils who use vouchers do not call for vouchers"),
    ({"VOUCHERGAINS"}, "pupils who use vouchers do not learn more (cf. Abdulkadiroğlu, Pathak & "
                       "Walters 2018)"),
    ({"EDGEBAR"}, "better chances for some pupils do not make private and selective schools wrong"),
    ({"ELITEEDGE"}, "private and selective schools give no better chances than pupils of the same "
                    "ability get elsewhere"),
]}
# The sourced cores above hold a SIDE claim too; ALSO keeps its line under them.
ALSO = {frozenset({"SORTING", "EDGEBAR"}): (SIDE[frozenset({"EDGEBAR"})],),
        frozenset({"VOUCHERS", "PARENTSRIGHT", "GAINSVOUCHER", "EDGEBAR"}):
            (SIDE[frozenset({"GAINSVOUCHER"})], SIDE[frozenset({"EDGEBAR"})]),
        frozenset({"VOUCHERS", "CHOICEVOUCHER", "PRIVATESCHOOLS", "PARENTSELITE", "GAINSVOUCHER"}):
            (SIDE[frozenset({"GAINSVOUCHER"})],)}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
