"""Atlas English for the policing cluster."""
from cnl.lexicon import N, AP, PN, V1, V2

N("prison"); N("punishment")
AP("justified by consequences"); AP("justified by retribution")
PN("the government")
PN("money given to social services")
PN("more police", plural=True)
V1("aim", "mainly to rehabilitate offenders")
V1("aim", "mainly to punish harshly")
V1("move", "a large part of the money that now goes to the police to social services")
V1("prevent", "more violent crime than the same money given to the police")
V1(("lead", "led", "led"), "to less violent crime")

V2("prevent", "at least as much crime as")

_QT = "it is obligatory that every prison aims mainly to rehabilitate offenders"
_NOTQT = "it is permitted that some prison does not aim mainly to rehabilitate offenders"
_RT = "punishments are justified by retribution"
_CS = "punishments are justified by consequences"
_VC = ("every prison that aims mainly to punish harshly prevents at least as much crime as "
       "every prison that aims mainly to rehabilitate offenders")
_AT = ("the government ought to move a large part of the money that now goes to the police "
       "to social services")
_EU = "money given to social services prevents more violent crime than the same money given to the police"
_MY = "more police lead to less violent crime"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "REHABILITATE": _s(_QT),
    "RETRIBUTION": _s(_RT),
    "RETRIBUTIONAIM": f"If {_RT}, then {_NOTQT}.",
    "HARSHWORKS": _s(_VC),
    "DETERAIM": f"If {_CS} and {_VC}, then {_NOTQT}.",
    "DEFUND": _s(_AT),
    "SERVICESPREVENT": _s(_EU),
    "SERVICESMOVE": f"If {_EU}, then {_AT}.",
    "MOREPOLICE": _s(_MY),
    "POLICEKEEP": f"If {_MY}, then it is false that {_AT}.",
}

PACKS = ("FALSITY",)

ARGUMENTS = {
    "SERVICESCHAIN": [_s(_EU), f"If {_EU}, then {_AT}.", f"so, {_AT}."],
}

NOTES = {
    "PACKS": "FALSITY: POLICEKEEP says 'need not', written 'it is false that the government "
             "ought to ...'. FALSITY links 'it is false that A' to not-A, so POLICEKEEP denies "
             "DEFUND.",
    "REHABILITATE": "'The main aim of prison ought to be to rehabilitate offenders' becomes 'it "
                    "is obligatory that every prison aims mainly to rehabilitate offenders'. "
                    "'aims mainly to rehabilitate offenders' is one opaque predicate. The colon "
                    "gloss ('to help them live without crime after release') defines "
                    "rehabilitation and is dropped.",
    "RETRIBUTION": "'Punishment is justified by retribution' is the generic 'punishments are "
                   "justified by retribution', the same form as capital CONSEQPUNISH. The colon "
                   "gloss ('offenders ought to get the punishment they deserve') explains "
                   "retribution and is dropped.",
    "RETRIBUTIONAIM": "'need not be' becomes 'it is permitted that some prison does not aim "
                      "mainly to rehabilitate offenders' (the dual of the REHABILITATE "
                      "obligation). The gloss 'it is to give them the punishment they deserve' "
                      "is a further positive aim; it is dropped because the atom form (Rt -> "
                      "¬Qt) does not use it.",
    "HARSHWORKS": "'at least as much crime as' is kept inside one two-place verb 'prevents at "
                  "least as much crime as' (comparison of quantities is outside the grammar). "
                  "The bare plurals are read as 'every prison ... every prison'.",
    "DETERAIM": "'punishment is justified by its consequences' is the capital CONSEQPUNISH "
                "sentence. 'prisons that aim at harsh punishment' is the HARSHWORKS sentence.",
    "DEFUND": "'Governments' becomes the name 'the government' (the form other policy clusters "
              "use). The examples 'such as mental health care, housing and youth work' are "
              "dropped. 'move a large part of the money that now goes to the police to social "
              "services' is one opaque predicate ('now' and 'large' stay inside it).",
    "SERVICESPREVENT": "Comparison of quantities ('more violent crime than the same money "
                       "given to the police'): the subject is the name 'money given to social "
                       "services' and the comparison is one opaque predicate. Examples dropped.",
    "SERVICESMOVE": "'such services' is read as 'social services' (the DEFUND predicate).",
    "MOREPOLICE": "'More police' is a plural name and 'lead to less violent crime' one opaque "
                  "predicate: the comparative of quantity is not analysed.",
    "POLICEKEEP": "'other services' (than the police) is read as the 'social services' of "
                  "DEFUND, as the atom layer does (one atom At). 'need not move' becomes 'it is "
                  "false that the government ought to move'.",
}
