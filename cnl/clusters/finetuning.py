"""Atlas English for the finetuning cluster."""
from cnl.lexicon import N, A, AP, PN

N("multiverse")
A("physical")
AP("fine-tuned for life"); AP("designed")
PN("the physical constants", plural=True); PN("our universe")

CLAIMS = {
    "FINETUNED": "The physical constants are fine-tuned for life.",
    "EXPLAIN": "If the physical constants are fine-tuned for life, then either our universe "
               "is designed or some physical multiverse exists.",
    "NOMULTIVERSE": "No physical multiverse exists.",
    "DESIGNGOD": "If our universe is designed, then God exists.",
}

NOTES = {
    "FINETUNED": "'The constants' becomes 'the physical constants', as the atom Ft says.",
    "EXPLAIN": "'needs design or a physical multiverse to explain it' is read as the material "
               "conditional, as the atom layer does. 'to explain it' is dropped: the claim "
               "is that one of the two holds. 'was designed' becomes 'is designed' (the "
               "result state); tense is lost.",
    "NOMULTIVERSE": "The colon gloss (many universes in which the physical constants differ) "
                    "defines 'physical multiverse' and is dropped.",
    "DESIGNGOD": "'was designed' becomes 'is designed', as in EXPLAIN.",
}
