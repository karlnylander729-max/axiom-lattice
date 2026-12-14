"""Atlas English for the quantum cluster."""
from cnl.lexicon import N, A, V1, V2, PN, V1have, add

# "physical" is the base adjective; see NOTES["LEXICON"].
N("system"); N("property", "properties"); N("ontic state")
N("measurement"); N("measurement outcome"); N("hidden variable")
N("preferred frame of simultaneity", "preferred frames of simultaneity")
N("pair of separately prepared systems", "pairs of separately prepared systems")
N("probability", "probabilities")
N("genuine probability of what will happen", "genuine probabilities of what will happen")
N("agent")
PN("the wave function"); PN("quantum mechanics")
V1("change", "by the linear dynamics"); V1("collapse")
V1("happen", "by irreducible chance")
V1("reproduce", "the predictions of quantum mechanics")
V1have("a single determinate outcome"); V1have("independent physical states")
V2("describe"); V2("complete"); V2(("give", "gave", "given"))
V2("describe", "the information or degrees of belief of")
add("have", "V2", "v2 haveV []")

_WQ = ("every physical system is such that every property that that system has is such that "
       "if that property is physical, then the wave function describes that property")
_NOTWQ = ("some physical system is such that some property that that system has is such that "
          "both that property is physical and the wave function does not describe that "
          "property")
_LQ = "the wave function changes by the linear dynamics and the wave function does not collapse"
_NOTDQ = "no measurement has a single determinate outcome"
_WE = ("the wave function describes the information or degrees of belief of some agent and "
       "the wave function does not describe some ontic state")
_QD = "every pair of separately prepared systems has independent physical states"
_OS = "every physical system that quantum mechanics describes has some ontic state"
_BQ = ("every probability that quantum mechanics gives is a genuine probability of what will "
       "happen")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "COMPLETE": _s(_WQ),
    "LINEAR": _s(_LQ),
    "DETERMINATE": "Every measurement has a single determinate outcome.",
    "MEASUREMENTPROBLEM": f"If {_WQ} and {_LQ}, then {_NOTDQ}.",
    "INCOMPLETE": f"If {_NOTWQ}, then either some hidden variable completes the wave function "
                  "or the wave function does not describe some ontic state.",
    "FOLIATION": "If some hidden variable that reproduces the predictions of quantum mechanics "
                 "completes the wave function, then some preferred frame of simultaneity exists.",
    "NOFRAME": "No preferred frame of simultaneity exists.",
    "PSIONTIC": f"If {_WE} and {_QD}, then no physical system that quantum mechanics describes "
                "has some ontic state.",
    "PREPINDEP": _s(_QD),
    "REALSTATES": _s(_OS),
    "COLLAPSECHANCE": "If the wave function collapses, then some measurement outcome happens by "
                      "irreducible chance.",
    "PROBRULE": _s(_BQ),
    "BRANCHPROBABILITY": f"If {_NOTDQ}, then no probability that quantum mechanics gives is a "
                         "genuine probability of what will happen.",
}

HIDDEN = {
    "SOMEMEASUREMENT": "Some measurement exists.",
    "QMDESCRIBES": "Quantum mechanics describes some physical system.",
    "QMGIVES": "Quantum mechanics gives some probability.",
    "EMPIRICAL": "Every hidden variable that completes the wave function reproduces the "
                 "predictions of quantum mechanics.",
    "EPISTEMICONLY": "If the wave function does not describe some ontic state, then the wave "
                     "function describes the information or degrees of belief of some agent.",
}

NOTES = {
    "COMPLETE": "'The wave function of a system' is a relational noun, which Atlas English lacks. "
                "It becomes one name, 'the wave function' (the quantum state as one posit), and "
                "'of a system' moves into 'every physical system is such that'. The other "
                "claims say 'the wave function' too, so the reading is uniform.",
    "LEXICON": "'physical system' is the base adjective 'physical' on 'system' (other_minds). "
               "'physical property' is avoided as a phrase: mind and interlevel define it as a "
               "compound noun, and with 'property' a noun (persistence, properties, forms) it "
               "has two parses in the joint grammar. So COMPLETE says 'every property ... is "
               "such that if that property is physical'. 'physical state' becomes 'ontic state' "
               "(the PBR term): 'state' is already the political noun (politics), so 'physical "
               "state' would have two parses and two senses.",
    "LINEAR": "'always ... never' is read at the evaluation point (no tense operator): the "
              "'always' that ranges over every time is lost.",
    "MEASUREMENTPROBLEM": "The claim is the conditional; the reason (the device ends in a sum "
                          "of states, each showing a different outcome) is dropped. 'A "
                          "measurement has no single determinate outcome' is generic, read as "
                          "'no measurement has ...'. See SOMEMEASUREMENT.",
    "INCOMPLETE": "'Not complete' is the exact negation of COMPLETE. 'Further variables' are "
                  "hidden variables; the example (locations of particles) is dropped. 'It does "
                  "not describe a physical state at all' is 'does not describe some ontic "
                  "state' (negation over 'some': it describes none).",
    "FOLIATION": "'need' is read as a necessary condition: if such variables complete the wave "
                 "function, a preferred frame exists. 'cf. Bell (nonlocality)' is a source note.",
    "NOFRAME": "The reason (relativity treats all frames alike) is dropped.",
    "PSIONTIC": "'an agent's information or degrees of belief' is one opaque object phrase "
                "('describes the information or degrees of belief of'): disjunction inside a "
                "noun phrase is not in the grammar. 'independent physical states' of "
                "separately prepared systems is a property of the pair, also opaque. 'have no "
                "real physical states' is 'no physical system that quantum mechanics describes "
                "has some ontic state'.",
    "PREPINDEP": "The label '(preparation independence)' is dropped.",
    "REALSTATES": "'The systems' (generic) is read as every physical system that quantum "
                  "mechanics describes.",
    "COLLAPSECHANCE": "'The collapse picks its outcome by irreducible chance' becomes 'some "
                      "measurement outcome happens by irreducible chance', the sufficient_reason "
                      "CHANCE sentence, so that the shared atom Qr has one English form. The "
                      "link from this collapse to that outcome is lost.",
    "PROBRULE": "'for measurement outcomes' is dropped: V3 cannot take a relative clause "
                "('that quantum mechanics gives for ...'). 'genuine probability of what will "
                "happen' is one noun.",
    "BRANCHPROBABILITY": "The middle step 'every outcome happens' is dropped. 'measurements have "
                         "no single outcome' is the MEASUREMENTPROBLEM consequent word for "
                         "word.",
    "SOMEMEASUREMENT": "Hidden: MEASUREMENTPROBLEM says no measurement has a single outcome; "
                       "DETERMINATE says every one does. They clash only if some measurement "
                       "exists. Existential import, trivial but unstated.",
    "QMDESCRIBES": "Hidden: PSIONTIC's 'no system has a real state' and REALSTATES' 'every "
                   "system has one' clash only if quantum mechanics describes some system.",
    "QMGIVES": "Hidden: PROBRULE and BRANCHPROBABILITY clash only if quantum mechanics gives "
               "some probability.",
    "EMPIRICAL": "Hidden: INCOMPLETE says further variables complete the wave function; "
                 "FOLIATION is about variables that reproduce the predictions of quantum "
                 "mechanics. The atom layer (one atom Hq) assumes completing variables are "
                 "empirically adequate.",
    "EPISTEMICONLY": "Hidden, and a real gap: INCOMPLETE's second branch is only negative (the "
                     "wave function describes no ontic state); PSIONTIC's antecedent also "
                     "says what it describes (an agent's information or degrees of belief). The "
                     "atom layer (one atom We) merges them. A wave function that describes "
                     "neither, e.g. a law-like (nomological) wave function (Dürr, Goldstein & "
                     "Zanghì 1997), escapes the PBR theorem this way.",
}
