"""Atlas English for the ought_can cluster."""
from cnl.lexicon import N, A, Adv, V2, V1modal, add

# Same entries as freewill (identical entries merge).
add("act noun", "N", 'noun (mkN "act")')
V2("perform")
V1modal("could", "could not", "have done otherwise")

N("other act"); N("moral ought"); N("promise"); N("moral dilemma")
A("genuine")
Adv("wrongly")
V2("apply", "to"); V2("guide", "the choice of"); V2("keep")
add("have made himself unable to keep", "V2",
    'v2 haveV ("made" ++ "himself" ++ "unable" ++ "to" ++ "keep")')

_OIC = ("every agent is such that every act is such that if that agent ought to perform that "
        "act, then that agent can perform that act")
_NOTOIC = ("some agent is such that some act is such that that agent both ought to perform "
           "that act and cannot perform that act")
_GUIDE = ("it is necessary that every moral ought that applies to some agent can guide the "
          "choice of that agent")
_SELFDIS = ("every agent that has made himself unable to keep some promise ought to keep that "
            "promise")
_AGG = ("every agent is such that every act is such that every other act is such that if both "
        "that agent ought to perform that act and that agent ought to perform that other act, "
        "then it is obligatory that both that agent performs that act and that agent performs "
        "that other act")
_DL = ("some agent is such that some act is such that some other act is such that both that "
       "agent both ought to perform that act and ought to perform that other act and that agent "
       "cannot both perform that act and perform that other act")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "OIC": _s(_OIC),
    "GUIDEOUGHT": _s(_GUIDE),
    "GUIDEOIC": f"If {_GUIDE}, then {_OIC}.",
    "SELFDISABLED": _s(_SELFDIS),
    "SELFDISABLEDOIC": f"If {_SELFDIS}, then {_NOTOIC}.",
    "WRONGDOING": "Some person wrongly acts.",
    "OICLEEWAY": f"If {_OIC}, then every agent that wrongly acts could have done otherwise.",
    "DILEMMAS": _s(_DL),
    "AGGLOMERATION": _s(_AGG),
    "OICDILEMMA": f"If {_OIC} and {_AGG}, then it is not the case that {_DL}.",
}

PACKS = ("DILEMMAS",)

NOTES = {
    "OIC": "'do something' becomes 'perform some act' (acts as objects, the freewill noun "
           "'act'); 'can' is the possibility operator over accessible worlds, not a separate "
           "ability predicate. The conditional is inside 'every act is such that' because "
           "Atlas English has no object relative clause with a modal ('that that agent ought "
           "to perform').",
    "GUIDEOUGHT": "'must be able to' becomes 'it is necessary that ... can'. 'the one it "
                  "applies to' becomes 'some agent' bound in the restrictor (donkey reading). "
                  "'a moral ought' is a noun; nothing links it to the operator 'ought to'.",
    "GUIDEOIC": "The claim is the 'so' conditional (atoms Gi -> Oi). The reason 'an ought that "
                "cannot be carried out cannot guide choice' is not given as an argument: it "
                "needs a link between the noun 'moral ought' and the operator 'ought to' (what "
                "act carries out a given ought), which Atlas English cannot state.",
    "SELFDISABLED": "'Someone who ...' read as a universal over agents. 'has made himself "
                    "unable to keep' is one opaque two-place predicate (present perfect, "
                    "reflexive and inability inside it); it is not linked to 'can'. 'still' is "
                    "dropped (it marks the contrast, no truth condition).",
    "SELFDISABLEDOIC": "'If so' is replaced by the SELFDISABLED sentence. 'one can be obliged to "
                       "do what one cannot do' is read as the denial of ought implies can (the "
                       "atom layer's ¬Oi). Wave 2: 'some agent ... both ought to perform that "
                       "act and cannot perform that act' (the exact negation of OIC). Before, "
                       "without 'cannot', it was 'not every agent is such that ...'.",
    "WRONGDOING": "'act wrongly' becomes 'wrongly acts' (adverbs come before the verb); "
                  "'some people' becomes 'some person'.",
    "OICLEEWAY": "'one' becomes 'every agent'. Shares 'could have done otherwise' with "
                 "freewill's LEEWAY, which is about 'we'; a conflict across clusters needs "
                 "'we are agents' and that we act wrongly. WRONGDOING is about some person, "
                 "OICLEEWAY about agents: no conflict inside this cluster uses them.",
    "PACKS": "DILEMMAS (wave 2): 'ought' is relative to one of many norms (some norm "
             "requires it), as in Williams' dilemmas, so two oughts that cannot both be met "
             "are consistent and AGGLOMERATION is a substantive claim, not a validity. D is "
             "not needed. The AGGLOMERATION pack is not used: the conflicts use the "
             "AGGLOMERATION sentence (the claim itself and the antecedent of OICDILEMMA), so "
             "dropping that claim is now a real exit.",
    "DILEMMAS": "Wave 2: 'genuine moral dilemmas exist' gets its structure: some agent ought "
                "to perform some act and ought to perform some other act, and cannot both "
                "perform the two (VP coordination plus 'cannot'). Before, the structure was "
                "hidden in the noun 'genuine moral dilemma'. 'genuine' (not merely apparent) "
                "is carried by the norm-relative ought of the pack. Distinctness of the two "
                "acts is not stated ('other act' is a separate noun, see AGGLOMERATION); "
                "'cannot both' makes it follow.",
    "AGGLOMERATION": "'each of two things' becomes two acts named by two nouns ('act', 'other "
                     "act'). Wave 2 'act other than that act' does not help: after it, 'that "
                     "act' picks the nearest act, so the first act cannot be named again. "
                     "'ought to do both' becomes 'it is obligatory that both ...' (the same "
                     "norm-relative reading as 'ought to'). Under DILEMMAS the claim is no "
                     "longer true by form alone (the old FINDING is resolved): one norm may "
                     "require one act and another norm the other act, with no norm requiring "
                     "both.",
    "OICDILEMMA": "'oughts combine' is the AGGLOMERATION sentence; 'no genuine moral dilemma "
                  "exists' is 'it is not the case that' the DILEMMAS sentence. The reason 'one "
                  "would be obliged to do both things and could not' is dropped: deriving it "
                  "needs ought implies can for the joint act, which OIC (about single acts) "
                  "does not give.",
    "NEW": "The old NEW conflicts (OIC + DILEMMAS + OICDILEMMA; GUIDEOUGHT + GUIDEOIC + "
           "DILEMMAS + OICDILEMMA) are gone: they came from agglomeration being valid. With "
           "DILEMMAS, dropping AGGLOMERATION is Williams' exit, as in the atom layer.",
}
