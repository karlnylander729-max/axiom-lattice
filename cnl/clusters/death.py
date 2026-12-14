"""Atlas English for the death cluster."""
from cnl.lexicon import N, A, PN, V1, V2, add

N("person", "people"); N("soul")
A("immaterial")
PN("death"); PN("prenatal non-existence")
V1("die"); V1("live", "forever"); V1("exist", "at the time of the harm of death")
V2("survive")
add("be bad for", "V2", 'v2be "bad for"')
add("be good for", "V2", 'v2be "good for"')

_DB = "every person that dies is such that death is bad for that person"
_HX = "every person that dies exists at the time of the harm of death"
_ED = "we do not survive death"
_IG = "every person is such that living forever is good for that person"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "DEATHBAD": _s(_DB),
    "HARMNEEDSSUBJ": f"If {_DB}, then {_HX}.",
    "NOSOULENDS": f"If we are not souls, then {_ED}.",
    "NOSUBJECT": "Every person that does not survive death does not exist at the time of the "
                 "harm of death.",
    "SYMMETRY": f"If {_DB}, then every person that dies is such that prenatal non-existence "
                "is bad for that person.",
    "NOPRENATAL": "No person is such that prenatal non-existence is bad for that person.",
    "SOULSURVIVE": "If we are souls, then we survive death.",
    "NOSOUL": "We are not immaterial souls.",
    "MORELIFE": f"If {_DB}, then {_IG}.",
    "TEDIUM": "No person is such that living forever is good for that person.",
}

HIDDEN = {
    "WEDIE": "We are people and we die.",
    "SOULSIMMATERIAL": "Every soul is immaterial.",
}

NOTES = {
    "DEATHBAD": "'the one who dies' becomes 'every person that dies'. 'death' is a name (one "
                "abstract thing), so 'death is bad for that person' is not about that "
                "person's own death as an event; the grammar has no 'the death of'.",
    "HARMNEEDSSUBJ": "'the subject exists when death harms them' becomes 'every person that "
                     "dies exists at the time of the harm of death'. The 'when' clause is "
                     "kept as one fixed predicate: the grammar has no temporal clauses. So "
                     "the time of the harm (at death, before it, or eternal: Feldman, "
                     "Pitcher) stays inside the predicate and is not analysed.",
    "NOSOULENDS": "'death ends our existence' becomes 'we do not survive death'.",
    "NOSUBJECT": "General, as the original ('the subject'): every person that does not "
                 "survive death does not exist at the time of the harm of death. The same "
                 "fixed predicate as HARMNEEDSSUBJ.",
    "SYMMETRY": "'If death is bad, prenatal non-existence is too': the elided 'bad' is made "
                "explicit as 'bad for that person', with the subjects of DEATHBAD.",
    "NOPRENATAL": "'not bad for us' becomes 'no person is such that prenatal non-existence is "
                  "bad for that person': the grammar has no object pronoun 'us', and 'us' "
                  "here is any of us. 'is not bad for' (negated copular verb) does not parse.",
    "SOULSURVIVE": "'death does not end us' becomes 'we survive death'.",
    "NOSOUL": "Kept: 'immaterial souls'. NOSOULENDS and SOULSURVIVE say 'souls'; see "
              "SOULSIMMATERIAL.",
    "MORELIFE": "'an immortal life would be good for the one whose life it is' becomes "
                "'every person is such that living forever is good for that person' "
                "(gerund act type). The counterfactual 'would' is dropped: a counterfactual "
                "with 'that person' bound across it was not attempted, and the atom layer "
                "reads it as a plain proposition (Ig). The bridge note ('death is bad only "
                "as a loss of goods') is a source note, not content.",
    "TEDIUM": "'would not be good for the one who lives it' becomes 'no person is such that "
              "living forever is good for that person'. Same loss of 'would' as MORELIFE.",
    "WEDIE": "Hidden: DEATHBAD, SYMMETRY, HARMNEEDSSUBJ, MORELIFE and TEDIUM are about every "
             "person (that dies); NOSOULENDS and NOSOUL are about us. All three atom "
             "conflicts need that we are people and that we die. The atom layer applies the "
             "general claims to us silently.",
    "SOULSIMMATERIAL": "Hidden: NOSOUL denies that we are immaterial souls; NOSOULENDS needs "
                       "that we are not souls. The step needs 'every soul is immaterial' "
                       "(true by the usual definition, but not stated). Without it, a "
                       "material soul view escapes the Epicurean conflict.",
}
