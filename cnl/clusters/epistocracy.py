"""Atlas English for the epistocracy cluster."""
from cnl.lexicon import N, A, V1, V1have

N("political question"); N("citizen")
N("way of sharing political power", "ways of sharing political power")
N("test of political knowledge", "tests of political knowledge")
A("right")
V1("vote")
V1have("its final choice made by those who know most about it rather than by all citizens "
       "equally")
V1have("a right not to have political power used over oneself by those who choose "
       "incompetently or dishonestly")
V1(("know", "knew", "known"), "too little about politics to judge well which policies would "
   "serve even their own aims")
V1have("better policies from those who know most about it than from a vote in which all "
       "citizens count equally")
V1(("lead", "led", "led"), "to the best policies for those governed")
V1("treat", "citizens as equals")
V1("need", "an equal say for each citizen in political choices")
V1(("give", "gave", "given"), "more power to groups that are already richer and more educated "
   "and whose choices favour their own interests and views over those of others")

_ME = ("ought to have its final choice made by those who know most about it rather than by all "
       "citizens equally")
_KY = ("every person has a right not to have political power used over oneself by those who "
       "choose incompetently or dishonestly")
_JX = ("most citizens that vote know too little about politics to judge well which policies "
       "would serve even their own aims")
_NPVP = ("has better policies from those who know most about it than from a vote in which all "
         "citizens count equally")
_OP = ("every way of sharing political power that leads to the best policies for those governed "
       "is right and every way of sharing political power that is right leads to the best "
       "policies for those governed")
_OY = "treating citizens as equals needs an equal say for each citizen in political choices"
_QO = ("every test of political knowledge gives more power to groups that are already richer "
       "and more educated and whose choices favour their own interests and views over those of "
       "others")
_NOME = f"no political question {_ME}"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "EPISTOCRACY": f"Some political question {_ME}.",
    "COMPETENCE": _s(_KY),
    "IGNORANCE": _s(_JX),
    "COMPETENCERULE": f"If {_KY} and {_JX}, then some political question {_ME}.",
    "BETTERPOLICY": f"Some political question {_NPVP}.",
    "RESULTSONLY": _s(_OP),
    "RESULTSRULE": f"If {_OP}, then every political question that {_NPVP} {_ME}.",
    "EQUALSAY": _s(_OY),
    "EQUALSAYBAR": f"If {_OY}, then {_NOME}.",
    "DEMOGRAPHIC": _s(_QO),
    "DEMOGRAPHICBAR": f"If {_QO}, then {_NOME}.",
}

ARGUMENTS = {
    "RESULTSROUTE": [CLAIMS["BETTERPOLICY"], CLAIMS["RESULTSONLY"], CLAIMS["RESULTSRULE"],
                     f"so, some political question {_ME}."],
}

NOTES = {
    "EPISTOCRACY": "'On some political questions, the final choice ought to rest with ...' "
                   "becomes 'some political question ought to have its final choice made by "
                   "...' ('rest with' re-worded; 'decide' and 'settle' are banned). The "
                   "contrast 'rather than by all citizens equally' and 'those who know most "
                   "about it' stay inside one opaque phrase, so the experts are not a "
                   "quantified group.",
    "COMPETENCE": "'People have a right' read as every person (rule 4). The label 'the "
                  "competence principle' is dropped. 'over them' becomes 'over oneself' "
                  "inside the opaque right.",
    "IGNORANCE": "'so little ... that they cannot judge well' becomes 'too little ... to judge "
                 "well' (one opaque phrase; the modal 'cannot' is inside it).",
    "BETTERPOLICY": "Counterfactual comparison of policies ('would choose policies that serve "
                    "citizens better than') is one opaque predicate of the question.",
    "RESULTSONLY": "'The right way is whatever way leads to the best policies' becomes both "
                   "directions of the biconditional. The colon gloss 'equal votes have no "
                   "value in themselves' is dropped (it is the consequence the claim is used "
                   "for, not a separate premise of any conflict).",
    "RESULTSRULE": "'on those questions' is anaphoric to the questions of BETTERPOLICY. The "
                   "faithful form puts the condition on each question: 'every political "
                   "question that has better policies ... ought to ...'. This is equivalent to "
                   "the original under 'those questions' and makes BETTERPOLICY + RESULTSONLY "
                   "entail EPISTOCRACY by form.",
    "EQUALSAY": "'needs' is one opaque verb of the act type 'treating citizens as equals'. "
                "compulsory_voting repeats this sentence (atom Oy).",
    "EQUALSAYBAR": "'on no political question ought the final choice to rest with those who "
                   "know most' becomes 'no political question ought to have its final choice "
                   "made by ...', the exact denial of EPISTOCRACY.",
    "DEMOGRAPHIC": "Modal 'would' (any test there could be) is lost: 'every test of political "
                   "knowledge gives ...'. The two parts (more power; choices favour their own "
                   "interests) are one opaque verb phrase, as DEMOGRAPHICBAR has them.",
}
