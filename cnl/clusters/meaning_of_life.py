"""Atlas English for the meaning_of_life cluster."""
from cnl.lexicon import N, V1, V2, V1have, PN, add

# Same entries as freewill (identical entries merge).
add("act noun", "N", 'noun (mkN "act")')
V2("perform")

N("life", "lives")
PN("Sisyphus")
V2("live"); V2("engage", "with")
V1have("objective value")
V1("matter", "when seen against the whole universe")

_MO = ("it is necessary that every person that lives some meaningful life engages with some "
       "thing that has objective value")
_NOTMO = ("it is possible that some person that lives some meaningful life engages with no "
          "thing that has objective value")
_ML = "some person lives some meaningful life"
_CI = "no act that we perform matters when seen against the whole universe"
_MJ = "it is necessary that if some life is meaningful, then God exists"
_VO = "it is necessary that if some thing has objective value, then God exists"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MEANINGFUL": _s(_ML),
    "SISYPHUS": f"If {_NOTMO}, then Sisyphus lives some meaningful life.",
    "NOTSISYPHUS": "Sisyphus lives no meaningful life.",
    "NOOBJVALUE": f"If {_MO}, then no life is meaningful.",
    "COSMICNEED": "Some life is meaningful only if some act that we perform matters when seen "
                  "against the whole universe.",
    "COSMIC": _s(_CI),
    "GODNEED": _s(_MJ),
    "MEANINGGOD": f"If {_MJ} and {_ML}, then God exists.",
    "GODVALUE": f"If {_MJ}, then {_VO}.",
    "NOGODVALUE": "It is possible that both some thing has objective value and God does not "
                  "exist.",
}

NOTES = {
    "MEANINGFUL": "'live a meaningful life' becomes 'lives some meaningful life' (lives are "
                  "objects, so NOOBJVALUE's 'no life is meaningful' contradicts it directly).",
    "SISYPHUS": "'meaning needs no objective value' is the negation of the NOOBJVALUE "
                "antecedent: not necessary = possibly not, so 'it is possible that some person "
                "that lives some meaningful life engages with no thing that has objective "
                "value'. The appositive 'who loves rolling his stone' is the story's "
                "stipulation; it is dropped (no conflict uses it, and the atom layer does not "
                "connect love to meaning either). Loss: the claim no longer says why Sisyphus's "
                "life would be meaningful.",
    "NOTSISYPHUS": "'Even if he loves it' is concessive and is dropped (no truth condition). "
                   "'does not live a meaningful life' becomes 'lives no meaningful life'.",
    "NOOBJVALUE": "'needs' read as necessity. 'engagement with things of objective value' "
                  "becomes 'engages with some thing that has objective value', said of the "
                  "person whose life it is. The reason (cf. Mackie: nothing has objective "
                  "value) is not in the claim.",
    "COSMICNEED": "'A life is meaningful only if ...' becomes 'some life is meaningful only if "
                  "...' (the consequent does not mention the life, so the universal and the "
                  "existential antecedent are equivalent). 'what we do matters' becomes 'some "
                  "act that we perform matters', the weakest reading that contradicts COSMIC. "
                  "'matters when seen against the whole universe' is one opaque predicate.",
    "COSMIC": "'Nothing we do' becomes 'no act that we perform'.",
    "GODNEED": "'needs God' read as: necessarily, if some life is meaningful, God exists.",
    "MEANINGGOD": "Under pack T this follows from GODNEED and MEANINGFUL. No T is used: "
                  "MEANINGGOD is exactly the step from 'needs' (necessity) to the actual world, "
                  "so the atom layer's separate axiom is that step.",
    "GODVALUE": "The claim is the conditional ('only if' = if, then). The colon gloss 'God "
                "matters to meaning as the source of objective value' is a reason and is "
                "dropped; 'source of' has no Atlas English form that would make it a premise.",
    "NOGODVALUE": "The claim is the denial of the GODVALUE consequent: not necessary = "
                  "possibly not. The colon gloss 'some things would have objective value even "
                  "if God did not exist' is a counterfactual; it is dropped, because no pack "
                  "links closest worlds to accessible worlds, so it would not support the "
                  "claim.",
}
