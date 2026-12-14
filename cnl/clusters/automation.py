"""Atlas English for the automation cluster."""
from cnl.lexicon import N, AP, PN, V1, V2, V1have, add

N("person", "people"); N("worker"); N("machine"); N("country", "countries")
AP("able to work")
AP("owed enough help to not be made worse off by the change")
PN("the government")
V1("slow", "the use of machines that replace workers")
V1have("a real chance to earn a living by work")
V1(("lose", "lost", "lost"), "a job to machines")
V1("earn", "much less for many years after")
V1(("get", "got", "got"), "help that makes up little of what is lost")
V1have("a moral right to keep a job when someone finds a way to get the work done at a lower "
       "cost")
V2("replace"); V2("use")
add("raise the total wealth of", "V2", 'v2 (mkV "raise") ("the" ++ "total" ++ "wealth" ++ "of")')

_JQ = "the government ought to slow the use of machines that replace workers"
_NOTJQ = "the government ought not to slow the use of machines that replace workers"
_WJ = "every person that is able to work ought to have a real chance to earn a living by work"
_AL = ("it will be the case that because machines do much of the work now done by people, "
       "many people are unable to earn a living from work")
_JV = ("every worker that loses a job to machines is owed enough help to not be made worse off "
       "by the change")
_JL = ("every worker that loses a job to machines is such that both that worker earns much less "
       "for many years after and that worker gets help that makes up little of what is lost")
_WY = ("every machine that replaces some worker raises the total wealth of every country that "
       "uses that machine")
_KN = ("no person has a moral right to keep a job when someone finds a way to get the work done "
       "at a lower cost")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SLOWMACHINES": _s(_JQ),
    "RIGHTTOWORK": _s(_WJ),
    "WORKSLOW": f"If {_WJ} and {_AL}, then {_JQ}.",
    "DISPLACEDOWED": _s(_JV),
    "LASTINGLOSS": _s(_JL),
    "OWEDSLOW": f"If {_JV} and {_JL}, then {_JQ}.",
    "MACHINEGAINS": _s(_WY),
    "GAINSNOSLOW": f"If {_WY}, then {_NOTJQ}.",
    "NOJOBRIGHT": _s(_KN),
    "JOBRIGHTBAR": f"If {_KN}, then {_NOTJQ}.",
}

PACKS = ("D",)

ARGUMENTS = {
    "GAINSCHAIN": [_s(_WY), f"If {_WY}, then {_NOTJQ}.", f"so, {_NOTJQ}."],
}

NOTES = {
    "PACKS": "D (obligations are consistent): SLOWMACHINES says 'ought to slow', the two bars "
             "say 'ought not to slow'.",
    "SLOWMACHINES": "The example 'e.g. by a tax on such machines' is dropped. 'slow the use of "
                    "machines that replace workers' is one opaque predicate.",
    "RIGHTTOWORK": "'Everyone who is able to work' becomes 'every person that is able to work' "
                   "('able to work' is the basic_income entry).",
    "WORKSLOW": "The second antecedent is the basic_income AUTOMATION sentence, as the atom "
                "layer reads it (one atom Al). The WORKSLOW wording ('machines will leave many "
                "people unable to earn a living from work') is shorter but the same claim.",
    "DISPLACEDOWED": "'Workers who lose their jobs to machines' is read as 'every worker that "
                     "loses a job to machines' (a universal, not a generic: a generic repeated "
                     "in OWEDSLOW would compile to an unlinked atom). 'are owed enough help to "
                     "keep them from being made worse off by the change' is one opaque "
                     "predicate.",
    "LASTINGLOSS": "Read as a universal (see DISPLACEDOWED); the original is an empirical "
                   "generalization, so the universal is stronger than intended. 'the help they "
                   "get makes up little of what they lose' becomes 'gets help that makes up "
                   "little of what is lost' (pronouns removed).",
    "OWEDSLOW": "The antecedents are the DISPLACEDOWED and LASTINGLOSS sentences; 'while' is "
                "read as 'and'.",
    "MACHINEGAINS": "'make the country that uses them richer as a whole' becomes 'raises the "
                    "total wealth of every country that uses that machine'. The concessive "
                    "'even though some of its people lose' is dropped: it concedes a cost and "
                    "adds nothing the bar uses.",
    "GAINSNOSLOW": "The antecedent is the MACHINEGAINS sentence.",
    "NOJOBRIGHT": "'No one' becomes 'no person'. 'a moral right to keep a job when someone finds "
                  "a way to get the work done at a lower cost' is one opaque predicate; the "
                  "'when' condition is not analysed.",
    "JOBRIGHTBAR": "The antecedent is the NOJOBRIGHT sentence.",
}
