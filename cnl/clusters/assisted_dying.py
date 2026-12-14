"""Atlas English for the assisted_dying cluster."""
from cnl.lexicon import N, A, PN, V1, V2, V3, Adv, add

N("adult"); N("adult of sound mind", "adults of sound mind"); N("patient"); N("person", "people")
A("terminally ill"); A("innocent"); A("vulnerable"); A("wrong"); A("permissible"); A("dying")
PN("the government"); PN("assisted dying"); PN("assisted dying with safeguards")
PN("the duty not to kill one person"); PN("the duty to save five others from death")
V2("ban"); V3("ban", "for"); V2("allow"); V2("ask", "for"); V1("ask", "to die")
V2("kill"); V2("outweigh"); V2("allow", "the death of")
V1("suffer", "in a way that no care can relieve without ending the life of the sufferer")
V1(("choose", "chose", "chosen"), "death under pressure")
V2("limit", "the liberty of")
V1("prevent", "harm to other people")
Adv("intentionally")
add("be in itself morally worse than", "V2", 'v2be "in itself morally worse than"')


_ZH = ("it is obligatory that every adult is such that either the government limits the "
       "liberty of that adult in order to prevent harm to other people or the government does "
       "not limit the liberty of that adult")
_SOUND = ("every terminally ill adult of sound mind that asks for assisted dying is such that the "
          "government is forbidden to ban assisted dying for that adult of sound mind")
_YU = ("some terminally ill patient suffers in a way that no care can relieve without ending the "
       "life of the sufferer")
_YB = ("were it the case that the government allows assisted dying with safeguards, it "
       "would be the case that some vulnerable person chooses death under pressure")
_YF = "every innocent person is such that intentionally killing that person is wrong"
_YE = ("every person is such that it is false that killing that person is in itself morally "
       "worse than allowing the death of that person")
_NOTYF = ("not every innocent person that asks to die is such that intentionally killing that "
          "person is wrong")
_MAYBAN = "the government is permitted to ban assisted dying"
_NOBAN = "the government is forbidden to ban assisted dying"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LEGALDYING": _s(_SOUND),
    "OWNLIFE": f"If {_ZH}, then {_SOUND}.",
    "MERCY": _s(_YU),
    "MERCYLAW": f"If {_YU}, then {_NOBAN}.",
    "PRESSURE": _s(_YB),
    "PRESSUREBAN": f"If {_YB}, then {_MAYBAN}.",
    "SANCTITY": _s(_YF),
    "SANCTITYLAW": f"If {_YF}, then {_MAYBAN}.",
    "EQUIVALENCE": _s(_YE),
    "ACTIVEPASSIVE": f"If {_YE}, then {_NOTYF}.",
    "EQUIVALENCEDDA": f"If {_YE}, then the duty not to kill one person does not outweigh the "
                      "duty to save five others from death.",
}

HIDDEN = {
    "BANCOVERSGROUP": f"If {_MAYBAN}, then some terminally ill adult of sound mind that asks for "
                      "assisted dying is such that the government is permitted to ban assisted "
                      "dying for that adult of sound mind.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: EQUIVALENCE says 'it is false that killing ... is in itself morally "
             "worse than ...' (a copular verb cannot be negated directly). FALSITY makes "
             "'false' mean 'not'.",
    "LAW": "'the law may (not) forbid assisted dying' becomes 'the government is permitted "
           "(forbidden) to ban assisted dying' (see free_speech LAW). 'ban' is the same verb as "
           "in free_speech and drug_laws.",
    "LEGALDYING": "'for adults of sound mind who are terminally ill and ask for it' becomes a "
                  "universal over every terminally ill adult of sound mind that asks for "
                  "assisted dying, with a three-place 'ban ... for'.",
    "BANCOVERSGROUP": "Hidden: LEGALDYING and OWNLIFE are about the qualified group; MERCYLAW, "
                      "PRESSUREBAN and SANCTITYLAW are about assisted dying in general. The atom "
                      "layer uses one atom Ya for both. The bridge: permission to ban assisted "
                      "dying is permission to ban it for some adult in the group, which also "
                      "assumes that such an adult exists.",
    "OWNLIFE": "The harm principle is the free_speech sentence (atom Zh). The reason 'their "
               "choice harms no one else' is dropped; with it the claim would follow from the "
               "harm principle, but the grammar does not link the adult's choice to 'prevent "
               "harm to other people'.",
    "MERCY": "'suffer in ways that no care can relieve without ending their lives' is one "
             "opaque predicate ('the sufferer' replaces the pronoun).",
    "PRESSURE": "'Even with safeguards, a law that allows assisted dying would lead ...' "
                "becomes a counterfactual on the government allowing 'assisted dying with "
                "safeguards' (a name). 'end their lives under pressure' becomes 'chooses death "
                "under pressure' (opaque). The examples 'the old, the disabled or the poor' are "
                "dropped.",
    "SANCTITY": "'ending an innocent person's life' becomes 'killing that person'; 'always' is "
                "the universal over innocent persons. 'even when that person asks for it' is a "
                "concession: the universal already covers persons who ask. The label is dropped.",
    "EQUIVALENCE": "'someone' / 'them' becomes 'every person ... that person'. 'letting them "
                   "die' becomes 'allowing the death of that person'.",
    "ACTIVEPASSIVE": "Claim = the conditional ('so if ...'). The premise 'letting a dying "
                     "patient who asks to die do so, by stopping treatment, is permissible' is "
                     "dropped: with it the consequent still needs a principle that an act no "
                     "worse than a permissible act is not wrong, and that such patients are "
                     "innocent. 'is not always wrong' becomes 'not every innocent person that "
                     "asks to die is such that ... is wrong', the exact negation of SANCTITY "
                     "restricted to persons who ask.",
    "EQUIVALENCEDDA": "Consequent is the negation of the double_effect DOINGALLOWING sentence "
                      "(atom Da).",
}
