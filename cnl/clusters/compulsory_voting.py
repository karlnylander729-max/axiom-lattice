"""Atlas English for the compulsory_voting cluster."""
from cnl.lexicon import N, PN, V1, V1have, V2

N("citizen"); N("adult"); N("person", "people")
PN("the government"); PN("compulsory voting")
V2("fine"); V2("limit", "the liberty of")
V1("vote", "in national elections")
V1("prevent", "harm to other people")
V1("treat", "citizens as equals")
V1("need", "an equal say for each citizen in political choices")
V1have("a right not to have political power used over oneself by those who choose "
       "incompetently or dishonestly")
V1(("make", "made", "made"), "governments choose policies that serve poor citizens better")
V1(("bring", "brought", "brought"), "in voters who would vote only if fined for not voting and "
   "who know less about politics on average than citizens who vote freely")

_FINE = "fine some citizen that does not vote in national elections"
_BE = f"the government is permitted to {_FINE}"
_NOTBE = f"the government is forbidden to {_FINE}"
_WL = "every citizen ought to vote in national elections"
_YJ = "compulsory voting makes governments choose policies that serve poor citizens better"
_OY = "treating citizens as equals needs an equal say for each citizen in political choices"
_ZH = ("it is obligatory that every adult is such that either the government limits the "
       "liberty of that adult in order to prevent harm to other people or the government does "
       "not limit the liberty of that adult")
_XY = ("compulsory voting brings in voters who would vote only if fined for not voting and who "
       "know less about politics on average than citizens who vote freely")
_KY = ("every person has a right not to have political power used over oneself by those who "
       "choose incompetently or dishonestly")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "COMPULSORYVOTING": _s(_BE),
    "DUTYTOVOTE": _s(_WL),
    "ENFORCEDUTY": f"If {_WL}, then {_BE}.",
    "TURNOUTPOLICY": _s(_YJ),
    "EQUALTURNOUT": f"If {_OY} and {_YJ}, then {_BE}.",
    "NOHARMVOTE": f"If {_ZH}, then {_NOTBE}.",
    "KNOWLESS": _s(_XY),
    "COMPETENCEBAR": f"If {_KY} and {_XY}, then {_NOTBE}.",
}

NOTES = {
    "LAW": "'It is permissible (wrong) for the government of a democracy to fine citizens who "
           "do not vote' becomes 'the government is permitted (forbidden) to fine some "
           "citizen that does not vote in national elections', as in drug_laws. Permitted "
           "and forbidden are exact duals, so no pack is needed. 'of a democracy' is lost: "
           "'the government' is the shared name from free_speech.",
    "COMPULSORYVOTING": "The label 'compulsory voting' is dropped from the claim.",
    "DUTYTOVOTE": "'Citizens of a democracy have a moral duty to' becomes 'every citizen ought "
                  "to'; 'of a democracy' is lost.",
    "TURNOUTPOLICY": "Claim = the main proposition. The reason 'because poor citizens then "
                     "vote as much as rich citizens' is dropped (rule 2); its 'as much as' is "
                     "a comparison between quantities. 'makes governments choose policies that "
                     "serve poor citizens better' is one opaque phrase.",
    "EQUALTURNOUT": "Antecedents are EQUALSAY (epistocracy, atom Oy) and TURNOUTPOLICY without "
                    "its 'because' clause.",
    "NOHARMVOTE": "Antecedent is the free_speech HARMPRINCIPLE sentence (atom Zh). The reason "
                  "'not voting harms no one else' is dropped (rule 2). It is the premise that "
                  "makes the harm principle bear on fines; the claim states the bridge "
                  "directly.",
    "KNOWLESS": "Group comparison 'know less, on average, than citizens who vote freely' has "
                "no grammar. The claim becomes one opaque phrase about what compulsory voting "
                "brings in; a bare plural subject would give two unlinked atoms in KNOWLESS "
                "and COMPETENCEBAR. The reading 'the voters compulsory voting adds are those "
                "who would vote only if fined' is an interpretation.",
    "COMPETENCEBAR": "Antecedent COMPETENCE is the epistocracy sentence (atom Ky). The reason "
                     "'it makes the electorate less competent' is dropped (rule 2).",
}
