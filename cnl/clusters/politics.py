"""Atlas English for the politics cluster."""
from cnl.lexicon import N, V1, V1have, V2

N("state"); N("citizen")
V1("act", "on our own moral judgment")
V1have("legitimate authority"); V1have("source freedom")
V2("obey"); V2("consent", "to")
V2("belong", "to")

_AU = "we ought to act on our own moral judgment"

CLAIMS = {
    "AUTONOMY": "We ought to act on our own moral judgment.",
    "AUTHORITY": "Some state has legitimate authority.",
    "AUTONOMYNOAUTH": f"If {_AU}, then no state is such that we ought to obey that state.",
    "CONSENT": "It is necessary that every state that has legitimate authority is such that "
               "every citizen that belongs to that state consents to that state.",
    "NOCONSENT": "Every state is such that most citizens that belong to that state do not "
                 "consent to that state.",
    "AUTONOMYSOURCE": f"If {_AU}, then we have source freedom.",
}

HIDDEN = {
    "AUTHORITYOBEY": "Every state that has legitimate authority is such that we ought to obey "
                     "that state.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): CONSENT says 'needs', read as necessity.",
    "AUTONOMY": "'have a duty to' becomes 'ought to'. 'act on our own moral judgment' is one "
                "predicate. AUTONOMYSOURCE's gloss 'only on one's own judgment' is read as "
                "the same predicate.",
    "AUTHORITY": "'Some states' becomes 'some state': only existence matters.",
    "AUTONOMYNOAUTH": "'rules out a duty to obey' becomes: then no state is such that we ought "
                      "to obey it. Read as a material conditional ('rules out' may be "
                      "necessary).",
    "AUTHORITYOBEY": "Hidden: AUTONOMYNOAUTH denies a duty to obey; AUTHORITY says some state "
                     "has legitimate authority. They conflict only if legitimate authority "
                     "brings a duty (for us) to obey. The atom layer writes ¬Ah for 'no duty "
                     "to obey'.",
    "CONSENT": "'Authority needs consent' becomes: necessarily, every citizen of a state with "
               "legitimate authority consents to that state. 'citizen of' is 'citizen that "
               "belongs to'.",
    "NOCONSENT": "'Citizens have not consented to their government' becomes: for every state, "
                 "most citizens that belong to it do not consent to it. 'government' becomes "
                 "'state' (as in AUTHORITY and CONSENT). The perfect tense is dropped. 'most' "
                 "is Hume's reading; the conflict needs only one non-consenting citizen.",
    "AUTONOMYSOURCE": "'presupposes' is read as a material conditional. The label "
                      "'(contested)' is dropped.",
}
