"""Atlas English for the skeptic_responses cluster."""
from cnl.clusters.justification import ACCESS
from cnl.lexicon import N, A, PN, V2, add

N("justification for believing that we are not brains in vats",
  "justifications for believing that we are not brains in vats")
N("ordinary fact about the external world", "ordinary facts about the external world")
N("process", "processes"); N("pragmatic reason"); N("belief")
N("brain in a vat", "brains in vats")
A("reliable")
PN("our perceptual beliefs about ordinary objects", plural=True)
PN("our experiences alone", plural=True)
PN("our belief that we are not brains in vats")
PN("inference to the best explanation")
V2(("know", "knew", "known")); V2("rest", "on"); V2("favour"); V2("rely", "on")
add("justify without favouring evidence", "V2",
    'v2 (mkV "justify") ("without" ++ "favouring" ++ "evidence")')
add("give practical rationality to", "V2",
    'v2 (irr "give" "gave" "given") ("practical" ++ "rationality" ++ "to")')
add("be justified in believing", "VS",
    '{s = \\\\a => be ! a ++ "justified" ++ "in" ++ "believing" ; '
    'inf = "be" ++ "justified" ++ "in" ++ "believing" ; '
    'ger = "being" ++ "justified" ++ "in" ++ "believing"}')
add("trust without evidence", "VS",
    '{s = \\\\a => fin (mkV "trust") ! a ++ "without" ++ "evidence" ; '
    'inf = "trust" ++ "without" ++ "evidence" ; '
    'ger = "trusting" ++ "without" ++ "evidence"}')

_JN = "we are justified in believing that we are not brains in vats"
_J = "justification for believing that we are not brains in vats that we have"
_XK = f"some {_J} rests on our perceptual beliefs about ordinary objects"
_XJ = f"some {_J} does not rest on our perceptual beliefs about ordinary objects"
_XE = "our experiences alone favour the statement that we are not brains in vats"
_XR = ("some reliable process can justify without favouring evidence our belief that we are "
       "not brains in vats")
_XT = ("some pragmatic reason gives practical rationality to trusting without evidence that we "
       "are not brains in vats")
_EE = ("no pragmatic reason gives epistemic rationality to some belief and no pragmatic reason "
       "gives practical rationality to some belief")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "JUSTIFIEDNOTBIV": _s(_JN),
    "TWOROUTES": f"If {_JN}, then either {_XK} or {_XJ}.",
    "NOTRANSMISSION": f"No {_J} rests on our perceptual beliefs about ordinary objects.",
    "THREESOURCES": f"If {_XJ}, then either {_XE} or {_XR} or {_XT}.",
    "UNDERDETERMINATION": "Our experiences alone do not favour the statement that we are not "
                          "brains in vats.",
    "BESTEXPLANATION": _s(_XE),
    "NOPROCESSALONE": "No process can justify without favouring evidence our belief that we "
                      "are not brains in vats.",
    "EVIDENCENOTRUST": f"If {_EE}, then no pragmatic reason gives practical rationality to "
                       "trusting without evidence that we are not brains in vats.",
    "KNOWNEEDSNOTBIV": f"If we know some ordinary fact about the external world, then {_JN}.",
    "ABDUCTIONNEEDSIBE": f"{_s(_XE)[:-1]} only if we are permitted to rely on inference to the "
                         "best explanation.",
    "ACCESSNOPROCESS": f"If {ACCESS}, then no process can justify without favouring evidence "
                       "our belief that we are not brains in vats.",
}

PACKS = ()

NOTES = {
    "JUSTIFIEDNOTBIV": "'be justified in believing' is one attitude verb (VS).",
    "TWOROUTES": "'Such justification rests on ... or it does not' becomes 'some justification "
                 "... that we have rests on ...' or 'some ... does not rest on ...'. The two "
                 "disjuncts are the atoms Xk and Xj. 'justified perceptual beliefs' (atom Xk) "
                 "becomes the name 'our perceptual beliefs about ordinary objects', as in the "
                 "claim text.",
    "NOTRANSMISSION": "The reason ('they are justified only if we already have it, so an "
                      "argument from them to it begs the question') is dropped: 'already' "
                      "(tense) and 'begs the question' have no form. The claim is the negated "
                      "existential.",
    "THREESOURCES": "Wave 2: three-way 'either ... or ... or' replaces the old nesting under "
                    "a vacuous 'we are such that'. 'comes "
                    "from our experiences alone' is read as the atom Xe 'our experiences alone "
                    "favour ...'; 'from a reliable process alone' as Xr 'some reliable process "
                    "can justify, without favouring evidence, ...'; 'from practical reasons' "
                    "as Xt. These are the sentences of UNDERDETERMINATION, NOPROCESSALONE and "
                    "EVIDENCENOTRUST.",
    "UNDERDETERMINATION": "'the hypothesis that' becomes 'the statement that' (the grammar's "
                          "that-clause term). 'our experiences alone' is one name. The reason "
                          "('they would be just the same if we were') is dropped: 'just the "
                          "same' is an equative across worlds.",
    "BESTEXPLANATION": "The reason ('the real world explains our experiences better than the "
                       "brain-in-vat hypothesis does') is dropped: a comparative between two "
                       "explanations of one thing ('explains X better than Y does') has no "
                       "form.",
    "NOPROCESSALONE": "'alone ... without evidence that favours it' becomes the verb 'justify "
                      "without favouring evidence' (a process alone justifies without "
                      "evidence). 'No process' is stronger than the atom's 'no reliable "
                      "process'; it entails it. The reason ('justification must be available "
                      "to reflection') is dropped.",
    "EVIDENCENOTRUST": "The antecedent is the wager cluster's EVIDENTIALISM sentence. 'make it "
                       "rational to trust' becomes 'gives practical rationality to trusting "
                       "without evidence ...' ('without evidence' from the atom Xt).",
    "KNOWNEEDSNOTBIV": "'ordinary facts' becomes 'some ordinary fact', as in the epistemology "
                       "cluster's KCLOSURE.",
    "ACCESSNOPROCESS": "Wave 2. The antecedent is the justification cluster's ACCESSJ "
                       "sentence (imported as ACCESS; see its NOTES for what 'depends only "
                       "on' loses). The consequent is the NOPROCESSALONE sentence (atom Xr): "
                       "'alone' is 'without favouring evidence'.",
    "ABDUCTIONNEEDSIBE": "'may rely' is the science cluster's IBE sentence (deontic "
                         "permission).",
}
