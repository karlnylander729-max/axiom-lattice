"""Atlas English for the selection cluster."""
from cnl.lexicon import N, AP, PN, V1, V1modal, V2

N("gene"); N("organism"); N("thing")
V1modal("can", "cannot", "be a unit of selection")
AP("copied exactly over many generations")
AP("context-dependent in fitness effect")
PN("natural selection")
V1(("spread", "spread", "spread"))
V2("act", "on"); V2("carry")
V2("lower", "the survival and reproduction of")

_GJ = "natural selection acts on some gene"
_OK = "natural selection acts on some organism"
_RU = ("every thing that can be a unit of selection is copied exactly over many "
       "generations")
_NOORG = "no organism can be a unit of selection"
_GH = "genes are context-dependent in fitness effect"
_OX = ("some gene is such that both that gene spreads and that gene lowers the survival and "
       "reproduction of every organism that carries that gene")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SOMEUNIT": f"Either {_GJ} or {_OK}.",
    "REPLICATORS": _s(_RU),
    "ORGANISMSNOTCOPIED": f"If {_RU}, then {_NOORG}.",
    "GENECONTEXT": _s(_GH),
    "BOOKKEEPING": f"If {_GH}, then {_OK}.",
    "NOGENESELECTION": "Natural selection acts on no gene.",
    "OUTLAWGENES": _s(_OX),
    "OUTLAWSELECTION": f"If {_OX}, then natural selection acts on that gene.",
}

ARGUMENTS = {
    "ORGANISMSNOTCOPIED": [
        "No organism is copied exactly over many generations.",
        f"so, if {_RU}, then {_NOORG}.",
    ],
}

HIDDEN = {
    "SELECTEDISUNIT": "Every organism that natural selection acts on can be a unit of "
                      "selection.",
}

PACKS = ()

NOTES = {
    "SOMEUNIT": "'Some natural selection' (mass) becomes the name 'natural selection'. "
                "'whole organisms' becomes 'organism' throughout ('whole' only contrasts "
                "organisms with genes). The VP disjunction 'on genes or on whole organisms' "
                "becomes a clause disjunction.",
    "REPLICATORS": "'passed on as exact copies' becomes the predicate 'copied exactly over many "
                   "generations'. 'Only Xs can be units' becomes 'every thing that can be a unit "
                   "of selection is X' (same necessary condition). 'can be a unit of selection' "
                   "is one opaque modal predicate: the noun 'unit' takes the article 'an' in the "
                   "grammar, and 'only Ns can be units' (plural after 'can be') does not parse.",
    "ORGANISMSNOTCOPIED": "The reasons ('organisms die', 'sexual reproduction breaks up their "
                          "genomes') are dropped: Atlas English has no possessive 'their "
                          "genomes'. The asserted step ('so organisms are not passed on as "
                          "copies') goes to ARGUMENTS as a premise; the argument is proved. The "
                          "claim is the conditional on REPLICATORS, as in the atom layer.",
    "SELECTEDISUNIT": "Hidden: the atom layer writes ORGANISMSNOTCOPIED as 'Ru -> no selection "
                      "acts on organisms', but the text concludes only that organisms are not "
                      "units of selection. The step from 'not a unit of selection' to 'selection "
                      "does not act on it' needs this bridge: what selection acts on can be a "
                      "unit of selection. Without it, both conflicts with ORGANISMSNOTCOPIED "
                      "are consistent.",
    "GENECONTEXT": "The dependence 'depends on the other genes it is combined with' is kept as "
                   "one opaque predicate 'context-dependent in fitness effect' (the grammar has "
                   "no dependence or 'other'). The sickle-cell example is dropped. Generic "
                   "bare plural, as in the original 'a gene's effect'.",
    "BOOKKEEPING": "The middle part ('its own fitness is only an average over those genes, a way "
                   "of keeping the books') is the reason, not part of the asserted "
                   "consequent; it is dropped (possessive 'its own fitness', 'average over'). "
                   "The claim is the conditional the atom layer uses.",
    "NOGENESELECTION": "'never' (quantifying over times) becomes atemporal 'acts on no gene'.",
    "OUTLAWGENES": "'Some genes' becomes 'some gene'. 'while' (simultaneity) becomes 'both ... "
                   "and': the temporal overlap is lost. 'the organisms that carry them' becomes "
                   "'every organism that carries that gene'. The label 'meiotic drive' is "
                   "dropped.",
    "OUTLAWSELECTION": "'If so' is spelled out as OUTLAWGENES. 'those genes' is the donkey "
                       "anaphor 'that gene'. 'against the organisms' is dropped: the grammar has "
                       "no way to say selection acts against one thing while it acts on another.",
}
