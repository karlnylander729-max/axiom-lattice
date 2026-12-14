"""Atlas English for the punishment cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, V1have, add

N("punishment"); N("person", "people"); N("agent")
N("principle of retribution", "principles of retribution")
N("completed crime"); N("failed attempt")
A("morally justified"); A("innocent"); A("harshly punished")
AP("justified by consequences"); AP("justified by retribution")
V1("limit", "punishment to the guilty"); V1("rest", "on consequences")
PN("basic desert"); V1have("source freedom")
V2("receive"); V2("control")
add("be morally responsible for", "V2", 'v2be "morally responsible for"')
add("act noun", "N", 'noun (mkN "act")')

add("be an attempt at the same crime as", "V2", 'v2be "an attempt at the same crime as"')

_PN = "some punishment is morally justified"
_CS = "some punishment is justified by consequences"
_RT = "some punishment is justified by retribution"
_LT = "some principle of retribution limits punishment to the guilty"
_PI = "some punishment that some innocent person receives is morally justified"
_CP = "every thing that we are morally responsible for is such that we control that thing"
_PAIR = ("every completed crime is such that every failed attempt that is an attempt at the "
         "same crime as that completed crime is such that it is {} that that completed crime "
         "is more harshly punished than that failed attempt")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PUNISH": _s(_PN),
    "GROUNDS": "Every morally justified punishment is such that either that punishment is "
               "justified by retribution or that punishment is justified by consequences.",
    "RETDESERT": f"If {_RT}, then some agent has basic desert.",
    "DESERTREQ": "It is necessary that every agent that has basic desert is such that both that "
                 "agent is morally responsible for some act and that agent has source "
                 "freedom.",
    "SCAPEGOAT": f"If {_CS} and no principle of retribution limits punishment to the guilty, "
                 f"then {_PI}.",
    "NORETLIMIT": f"If {_CS}, then no principle of retribution that does not rest on "
                  "consequences limits punishment to the guilty.",
    "NOSCAPEGOAT": "No punishment that some innocent person receives is morally justified.",
    "NOMEANS": "Every punishment that is justified by consequences is justified by "
               "retribution.",
    "HARSHER": _s(_PAIR.format("obligatory")),
    "CONTROLDESERT": f"If {_CP} and {_RT}, then {_PAIR.format('forbidden')}.",
    "CONTROLP": _s(_CP),
}

HIDDEN = {
    "PAIREXISTS": "Some failed attempt is an attempt at the same crime as some completed "
                  "crime.",
    "LIMITBRIDGE": f"If {_LT}, then some principle of retribution that does not rest on "
                   "consequences limits punishment to the guilty.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D (some ideal world exists): HARSHER says a harsher punishment is obligatory, "
             "CONTROLDESERT says it is forbidden. Without D both hold when no ideal world "
             "exists, and neither atom conflict follows.",
    "JUSTIFIED": "'morally justified' is a new surface form: A('justified') already exists in "
                 "induction for epistemic justification.",
    "PUNISH": "'Punishment is sometimes justified' becomes 'some punishment is morally "
              "justified' ('sometimes' quantifies over punishments).",
    "GROUNDS": "'Punishment needs retributive or consequentialist grounds' becomes: every "
               "morally justified punishment is justified by retribution or justified by "
               "consequences. With PUNISH this gives the atom layer's Rt or Cs.",
    "CS": "Atom Cs ('punishment is justified by its consequences') is 'some punishment is "
          "justified by consequences' everywhere, also in ethics (PUNCONS). 'its' is dropped "
          "(no pronouns; 'justified by consequences' is one predicate). Atom Rt is 'some "
          "punishment is justified by retribution'.",
    "RETDESERT": "'Retribution needs basic desert' becomes: if some punishment is justified "
                 "by retribution, then some agent has basic desert. The original does not say "
                 "whose desert; the atom layer chains it to DESERTREQ and to R and S, which "
                 "are about us. That step (the deserving agent is one of us) is a hidden "
                 "premise of the joint layer, not of this cluster.",
    "DESERTREQ": "'needs' read as necessity, in the form freewill uses for NEEDSRC. "
                 "'responsibility' is 'morally responsible for some act' (freewill's RESP).",
    "SCAPEGOAT": "'limits it to the guilty' is one fixed predicate, 'limits punishment to the "
                 "guilty'. 'Punishing the innocent is sometimes justified' becomes 'some "
                 "punishment that some innocent person receives is morally justified'.",
    "NORETLIMIT": "Kept exactly: 'no principle of retribution that does not rest on "
                  "consequences'. That is weaker than SCAPEGOAT's 'no principle of "
                  "retribution'; see LIMITBRIDGE.",
    "LIMITBRIDGE": "Hidden: the atom layer uses one atom Lt for 'some principle of "
                   "retribution limits punishment to the guilty' (SCAPEGOAT) and 'some such "
                   "principle that does not rest on consequences does' (NORETLIMIT). The "
                   "bridge says a limiting principle that rests on consequences never limits "
                   "alone. This is what rule consequentialism (Rawls 1955) denies: its limit "
                   "rests on consequences. The joint conflict needs it.",
    "NOSCAPEGOAT": "'never justified' becomes 'no punishment that some innocent person "
                   "receives is morally justified'.",
    "NOMEANS": "The claim is the first clause, read per punishment: every punishment that is "
               "justified by consequences is justified by retribution. The colon gloss (one "
               "may punish someone for the good it does only if that person deserves it) "
               "restates it with desert; it is dropped, as it adds the desert link that "
               "RETDESERT already states. 'may' is dropped.",
    "HARSHER": "'Completed crimes ought to be punished more than failed attempts' is a "
               "comparison between a crime and a failed attempt at the same crime; 'at the "
               "same crime' makes that explicit (without it the sentence compares every "
               "completed crime with every failed attempt, which is false and not meant). A "
               "bare-plural generic parses, but a generic compiles to one opaque atom, so its "
               "negation in CONTROLDESERT would not conflict with it. 'punished more' becomes "
               "'more harshly punished'. Read de re: for each such pair, it is obligatory.",
    "CONTROLDESERT": "'what is under our control' is 'what we control' (same sentence as "
                     "CONTROLP). 'ought not to be punished more' is 'it is forbidden that ... "
                     "is more harshly punished' (obligatory not), not 'not obligatory'.",
    "CONTROLP": "'We are responsible only for what we control' becomes: every thing that we "
                "are morally responsible for is such that we control that thing. "
                "'responsible' is moral responsibility (Nagel's moral luck).",
    "PAIREXISTS": "Hidden: HARSHER and CONTROLDESERT quantify over pairs of a completed crime "
                  "and a failed attempt at the same crime. They conflict only if some such "
                  "pair exists. The atom layer (Pc vs ¬Pc) assumes it.",
}
