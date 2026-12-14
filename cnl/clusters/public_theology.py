"""Atlas English for the public_theology cluster."""
from cnl.lexicon import N, PN, V1, V1have

N("country", "countries")
PN("the government")
PN("citizens and lawmakers", plural=True)
V1("support", "a law that binds everyone for theological reasons alone")
V1("base", "their support for every law that binds everyone only on reasons that every "
   "reasonable citizen can accept whatever their beliefs about God")
V1("ask", "citizens to support laws only for reasons that others can accept")
V1("wrong", "those whose most basic reasons are theological reasons")
V1("favour", "none of the views of the good life that its citizens hold including their "
   "beliefs about God over the others")
V1have("an established church")
V1("fund", "faith schools on the same terms as public schools")

# The parents' right, word for word as in the school_choice cluster (atom Vj).
_VJ = ("every parent has a right to choose how their own children are brought up and taught "
       "including in their own beliefs and values within limits that protect those children "
       "from serious harm")
_QQ = ("citizens and lawmakers are permitted to support a law that binds everyone for "
       "theological reasons alone")
_NOTQQ = ("citizens and lawmakers are forbidden to support a law that binds everyone for "
          "theological reasons alone")
_QY = ("citizens and lawmakers ought to base their support for every law that binds everyone "
       "only on reasons that every reasonable citizen can accept whatever their beliefs about "
       "God")
_TN = ("asking citizens to support laws only for reasons that others can accept wrongs those "
       "whose most basic reasons are theological reasons")
# State neutrality, shared word for word with family_policy (atom He).
_HE = ("the government ought to favour none of the views of the good life that its citizens "
       "hold including their beliefs about God over the others")
_VX = "every country is permitted to have an established church"
_NOTVX = "every country is forbidden to have an established church"
_XW = "the government ought to fund faith schools on the same terms as public schools"
_NOTXW = f"it is false that {_XW}"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "THEOLOGYLAWS": _s(_QQ),
    "PUBLICREASON": _s(_QY),
    "PUBLICBAR": f"If {_QY}, then {_NOTQQ}.",
    "INTEGRITY": _s(_TN),
    "INTEGRITYLAW": f"If {_TN}, then {_QQ}.",
    "NEUTRALITY": _s(_HE),
    "ESTABLISHMENT": _s(_VX),
    "NEUTRALBAR": f"If {_HE}, then {_NOTVX}.",
    "FAITHSCHOOLS": _s(_XW),
    "PARENTSFAITH": f"If {_VJ}, then {_XW}.",
    "NEUTRALSCHOOLS": f"If {_HE}, then {_NOTXW}.",
}

HIDDEN = {
    "SOMECOUNTRY": "Some country exists.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. NEUTRALSCHOOLS says "
             "'need not fund', written 'it is false that the government ought to fund'.",
    "THEOLOGYLAWS": "'citizens and lawmakers' is one plural name (a group), so the permission "
                    "and the PUBLICBAR prohibition are about the same subject. 'support a law "
                    "that binds everyone for theological reasons alone' is one opaque "
                    "predicate: 'alone' (only these reasons) is not analysed.",
    "PUBLICREASON": "The passive 'laws ... ought to be supported only by reasons that ...' "
                    "becomes an active duty of citizens and lawmakers: 'ought to base their "
                    "support for every law that binds everyone only on reasons that ...'. The "
                    "supporters are the ones the atom layer means (PUBLICBAR). The constraint "
                    "is opaque ('only', 'can accept', 'whatever their beliefs'). The label is "
                    "dropped.",
    "PUBLICBAR": "'it is wrong for citizens and lawmakers to support such a law' becomes 'are "
                 "forbidden to support a law that binds everyone ...'. The reason 'some "
                 "reasonable citizens do not accept them' is dropped (rule 2).",
    "INTEGRITY": "The subject is a gerund act type 'asking citizens to support laws only for "
                 "reasons that others can accept'. 'wrongs those whose most basic reasons are "
                 "theological reasons' is one opaque predicate (free relative 'those whose'). "
                 "The gloss 'it asks them to leave out of public life the beliefs by which "
                 "they live' is dropped (rule 2).",
    "NEUTRALITY": "'favour none of the views ... over the others' is one opaque predicate: "
                  "'none of' with 'over the others' (each view against the rest) needs a "
                  "partitive and a reciprocal the grammar lacks. The label is dropped. "
                  "NEUTRALBAR, NEUTRALSCHOOLS and family_policy NEUTRALMARRIAGE repeat it "
                  "word for word; the atom layer reads their shorter antecedents as the same "
                  "claim (atom He).",
    "ESTABLISHMENT": "'it is permissible for a country to have' is read as about any country: "
                     "'every country is permitted to have an established church'.",
    "NEUTRALBAR": "'it is wrong for a country to have' becomes 'every country is forbidden to "
                  "have'. The reason 'the law then favours one faith' is dropped (rule 2).",
    "SOMECOUNTRY": "Hidden: ESTABLISHMENT and NEUTRALBAR are about every country. They clash "
                   "only if some country exists. The atom layer writes Vx and ¬Vx, so it "
                   "assumes one.",
    "PARENTSFAITH": "The antecedent is the PARENTSRIGHT sentence of school_choice, word for "
                    "word (atom Vj). The reason 'otherwise only parents who can pay fees can "
                    "have their children taught in their faith' is dropped (rule 2).",
    "NEUTRALSCHOOLS": "The reason 'public money would then pay for teaching a faith's beliefs "
                      "as true' is dropped (rule 2).",
}
