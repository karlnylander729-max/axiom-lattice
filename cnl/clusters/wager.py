"""Atlas English for the wager cluster."""
from cnl.lexicon import N, A, PN, V1, V2, add

N("belief"); N("pragmatic reason"); A("genuine"); N("option")
A("epistemically rational"); A("practically rational")
PN("our evidence"); PN("belief in God")
V1("believe", "in God")
V2(("leave", "left", "left"), "open")
add("have a larger expected value than", "V2",
    'v2 haveV ("a" ++ "larger" ++ "expected" ++ "value" ++ "than")')
add("give epistemic rationality to", "V2",
    'v2 (irr "give" "gave" "given") ("epistemic" ++ "rationality" ++ "to")')
add("give practical rationality to", "V2",
    'v2 (irr "give" "gave" "given") ("practical" ++ "rationality" ++ "to")')

_ES = "our evidence leaves open the statement that God exists"
_WA = "believing in God has a larger expected value than not believing in God"
_BG = "either belief in God is epistemically rational or belief in God is practically rational"
_EE = ("no pragmatic reason gives epistemic rationality to some belief and no pragmatic reason "
       "gives practical rationality to some belief")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "NOEVIDENCEEITHERWAY": _s(_ES),
    "WAGERVALUE": f"If {_ES}, then {_WA}.",
    "VALUERATIONAL": f"If {_WA}, then belief in God is practically rational and some pragmatic "
                     "reason gives practical rationality to belief in God.",
    "MANYGODS": "Believing in God does not have a larger expected value than not believing in "
                "God.",
    "WILLTOBELIEVE": f"If {_ES} and the statement that God exists is a genuine option, then "
                     f"{_BG}.",
    "EVIDENTIALISM": _s(_EE),
    "EVIDENCEONLY": f"If {_EE} and {_ES}, then belief in God is not epistemically rational and "
                    "belief in God is not practically rational.",
}

ARGUMENTS = {
    "VALUERATIONAL": [
        f"If {_WA}, then belief in God is practically rational and some pragmatic reason "
        "gives practical rationality to belief in God.",
        _s(_WA),
        "Belief in God is a belief.",
        "so, some pragmatic reason gives practical rationality to some belief.",
    ],
}

HIDDEN = {
    "BELIEFINGOD": "Belief in God is a belief.",
    "GODGENUINE": "The statement that God exists is a genuine option.",
}

PACKS = ()

NOTES = {
    "NOEVIDENCEEITHERWAY": "'leaves it open whether God exists' (an embedded question) "
                           "becomes 'leaves open the statement that God exists': the evidence "
                           "settles neither that statement nor its negation, inside the verb.",
    "WAGERVALUE": "'If so' is spelled out as NOEVIDENCEEITHERWAY. 'the larger expected value' "
                  "is one fixed verb 'has a larger expected value than', compared with 'not "
                  "believing in God'. The colon reason ('an infinite gain if God exists, a "
                  "finite loss if not') is dropped: numeric and infinite expected values have "
                  "no form in the grammar.",
    "VALUERATIONAL": "'(practically)' becomes 'practically rational'. The 'so' conclusion "
                     "('practical reasons can make a belief rational') is kept as a second "
                     "conjunct about belief in God, since the atom layer puts ¬Ee in the "
                     "consequent; its general form follows in ARGUMENTS (proved) with "
                     "BELIEFINGOD. 'can make' is read as 'gives' (actual), as Ee is.",
    "BELIEFINGOD": "Hidden: VALUERATIONAL speaks of belief in God; EVIDENTIALISM of every "
                   "belief. The atom layer's ¬Ee in VALUERATIONAL needs belief in God to be a "
                   "belief.",
    "MANYGODS": "The reason ('many incompatible possible gods each promise infinite gain to "
                "their own believers') is dropped: possessive 'their own believers' and "
                "infinite gain have no form. The claim is the negated comparison.",
    "WILLTOBELIEVE": "'a live, forced and momentous question' becomes 'genuine option' "
                     "(the term for a live, forced and momentous option); 'live' is taken by "
                     "a verb in another cluster, and the grammar has no disjunction or "
                     "coordination of adjectives. The example 'such as whether God exists' is "
                     "what lets the general claim apply to God; it is HIDDEN GODGENUINE, and "
                     "the claim keeps the condition. 'rational' becomes 'epistemically or "
                     "practically rational', the atom Bg.",
    "GODGENUINE": "Hidden: the claim's example ('such as whether God exists') asserts it; the "
                  "atom layer writes Es -> Bg without the condition. Without it, "
                  "[EVIDENCEONLY, EVIDENTIALISM, NOEVIDENCEEITHERWAY, WILLTOBELIEVE] is "
                  "consistent.",
    "EVIDENTIALISM": "'never make it rational in any way, epistemic or practical' becomes two "
                     "negated existentials, one per kind of rationality. 'practical reasons "
                     "for a belief' becomes 'pragmatic reason' (a reason that gives a belief "
                     "rationality is a reason for it). The noun is 'pragmatic reason' because the "
                     "name 'practical reason' (the faculty) belongs to another cluster.",
    "NEWCONFLICT": "FOL finds [EVIDENCEONLY, EVIDENTIALISM, NOEVIDENCEEITHERWAY, "
                   "VALUERATIONAL, WAGERVALUE] minimal without the hidden BELIEFINGOD: "
                   "EVIDENCEONLY says belief in God is not practically rational, VALUERATIONAL "
                   "says it is. Real; the atom layer misses it as minimal because its "
                   "VALUERATIONAL contains ¬Ee and so conflicts without EVIDENCEONLY.",
    "EVIDENCEONLY": "'not rational in either way' becomes two negated clauses. 'evidence' is "
                    "'our evidence', as in NOEVIDENCEEITHERWAY.",
}
