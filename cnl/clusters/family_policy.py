"""Atlas English for the family_policy cluster."""
from cnl.lexicon import PN, V1

PN("the government"); PN("marriage")
PN("advantages in tax or benefits for married couples", plural=True)
V1(("give", "gave", "given"), "married couples advantages in tax or benefits that couples who "
   "are not married do not get")
V1(("make", "made", "made"), "parents more likely to stay together and their children better "
   "off than the same parents would be if they raised their children without marrying")
V1(("lead", "led", "led"), "few couples to marry or to stay married who would not have done "
   "so without them")
V1(("pay", "paid", "paid"), "parents a regular sum of money for each child they raise "
   "whatever the income of the parents and whether or not they work")
V1("share", "in the cost of raising children instead of leaving it to parents alone")

_CAE = ("the government ought to give married couples advantages in tax or benefits that "
        "couples who are not married do not get")
_NOTCAE = f"it is false that {_CAE}"
_CAF = ("marriage makes parents more likely to stay together and their children better off "
        "than the same parents would be if they raised their children without marrying")
# State neutrality, word for word as in the public_theology cluster (atom He).
_HE = ("the government ought to favour none of the views of the good life that its citizens "
       "hold including their beliefs about God over the others")
_CAG = ("advantages in tax or benefits for married couples lead few couples to marry or to "
        "stay married who would not have done so without them")
_CAH = ("the government ought to pay parents a regular sum of money for each child they raise "
        "whatever the income of the parents and whether or not they work")
_NOTCAH = f"it is false that {_CAH}"
_CAI = ("every citizen ought to share in the cost of raising children instead of leaving it "
        "to parents alone")
# Reciprocity, word for word as in the basic_income cluster (atom Eb).
_EB = ("every person that is able to work is such that if that person lives on what others "
       "produce, then that person ought to contribute something in return")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MARRIAGEPREMIUM": _s(_CAE),
    "MARRIAGECAUSE": _s(_CAF),
    "MARRIAGEBRIDGE": f"If {_CAF}, then {_CAE}.",
    "NEUTRALMARRIAGE": f"If {_HE}, then {_NOTCAE}.",
    "SMALLEFFECT": _s(_CAG),
    "SMALLBAR": f"If {_CAG}, then {_NOTCAE}.",
    "CHILDBENEFIT": _s(_CAH),
    "SHAREDCOST": _s(_CAI),
    "SHAREDBRIDGE": f"If {_CAI}, then {_CAH}.",
    "RECIPROCITYCHILD": f"If {_EB}, then {_NOTCAH}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. Every 'need not give/"
             "pay' is written 'it is false that the government ought to ...'.",
    "MARRIAGEPREMIUM": "The advantage is one opaque predicate (double object, relative clause "
                       "with negation inside).",
    "MARRIAGECAUSE": "'Marriage itself makes ...' becomes 'marriage makes ...'. The causal "
                     "verb 'makes' keeps the point of 'itself' (an effect of marriage, not of "
                     "who marries); the emphasis is lost. The counterfactual comparison stays "
                     "inside one opaque predicate. MARRIAGEBRIDGE repeats the whole sentence.",
    "NEUTRALMARRIAGE": "The antecedent is the NEUTRALITY sentence of public_theology, word for "
                       "word (atom He); the original omits 'including their beliefs about "
                       "God'. The reason 'marriage is one view of how to live among others' is "
                       "dropped (rule 2).",
    "SMALLEFFECT": "The advantages are a plural name. 'lead few couples to marry ... who would "
                   "not have done so without them' is one opaque predicate: 'few' here counts "
                   "couples whose choice is counterfactually caused, which needs a quantifier "
                   "inside a counterfactual relative clause.",
    "CHILDBENEFIT": "'whatever the parents' income and whether or not they work' stays inside "
                    "the opaque predicate (no possessives, no free relatives). The label is "
                    "dropped.",
    "SHAREDCOST": "The passive 'the cost of raising children ought to be shared by all "
                  "citizens, not carried by parents alone' becomes 'every citizen ought to "
                  "share in the cost of raising children instead of leaving it to parents "
                  "alone' (one opaque predicate). The reason 'since everyone depends on the "
                  "next generation' is dropped (rule 2).",
    "SHAREDBRIDGE": "The reason 'the money is for the child' is dropped (rule 2).",
    "RECIPROCITYCHILD": "The antecedent is the RECIPROCITY sentence of basic_income, word for "
                        "word (atom Eb). The reason (parents who can work and do not get it "
                        "without giving anything in return) is dropped (rule 2).",
}
