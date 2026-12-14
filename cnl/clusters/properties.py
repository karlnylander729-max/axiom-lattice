"""Atlas English for the properties cluster."""
from cnl.lexicon import N, A, V2, PN, add

N("universal"); N("property", "properties"); N("trope"); N("class", "classes")
N("relation")
# Same entries as modality (identical entries merge): modal realism is its Lr sentence.
N("possible world"); N("universe"); A("concrete")
PN("instantiation"); PN("primitive resemblance")
V2("resemble"); V2("primitively resemble")
add("be coextensive with", "V2", 'v2be "coextensive with"')

_PX = "some property that some thing has exists"
_UA = "some universal exists"
_NOUA = "no universal exists"
_LR = "every possible world is a concrete universe"
_HK = "some property is coextensive with some property other than that property"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ONEOVERMANY": _s(_PX),
    "PROPKINDS": f"If {_NOUA}, then every property is such that either that property is a "
                 "trope or that property is a class.",
    "INSTRELATION": f"If {_UA}, then instantiation is a relation.",
    "INSTREGRESS": "Instantiation is not a relation.",
    "TROPELIKENESS": f"If some trope exists and {_NOUA}, then every trope that resembles some "
                     "trope primitively resembles that trope.",
    "CLASSLIKENESS": f"If some property is a class and {_NOUA}, then every property that is a "
                     "class is such that in virtue of the fact that every thing that has that "
                     "property primitively resembles every thing that has that property, that "
                     "property is a property.",
    "RESEMBLANCEREGRESS": "Some universal is primitive resemblance.",
    "COEXTENSION": _s(_HK),
    "CLASSPOSSIBLE": f"If some property is a class and {_HK}, then {_LR}.",
    "ACTUALISM": "Not every possible world is a concrete universe.",
}

HIDDEN = {
    "TROPESALIKE": "If some trope exists, then some trope resembles some trope.",
    "RESEMBLANCEEXISTS": "If some thing primitively resembles some thing, then primitive "
                         "resemblance exists.",
}

NOTES = {
    "ONEOVERMANY": "The claim is 'properties exist'; the datum (distinct things are alike) and "
                   "the example (two red balls) are its reason and are dropped. 'Something they "
                   "have' is kept as 'that some thing has'.",
    "PROPKINDS": "Partial. 'Every property is a universal, a trope or a class' cannot be said: "
                 "'is a universal' linearizes as 'is an universal' (the article rule reads the "
                 "letter 'u' as a vowel). The sentence keeps the nominalist half: if no "
                 "universal exists, every property is a trope or a class. Lost: when universals "
                 "exist, that each property is one of the three. 'If properties exist' is "
                 "dropped: the universal over properties holds vacuously when none exists.",
    "INSTRELATION": "'Having a universal is standing in a relation of instantiation to it' "
                    "becomes 'instantiation is a relation' (instantiation is the name of having "
                    "a property). The reason 'a universal is distinct from the things that have "
                    "it' is dropped.",
    "INSTREGRESS": "'Having a property cannot be standing in a relation to it' becomes "
                   "'instantiation is not a relation' (a non-relational tie). The regress is the "
                   "reason and is dropped. 'cannot' is not kept as a modal: the name is rigid "
                   "and the conflicts need only the actual world.",
    "TROPELIKENESS": "'The likeness of two red tropes is primitive resemblance' becomes 'every "
                     "trope that resembles some trope primitively resembles that trope' (the "
                     "example 'red' dropped). See TROPESALIKE.",
    "CLASSLIKENESS": "'What makes a class a property ... is the primitive resemblance of its "
                     "members' uses 'in virtue of' (grounding). Members of a class property are "
                     "the things that have it. 'not a random collection' and the label "
                     "'(resemblance nominalism)' are dropped.",
    "RESEMBLANCEREGRESS": "The claim is 'it is a universal after all'; the reason (one relation "
                          "that many pairs share) is dropped. Written as identity 'some "
                          "universal is primitive resemblance' (the article bug blocks 'is a "
                          "universal'). See RESEMBLANCEEXISTS.",
    "COEXTENSION": "Wave 2: 'some property is coextensive with some property other than "
                   "that property'. Distinctness is now stated with 'other than', and "
                   "'coextensive with' is a two-place copular verb. Before, 'coextensive with "
                   "some distinct property' was one opaque one-place predicate. Still lost: "
                   "'exactly the same actual instances' is the word 'coextensive' (at the "
                   "actual world); spelling it out needs 'every thing has that property if "
                   "and only if it has the other one', i.e. two anaphors to two properties. "
                   "The example (heart, kidney) is dropped.",
    "CLASSPOSSIBLE": "'Modal realism' is the modality sentence for Lr ('every possible world "
                     "is a concrete universe'). The middle step 'the classes must contain merely "
                     "possible things' is dropped. 'can have' read as 'have' (COEXTENSION's "
                     "content), as the atom layer does (one atom Hk).",
    "ACTUALISM": "The claim is 'modal realism is false', written as the negation of the "
                 "modality Lr sentence. 'Only actual things exist: there are no merely possible "
                 "things' is the reason and is dropped.",
    "TROPESALIKE": "Hidden: TROPELIKENESS says how alike tropes resemble, not that any do. The "
                   "regress (RESEMBLANCEREGRESS) bites trope theory only if some tropes are "
                   "alike: the one-over-many datum, restated for tropes.",
    "RESEMBLANCEEXISTS": "Hidden: RESEMBLANCEREGRESS makes primitive resemblance a universal, "
                         "but Ua is 'some universal exists'. The step needs: if things "
                         "primitively resemble, the resemblance is an entity that exists. "
                         "Resemblance nominalists (Rodriguez-Pereyra 2002) deny exactly this; "
                         "they take resemblance facts without a resemblance entity.",
}
