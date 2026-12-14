"""Atlas English for the practical_reason cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, V3, add

add("desire noun", "N", 'noun (mkN "desire")')
N("agent"); N("reason for acting", "reasons for acting"); N("procedure"); N("rule")
N("theory of right acts", "theories of right acts")
A("moral"); A("unwise"); A("true"); A("virtuous")
AP("constitutive of acting")
PN("practical reason"); PN("practical wisdom"); PN("what practical wisdom sees")
PN("the principles of practical reason", plural=True)
V2("depend", "on"); V2("serve"); V2(("give", "gave", "given")); V2("follow"); V2("guide")
V3("guide", "to"); V1("act")
add("have a reason for", "V2", 'v2 haveV "a reason for"')
add("be bound by", "V2", 'v2be "bound by"')


_HM = ("every agent is such that every reason for acting that that agent has depends on some "
       "desire that that agent has")
_AM = "some agent has no desire that being moral serves"
_KV = "every agent has a reason for being moral"
_NOKV = "not every agent has a reason for being moral"
_KU = "the principles of practical reason are constitutive of acting"
_QP = ("practical reason gives some procedure that is such that every agent can follow that "
       "procedure")
_WI = "practical reason is practical wisdom"
_AG = ("every agent that is not virtuous is such that every true theory of right acts can guide "
       "that agent")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "INSTRUMENTALISM": _s(_HM),
    "AMORALIST": _s(_AM),
    "NOCATEGORICAL": f"If {_HM} and {_AM}, then {_NOKV}.",
    "CONSTITUTIVISM": f"In virtue of the fact that {_KU}, every agent that acts is bound by the "
                      "principles of practical reason.",
    "CONSTITUTIVECATEGORICAL": f"If {_KU}, then {_KV}.",
    "SHMAGENCY": f"If {_KU}, then {_NOKV}.",
    "KANTGUIDE": f"If {_KU}, then {_QP}.",
    "PRACTICALWISDOM": _s(_WI),
    "WISDOMCATEGORICAL": f"If {_WI}, then {_KV}.",
    "UNCODIFIABLE": f"If {_WI}, then every unwise agent is such that no rule can guide that agent "
                    "to what practical wisdom sees.",
    "PROCEDURENEEDED": _s(_QP),
    "GUIDINGTHEORY": f"If {_AG}, then {_QP}.",
}

HIDDEN = {
    "PROCEDUREISRULE": f"If {_QP}, then some unwise agent is such that some rule can guide that "
                       "agent to what practical wisdom sees.",
}

NOTES = {
    "INSTRUMENTALISM": "'of the agent' is made explicit: every agent, every reason for acting "
                       "that agent has, some desire that agent has. 'desire' as a noun has the "
                       "slug desire_noun (the verb 'desire' owns 'desire').",
    "AMORALIST": "'some agents' becomes 'some agent'. 'that being moral would serve' becomes "
                 "'that being moral serves': the counterfactual 'would' is lost.",
    "KV": "'everyone has a reason to be moral, no matter what they desire' becomes 'every agent "
          "has a reason for being moral'. 'no matter what they desire' is carried by the "
          "universal; it is not stated separately.",
    "NOCATEGORICAL": "Antecedents are the INSTRUMENTALISM and AMORALIST sentences. The "
                     "consequent does not follow in FOL: it needs a premise that a reason for "
                     "being moral would depend on a desire that being moral serves.",
    "CONSTITUTIVISM": "'get their authority from being constitutive of acting: anyone who acts "
                      "at all is bound by them' becomes 'in virtue of the fact that they are "
                      "constitutive of acting, every agent that acts is bound by them'. The "
                      "sentence entails KANTGUIDE's antecedent (atom Ku). 'at all' is dropped.",
    "CONSTITUTIVECATEGORICAL": "'If so' is the Ku sentence. The reason 'since the moral law is "
                               "among those principles' is dropped.",
    "SHMAGENCY": "'Being constitutive of acting gives no reason to be moral' is read as the atom "
                 "layer reads it: if the principles are constitutive of acting, not every agent "
                 "has a reason for being moral. Literally the claim denies only that "
                 "constitutivity supplies the reason; that reading needs a predicate of "
                 "grounds of reasons. Wave 2 review: the literal reading is now writable "
                 "('it is not the case that in virtue of the fact that the principles ... "
                 "are constitutive of acting, every agent has a reason for being moral'). It "
                 "is kept out on purpose: it is consistent with CONSTITUTIVECATEGORICAL (a "
                 "plain conditional) and with PRACTICALWISDOM + WISDOMCATEGORICAL (wisdom, "
                 "not constitutivity, would ground the reason), so two atom conflicts would "
                 "be lost. The atom layer uses the stronger reading Ku -> not Kv; this is a "
                 "conflation of the two readings, recorded here. The reason 'one can ask "
                 "why one should act at all' is dropped (embedded question).",
    "KANTGUIDE": "'they form a procedure that any agent, wise or not, can follow' becomes the "
                 "PROCEDURENEEDED sentence (atom Qp): practical reason gives that procedure. "
                 "'wise or not' is carried by 'every agent'.",
    "PRACTICALWISDOM": "An identity of two names. The gloss 'the virtuous person's ability to "
                       "see what a good human life calls for in each situation' is dropped.",
    "UNCODIFIABLE": "'If so' is the PRACTICALWISDOM sentence. 'no rules can guide the unwise "
                    "to what practical wisdom sees' becomes 'every unwise agent is such that no "
                    "rule can guide that agent to what practical wisdom sees' ('what practical "
                    "wisdom sees' is a name). See PROCEDUREISRULE.",
    "PROCEDUREISRULE": "Hidden: the atom layer writes UNCODIFIABLE as ¬Qp. The claim is about "
                       "rules reaching what wisdom sees; Qp is about a procedure every agent can "
                       "follow. The bridge: if such a procedure exists, some rule can guide some "
                       "unwise agent to what wisdom sees. It also assumes that an unwise agent "
                       "exists and that following the procedure reaches what wisdom sees.",
    "PROCEDURENEEDED": "The reason 'otherwise it could not guide those who most need guidance' "
                       "is dropped.",
    "GUIDINGTHEORY": "The antecedent is the virtue GUIDANCE sentence (atom Ag) verbatim: 'a "
                     "true theory of right acts can guide the choices of agents who are not "
                     "virtuous'.",
}
