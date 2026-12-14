"""Atlas English for the sleeping_beauty cluster."""
from cnl.lexicon import N, AP, V1, V1have, V2, add

# Two tokens, so that a sentence may start with the name (cnl.atlas_english._tokens).
add("Sleeping Beauty", "PN", 'pn ("Sleeping" ++ "Beauty") S3')
N("piece of evidence about the coin", "pieces of evidence about the coin")
V2("gain", "on waking")
AP("available to Sleeping Beauty on Sunday")
V1have("a credence of one half in heads on waking")
V1have("a credence of one third in heads on waking")
V1have("a credence of one half in heads on being told that it is Monday")
V1(("give", "gave", "given"), "equal credence to Monday and Tuesday given tails")

_NV = ("every piece of evidence about the coin that Sleeping Beauty gains on waking is "
       "available to Sleeping Beauty on Sunday")
_IC = "Sleeping Beauty ought to give equal credence to Monday and Tuesday given tails"
_MH = ("Sleeping Beauty ought to have a credence of one half in heads on being told that it "
       "is Monday")

CLAIMS = {
    "NOEVIDENCE": _NV[0].upper() + _NV[1:] + ".",
    "NOCHANGE": f"If {_NV}, then Sleeping Beauty ought to have a credence of one half in heads "
                "on waking.",
    "CENTERED": _IC + ".",
    "MONDAYHALF": _MH + ".",
    "THIRDER": f"If {_IC} and {_MH}, then Sleeping Beauty ought to have a credence of one third "
               "in heads on waking and Sleeping Beauty ought not to have a credence of one half "
               "in heads on waking.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D (deontic seriality): NOCHANGE gives 'ought to have credence one half', THIRDER "
             "'ought not to have it'. Without D these two obligations are consistent.",
    "CREDENCE": "Credences with numerical values ('one half', 'one third') have no grammar: "
                "each credence statement is one opaque predicate of Sleeping Beauty. The "
                "arithmetic of conditionalization is lost, so nothing links 'one third' to "
                "'not one half' except THIRDER's own words.",
    "NOEVIDENCE": "'gains no new evidence ... that she lacked on Sunday' becomes 'every piece "
                  "of evidence about the coin that Sleeping Beauty gains on waking is available "
                  "to Sleeping Beauty on Sunday'. Tense ('lacked') is inside the predicate "
                  "'available to Sleeping Beauty on Sunday'.",
    "NOCHANGE": "'Without new evidence' is read as the NOEVIDENCE sentence. 'ought to stay at "
                "its earlier value of one half' becomes 'ought to have a credence of one half "
                "in heads on waking'; the persistence from Sunday ('stay') is lost and the "
                "Sunday value is taken as given.",
    "CENTERED": "'Given tails' (a conditional credence) and 'its being Monday / Tuesday' are "
                "inside one opaque predicate.",
    "MONDAYHALF": "The reason 'the coin could be tossed after the Monday waking' is dropped: "
                  "it does not reach the credence without probability theory. 'If told that "
                  "it is Monday' is inside the opaque predicate.",
    "THIRDER": "'Updating ... by conditionalization' is the method, not a condition, and is "
               "dropped. 'not one half' is kept as an explicit second obligation, so the "
               "conflict with NOCHANGE rests on the text and on pack D, not on arithmetic.",
}
