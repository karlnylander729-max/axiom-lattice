"""Atlas English for the freewill cluster."""
from cnl.lexicon import N, A, AP, PN, V2, V1have, V1modal, add

# "act" is already a verb (V1 "act"); the noun gets its own slug, same surface.
add("act noun", "N", 'noun (mkN "act")')
N("outcome"); N("mechanism")
A("available"); A("undetermined"); A("irreducibly agent-caused")
A("reasons-responsive"); A("moderately reasons-responsive")
AP("a matter of luck")
V1modal("could", "could not", "have done otherwise")
V1have("ultimacy"); V1have("a different past")
V2(("lead", "led", "led"), "to"); V2("violate"); V2("perform"); V2("control")
V2("guarantee"); V2("own"); V2("issue", "from")
add("be morally responsible for", "V2", 'v2be "morally responsible for"')
PN("our laws", plural=True)

_KEEPPAST = "no available act leads to some world that has a different past"
_KEEPLAWS = "no available act leads to some world that violates our laws"
_GUARANTEE = ("it is necessary that every agent that controls some outcome performs some act "
              "that guarantees that outcome")

CLAIMS = {
    "LEEWAY": "We could have done otherwise.",
    "SOURCE": "We have source freedom.",
    "RESP": "We are morally responsible for some act.",
    "PAP": "It is necessary that every agent that is morally responsible for some act "
           "could have done otherwise.",
    "NEEDSRC": "It is necessary that every agent that is morally responsible for some act "
               "has source freedom.",
    "KEEPPAST": _KEEPPAST[0].upper() + _KEEPPAST[1:] + ".",
    "KEEPLAWS": _KEEPLAWS[0].upper() + _KEEPLAWS[1:] + ".",
    "CONSEQ": f"If determinism is true and {_KEEPPAST} and {_KEEPLAWS}, "
              "then we could not have done otherwise.",
    "NOULTIMACY": f"If determinism is true and {_KEEPPAST} and {_KEEPLAWS}, "
                  "then we do not have ultimacy.",
    "SOURCEULT": "It is necessary that every agent that has source freedom has ultimacy.",
    "REASONSRESP": "Every act that we perform issues from some reasons-responsive mechanism.",
    "SOURCERR": "It is necessary that every agent that is such that every act that that agent "
                "performs issues from some moderately reasons-responsive mechanism that that "
                "agent owns has source freedom.",
    "LUCK": f"If {_GUARANTEE}, then every undetermined act that is not irreducibly "
            "agent-caused is a matter of luck.",
    "GUARANTEE": _GUARANTEE[0].upper() + _GUARANTEE[1:] + ".",
    "NATURAL": "No thing is irreducibly agent-caused.",
    "DETERM": "Determinism is true.",
}

HIDDEN = {
    "WEAREAGENTS": "We are agents.",
    "OWNEDMECHANISM": "Every reasons-responsive mechanism that some act that we perform issues "
                      "from is such that both that mechanism is moderately reasons-responsive "
                      "and we own that mechanism.",
    "INDETERMINISMREACHESUS": "If determinism is false, then every act that we perform is "
                              "undetermined.",
    "LUCKNOSOURCE": "If every act that we perform is a matter of luck, then we do not have "
                    "source freedom.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): PAP, NEEDSRC, SOURCEULT, SOURCERR and GUARANTEE "
             "say 'needs' or 'suffices', read as necessity. Without T they say nothing about "
             "the actual world, and no conflict that uses them holds.",
    "WEAREAGENTS": "Hidden: the general principles (PAP, NEEDSRC, SOURCEULT, SOURCERR) are "
                   "about every agent; LEEWAY, SOURCE, RESP and CONSEQ are about us. The atom "
                   "layer applies the principles to us without saying that we are agents.",
    "RESP": "'some acts' (plural) becomes 'some act': only existence matters. 'act' as a noun "
            "has the slug act_noun because the verb 'act' already owns the slug 'act'.",
    "LEEWAY": "'could have done otherwise' is one lexical predicate of the agent. It is not "
              "relative to a given act, so PAP loses 'otherwise than that act'.",
    "KEEPPAST": "'a world with a different past' becomes 'some world that has a different "
                "past' ('different' is relative to the actual past, inside the predicate).",
    "KEEPLAWS": "'a world where our laws fail' becomes 'some world that violates our laws'.",
    "CONSEQ": "The parenthetical label 'Consequence Argument' is dropped. 'both keep premises' "
              "is spelled out as the KEEPPAST and KEEPLAWS sentences. The derivation from "
              "worlds and acts (lean/NoChoice.lean) is not reproduced: leeway, ultimacy and "
              "determinism stay primitive predicates here.",
    "REASONSRESP": "'Our acts' read as 'every act that we perform'; 'mechanisms' as 'some "
                   "mechanism' per act.",
    "SOURCERR": "The parenthetical condition 'ownership of the mechanism assumed' is kept as "
                "'that that agent owns'. 'Moderate' is kept. So REASONSRESP (plain "
                "'reasons-responsive', no ownership) does not reach SOURCERR.",
    "OWNEDMECHANISM": "Hidden: the atom layer uses one atom Rr for 'reasons-responsive' "
                      "(REASONSRESP) and 'moderately reasons-responsive, ownership assumed' "
                      "(SOURCERR). The chain REASONSRESP -> SOURCE needs this bridge: the mechanisms "
                      "our acts issue from are moderately reasons-responsive and ours. It is "
                      "exactly the condition the manipulation argument (Pereboom) denies.",
    "LUCK": "'control means guaranteeing' is read as the GUARANTEE sentence ('needs'), as the "
            "atom layer does (one atom Cg). 'undetermined acts without agent causation' becomes "
            "'every undetermined act that is not irreducibly agent-caused'; 'are luck' becomes "
            "'is a matter of luck'. The label 'Mind Argument' is dropped. The consequent is "
            "about luck, not source freedom: see INDETERMINISMREACHESUS and LUCKNOSOURCE.",
    "INDETERMINISMREACHESUS": "Hidden: the atom ¬D in LUCK reads 'determinism is false' as "
                              "'our acts are undetermined'. Indeterminism somewhere does not "
                              "entail that every act of ours is undetermined (lean proof: "
                              "'given ¬D ∧ ¬G means every action can go either way').",
    "LUCKNOSOURCE": "Hidden: LUCK concludes 'a matter of luck'; the atom layer writes ¬S. The "
                    "step from luck to no source freedom is unstated.",
    "GUARANTEE": "'an act that guarantees it' read as an act the agent performs.",
    "NATURAL": "'No irreducible agent causation exists' becomes 'no thing is irreducibly "
               "agent-caused' (agent causation as a property of what is caused).",
}
