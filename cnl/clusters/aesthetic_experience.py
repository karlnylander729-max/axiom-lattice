"""Atlas English for the aesthetic_experience cluster."""
from cnl.lexicon import N, A, PN, V2

N("experience"); A("aesthetic"); A("painful"); A("pleasant")
N("pleasure taken in attending to an object for its own sake",
  "pleasures taken in attending to an object for its own sake")
N("perceptual attention to the form and sensible qualities of an object",
  "perceptual attentions to the form and sensible qualities of an object")
N("experience of a kind different from every other",
  "experiences of a kind different from every other")
N("perception"); N("perception of sensible qualities", "perceptions of sensible qualities")
N("special kind of experience in attending to art",
  "special kinds of experience in attending to art")
PN("we", plural=True); PN("introspection")
V2("include"); V2(("find", "found", "found"))

_AE = ("every aesthetic experience is a pleasure taken in attending to an object for its own "
       "sake")
_AV = ("every aesthetic experience is a perceptual attention to the form and sensible "
       "qualities of an object")
_AX = "every aesthetic experience is an experience of a kind different from every other"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "AESTHETICKINDS": f"Either {_AE} or we are such that either {_AV} or {_AX}.",
    "TRAGEDY": "Some aesthetic experience is such that both that experience is painful and "
               "that experience is not pleasant.",
    "TRAGEDYPLEASURE": f"If {_AE}, then no aesthetic experience is such that both that "
                       "experience is painful and that experience is not pleasant.",
    "LITERATURE": "Some aesthetic experience includes no perception of sensible qualities.",
    "LITERATUREPERCEPTION": f"If {_AV}, then every aesthetic experience includes some "
                            "perception.",
    "NOSPECIALSTATE": "Introspection finds no special kind of experience in attending to art.",
    "SPECIALSTATE": f"If {_AX}, then introspection finds some special kind of experience in "
                    "attending to art.",
}

HIDDEN = {
    "PERCEPTIONSENSIBLE": "Every perception that some aesthetic experience includes is a "
                          "perception of sensible qualities.",
}

NOTES = {
    "AESTHETICKINDS": "The three theories are about aesthetic experience as a kind, so each "
                      "disjunct is a universal ('every aesthetic experience is ...'), not one "
                      "disjunction per experience (that would allow a mix). The grammar has "
                      "two-way 'either' only; the second and third disjuncts are nested under "
                      "'we are such that' (the subject is idle, as in the language cluster). "
                      "Each theory's content is an opaque noun.",
    "TRAGEDY": "The example 'e.g. of tragedy' is dropped. 'Some aesthetic experiences' "
               "becomes 'some aesthetic experience'.",
    "TRAGEDYPLEASURE": "'aesthetic experience is pleasure' is AESTHETICKINDS' first disjunct.",
    "LITERATURE": "The examples (novels, mathematical proofs) are dropped.",
    "LITERATUREPERCEPTION": "'perceptual attention' is AESTHETICKINDS' second disjunct. The "
                            "consequent says 'includes perception', as written; LITERATURE "
                            "denies 'perception of sensible qualities'. See PERCEPTIONSENSIBLE.",
    "PERCEPTIONSENSIBLE": "Hidden: the atom layer writes Av -> not Lj, so it reads "
                          "'perception' in LITERATUREPERCEPTION as 'perception of sensible "
                          "qualities'. The gap matters: reading a novel includes seeing the "
                          "print. The defender of LITERATURE needs that perception to be no "
                          "perception of sensible qualities, or not part of the aesthetic "
                          "experience.",
    "NOSPECIALSTATE": "'only ordinary attention' is dropped: 'only' on an object noun phrase "
                      "('finds only X') has no grammar. 'special kind of experience in "
                      "attending to art' is an opaque noun.",
    "SPECIALSTATE": "'a kind of its own' is AESTHETICKINDS' third disjunct. 'would find it' "
                    "is read as an indicative conditional ('finds'): with the counterfactual "
                    "the conflict needs CENTERING, and the antecedent is a thesis, not a "
                    "supposition about another world. 'it' becomes 'some special kind of "
                    "experience in attending to art'.",
}
