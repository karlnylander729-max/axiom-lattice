"""Atlas English for the disobedience cluster."""
from cnl.lexicon import N, A, PN, V1, V1have, V2, V3

N("democracy", "democracies"); N("law"); N("citizen"); N("injustice", "injustices")
N("state"); N("person", "people")
A("serious"); A("seriously unjust")
V1have("legitimate authority")
V2("obey"); V2("belong", "to")
V3("break", "in protest against")
V3("break", "in secret or while evading punishment to resist")
PN("public lawbreaking in protest")
PN("lawbreaking in protest against laws judged unjust")
PN("respect for the law")
V1("help", "to end some serious injustices sooner than lawful means alone")
V1(("lead", "led", "led"), "other citizens to break laws that are merely disliked")
V1("decline")

_CIT = "citizen that belongs to some democracy"
_QW = (f"some {_CIT} is permitted to break some law in protest against some serious "
       "injustice")
_NOTQW = (f"no {_CIT} is permitted to break some law in protest against some serious "
          "injustice")
_FF = (f"every {_CIT} is such that that citizen ought to obey every law that belongs to that "
       "democracy")
_IF = ("it is necessary that every seriously unjust law is such that no person ought to obey "
       "that law")
_OH = (f"some {_CIT} is permitted to break some law in secret or while evading punishment to "
       "resist some serious injustice")
_JM = "public lawbreaking in protest helps to end some serious injustices sooner than lawful means alone"
_NO = ("lawbreaking in protest against laws judged unjust leads other citizens to break laws "
       "that are merely disliked and respect for the law declines")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "DISOBEDIENCE": _s(_QW),
    "DUTYTOOBEY": f"{_s(_FF)[:-1]} and it is possible that some seriously unjust law is such "
                  "that some person ought to obey that law.",
    "OBEYBAR": f"If {_FF}, then {_NOTQW}.",
    "OBEYAUTHORITY": f"If {_FF}, then some state has legitimate authority.",
    "UNJUSTLAW": _s(_IF),
    "UNJUSTBREAK": f"If {_IF}, then {_QW}.",
    "PROTESTWORKS": _s(_JM),
    "WORKSPERMIT": f"If {_JM}, then {_QW}.",
    "LAWLESSNESS": _s(_NO),
    "LAWLESSBAR": f"If {_NO}, then {_NOTQW}.",
    "FIDELITYTOLAW": _s(_OH.replace("some " + _CIT, "no " + _CIT, 1)),
    "UNJUSTCOVERT": f"If {_IF}, then {_OH}.",
}

ARGUMENTS = {
    "UNJUSTROUTE": [_s(_IF), f"If {_IF}, then {_QW}.", f"so, {_QW}."],
    "WORKSROUTE": [_s(_JM), f"If {_JM}, then {_QW}.", f"so, {_QW}."],
}

NOTES = {
    "DISOBEDIENCE": "'It is sometimes morally permissible for citizens of a democracy to "
                    "break a law' becomes 'some citizen that belongs to some democracy is "
                    "permitted to break some law ...': 'sometimes' quantifies over citizens and "
                    "laws. 'morally' is left to the deontic 'permitted'. 'break X in protest "
                    "against Y' is one three-place predicate.",
    "DUTYTOOBEY": "'a moral duty to obey' becomes 'ought to obey'. 'its laws' becomes 'every "
                  "law that belongs to that democracy'. 'even an unjust law' adds nothing to "
                  "'every law' and is dropped. The 'and so' conclusion is asserted, so it stays "
                  "as a second conjunct: 'can give them a duty' is read as possibility, and "
                  "'them' (citizens) becomes 'some person', the weaker reading the atom layer "
                  "takes (¬If). The conflict with UNJUSTLAW is possibility against necessity.",
    "OBEYBAR": "The colon reason 'they ought to work to change it by lawful means instead' is "
               "dropped. 'never permissible' becomes 'no citizen ... is permitted'.",
    "OBEYAUTHORITY": "'some governments' becomes 'some state', the exact politics sentence "
                     "(atom Ah).",
    "UNJUSTLAW": "'gives no one a moral duty to obey it' is read as a necessary moral "
                 "principle, so that DUTYTOOBEY's 'can' denies it.",
    "PROTESTWORKS": "Opaque name plus verb phrase. Lost: the present perfect ('has helped'), "
                    "the counterfactual 'would have', and the quantifier inside 'some serious "
                    "injustices'. The example (segregation in the United States) is dropped.",
    "LAWLESSNESS": "The generic 'when ... ' becomes two opaque present-tense statements. Lost: "
                   "the causal 'come to', and 'because they judge them unjust' becomes "
                   "'judged unjust' inside the name.",
    "FIDELITYTOLAW": "'in secret or while evading punishment ... to resist' is one opaque "
                     "three-place predicate. The colon reason ('those who break a law in "
                     "protest ought to do so openly and accept the punishment') is dropped. "
                     "'even' is dropped.",
    "UNJUSTCOVERT": "The example (those who hid people escaping slavery) is dropped.",
}
