"""Giving cluster: the drowning child, distance, demandingness, charity or justice,
and effective giving.

Imports NODEMAND (atom Dm) from normative ethics: the demandingness objection to
act consequentialism is the everyday "no one has to give everything away".
Run: uv run giving.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NODEMAND = next(a for a in ethics.AXIOMS if a.id == "NODEMAND")

ATOMS = atoms("Qk", "Yw", "Yn", "Yg", "Dm", "Yh", "Ym")

AXIOMS = [
    Axiom("POND", "One ought to save a child drowning in a shallow pond in front of one, even if "
          "it ruins one's expensive clothes.", "Qk", lambda w: w["Qk"],
          sources="Singer 1972"),
    Axiom("AIDWORKS", "Donations to the most effective aid charities save lives at a low cost.",
          "Yw", lambda w: w["Yw"],
          sources="Singer 2009; questioned by Deaton 2013"),
    Axiom("IMPARTIAL", "Distance makes no moral difference: the life of a stranger far away "
          "counts as much as the life of a stranger nearby.", "Yn", lambda w: w["Yn"],
          sources="Singer 1972; criticized by Kamm 2007"),
    Axiom("NODISTANCE", "If one ought to save the drowning child, donations save lives at a low "
          "cost, and distance makes no moral difference, then well-off people have a duty to give "
          "some of their money to save distant poor people.", "Qk ∧ Yw ∧ Yn → Yg",
          lambda w: not (w["Qk"] and w["Yw"] and w["Yn"]) or w["Yg"],
          sources="Singer 1972; Unger 1996",
          proof="lean/AuditCivic.lean: Giving.NODISTANCE"),
    Axiom("CHARITY", "Giving to help distant poor people is good, but it is charity, not a duty.",
          "¬Yg", lambda w: not w["Yg"],
          sources="Narveson 2003"),
    Axiom("ITERATE", "If well-off people have a duty to give some money to save distant lives, "
          "they have a duty to keep giving until giving more would cost them as much as it helps "
          "others: that is, most of what they have.", "Yg → Dm",
          lambda w: not w["Yg"] or w["Dm"],
          sources="Singer 1972; Unger 1996; criticized by Murphy 2000 and Cullity 2004",
          proof="lean/AuditCivic.lean: Giving.ITERATE"),
    NODEMAND,
    Axiom("HARMPOOR", "Well-off people share in causing global poverty, through trade rules and "
          "other institutions that harm the poor.", "Yh", lambda w: w["Yh"],
          sources="Pogge 2002; denied by Risse 2005"),
    Axiom("RECTIFY", "If well-off people share in causing global poverty, they have a duty to "
          "give to the poor: as a matter of justice, not charity.", "Yh → Yg",
          lambda w: not w["Yh"] or w["Yg"],
          sources="Pogge 2002",
          proof="lean/AuditCivic.lean: Giving.RECTIFY"),
    Axiom("EFFECTIVE", "If well-off people have a duty to give, they ought to give where their "
          "money does the most good.", "Yg → Ym", lambda w: not w["Yg"] or w["Ym"],
          sources="Singer 2015; MacAskill 2015",
          proof="lean/AuditCivic.lean: Giving.EFFECTIVE"),
    Axiom("PERSONALCAUSE", "People who give may give to causes they care about, such as a local "
          "hospital or the arts, even when their money would do more good elsewhere.", "¬Ym",
          lambda w: not w["Ym"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "POND": "one need not save the child at that cost",
    "AIDWORKS": "donations do not reliably save lives",
    "IMPARTIAL": "distance makes a moral difference",
    "NODISTANCE": "the pond differs in other ways: an emergency, with one person able to help",
    "CHARITY": "giving to the distant poor is a duty",
    "ITERATE": "the duty to give stops short of most of what one has",
    "NODEMAND": "morality is very demanding",
    "HARMPOOR": "the well-off do not cause global poverty",
    "RECTIFY": "harm done by global rules calls for reform, not giving",
    "EFFECTIVE": "givers may choose their causes",
    "PERSONALCAUSE": "give where it does the most good",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. Main cores: the duty views and the replies that
# keep giving a matter of charity. SIDE: where to give, and the answer to the argument from
# harm, which every position must give.
CORES = {frozenset(k): v for k, v in [
    ({"CHARITY", "NODEMAND"}, "the demanding view: well-off people ought to give until giving "
                              "more would cost as much as it helps (Singer 1972; Unger 1996)"),
    ({"CHARITY", "ITERATE"}, "the moderate view: a duty to give, but not most of what one has "
                             "(Murphy 2000; Cullity 2004)"),
    ({"AIDWORKS"}, "aid skepticism: donations do not reliably save lives, so the drowning "
                   "child is not like the distant poor (Deaton 2013)"),
    ({"IMPARTIAL"}, "distance matters: the duty to rescue those near is stronger than the duty "
                    "to aid those far away (see Kamm 2007)"),
    ({"NODISTANCE"}, "the emergency reply: the drowning child is a rare emergency that one person "
                     "alone can meet, unlike distant poverty, so giving stays charity"),
    ({"POND"}, "no duty of rescue: one need not save even the drowning child at that cost, so "
               "giving stays charity"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"PERSONALCAUSE"}, "effective altruism: give where it does the most good (Singer 2015; "
                        "MacAskill 2015)"),
    ({"EFFECTIVE"}, "givers may choose their causes"),
    ({"HARMPOOR"}, "the well-off do not cause global poverty (Risse 2005)"),
    ({"RECTIFY"}, "harm done by global rules calls for reform, not giving"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
