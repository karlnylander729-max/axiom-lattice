"""Atlas English for the surveillance cluster."""
from cnl.lexicon import N, PN, V1, V1have, V2, V3, add

PN("the government"); N("person", "people"); N("agent")
N("record about all citizens", "records about all citizens")
N("terrorist attack that watching only suspects would miss",
  "terrorist attacks that watching only suspects would miss")
V1(("do", "did", "done"), "nothing wrong")
V1("lose", "nothing of value")
V1("collect", "the communication records of all citizens")
V1have("a right not to have their communication records collected by the government unless "
       "there is good reason to suspect them of a crime")
V2("prevent"); V2("collect")
V3("use", "against")
add("collect the communication records of", "V2",
    'v2 (mkV "collect") "the communication records of"')
add("misuse the communication records of", "V2",
    'v2 (mkV "misuse") "the communication records of"')

# "collects and keeps": both verbs agree, so the forms are spelled out.
_R = '"the communication records of all its citizens without suspecting them of any crime"'
add("collect and keep the communication records of all its citizens without suspecting them "
    "of any crime", "V1",
    f'{{s = table {{S3 => "collects and keeps" ++ {_R} ; P => "collect and keep" ++ {_R}}} ; '
    f'neg = table {{S3 => "does not collect and keep" ++ {_R} ; '
    f'P => "do not collect and keep" ++ {_R}}} ; '
    f'inf = "collect and keep" ++ {_R} ; ger = "collecting and keeping" ++ {_R}}}')

_BULK = ("the government collects and keeps the communication records of all its citizens "
         "without suspecting them of any crime")
_JJ = f"it is permitted that {_BULK}"
_NOTJJ = f"it is forbidden that {_BULK}"
_JZ = ("every person has a right not to have their communication records collected by the "
       "government unless there is good reason to suspect them of a crime")
_JP = ("collecting the communication records of all citizens prevents many terrorist attacks "
       "that watching only suspects would miss")
_JU = ("every person that does nothing wrong is such that if both the government collects the "
       "communication records of that person and it will always be the case that no agent "
       "misuses the communication records of that person, then that person loses nothing of "
       "value")
_XQ = ("it will be the case that some agent uses some record about all citizens that the "
       "government collects against some person that does nothing wrong")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "BULKRECORDS": _s(_JJ),
    "PRIVACYRIGHT": _s(_JZ),
    "PRIVACYBARS": f"If {_JZ}, then {_NOTJJ}.",
    "PREVENTSATTACKS": _s(_JP),
    "PREVENTPERMITS": f"If {_JP}, then {_JJ}.",
    "NOTHINGTOHIDE": _s(_JU),
    "HIDENORIGHT": f"If {_JU}, then no person has a right not to have their communication "
                   "records collected by the government unless there is good reason to "
                   "suspect them of a crime.",
    "MISUSERECORDS": _s(_XQ),
    "MISUSEWRONG": f"If {_XQ}, then {_NOTJJ}.",
}

HIDDEN = {
    "SOMEPERSON": "Some person exists.",
}

NOTES = {
    "SOMEPERSON": "Hidden: HIDENORIGHT says no person has the right; PRIVACYRIGHT says every "
                  "person has it. They clash only if some person exists. The atom layer "
                  "writes both as one atom Jz.",
    "BULKRECORDS": "'It is permissible for the government to' becomes 'it is permitted that "
                   "the government ...' (deontic). 'collect and keep ... without suspecting "
                   "them of any crime' is one opaque verb phrase, spelled out by hand so that "
                   "both verbs agree ('collects and keeps').",
    "PRIVACYRIGHT": "'Everyone' becomes 'every person'. The right is one opaque phrase; the "
                    "pronouns 'their' and 'them' are inside it. The label 'right to privacy' "
                    "is dropped.",
    "PRIVACYBARS": "'a right to privacy' is the PRIVACYRIGHT sentence. 'it is wrong for the "
                   "government to collect ...' becomes 'it is forbidden that' the BULKRECORDS "
                   "proposition, as the atom layer has it (not-Jj): the sentence adds 'and "
                   "keeps' and 'without suspecting them of any crime'. 'even to prevent "
                   "terrorist attacks' is no condition: an unconditional 'forbidden' covers "
                   "every purpose.",
    "PREVENTSATTACKS": "'terrorist attacks that watching only suspects would miss' is one noun "
                       "(the counterfactual 'would miss' is not analysed). The subject is a "
                       "gerund act type.",
    "PREVENTPERMITS": "'it is permissible for the government to collect them' is the "
                      "BULKRECORDS proposition.",
    "NOTHINGTOHIDE": "Generic 'a person who does nothing wrong' becomes 'every person that "
                     "does nothing wrong'. 'when the government collects' and 'if the records "
                     "are never misused' become one conditional. 'never misused' becomes 'it "
                     "will always be the case that no agent misuses ...': past misuse is not "
                     "covered.",
    "HIDENORIGHT": "'there is no right to privacy' becomes 'no person has' the PRIVACYRIGHT "
                   "right. The reason 'a right protects only something of value' is dropped "
                   "(rule 2).",
    "MISUSERECORDS": "'will in time be used against' becomes 'it will be the case that some "
                     "agent uses ... against'; the generic plural becomes 'some record' and "
                     "'some person' (the weakest reading). 'did nothing wrong' becomes 'does "
                     "nothing wrong' (tense lost). The examples (journalists, protesters, "
                     "political opponents) are dropped (rule 2).",
    "MISUSEWRONG": "'it is wrong for the government to collect them' is 'it is forbidden "
                   "that' the BULKRECORDS proposition, as in PRIVACYBARS.",
}
