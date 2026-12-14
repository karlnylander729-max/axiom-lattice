"""Atlas English for the law cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V1have, V2, VS, add

N("fact"); N("rule"); N("judge"); N("fellow judge"); A("moral"); N("principle"); N("legal system")
A("social"); A("accepted"); A("unjust"); A("legally valid")
AP("binding by its moral weight and not by its social source")
PN("the content of the law")
V2("depend", "at bottom on"); V2("fix")
V2("disagree", "about the grounds of law with")
V2("agree", "on all the relevant social facts with")
add("be legally bound in hard cases by", "V2", 'v2be "legally bound in hard cases by"')
V1have("legitimate authority")
VS("say")

_LW = "the content of the law depends at bottom on only social facts"
_NOTLW = "the content of the law depends at bottom on some thing that is not a social fact"
_NOFIX = "no accepted social rule fixes the content of the law"
_MP = "some moral principle that is binding by its moral weight and not by its social source"
_PL = f"every judge is legally bound in hard cases by {_MP}"
_TJ = ("some judge disagrees about the grounds of law with some fellow judge that agrees on all the "
       "relevant social facts with that judge")
_LC = "every legal system says that that legal system has legitimate authority"


def cap(s):
    return s[0].upper() + s[1:] + "."


CLAIMS = {
    "POSITIVISM": cap(_LW),
    "PRINCIPLES": cap(_PL),
    "PRINCIPLESNOTSOCIAL": f"If {_PL}, then {_NOFIX}.",
    "RADBRUCH": cap(_NOTLW),
    "LEXINIUSTA": f"No unjust rule is a legally valid law and {_NOTLW}.",
    "UNJUSTLAWS": "Some legally valid law is unjust.",
    "THEORYDISAGREE": cap(_TJ),
    "DISAGREENOTSOCIAL": f"If {_TJ}, then {_NOFIX}.",
    "LAWAUTHORITY": cap(_LC),
    "AUTHORITYSOURCES": f"If {_LC}, then no judge is legally bound in hard cases by {_MP}.",
}

ARGUMENTS = {
    "LEXINIUSTA": ["No unjust rule is a legally valid law.", "so, " + _NOTLW + "."],
}

HIDDEN = {
    "RULEOFRECOGNITION": f"If {_LW}, then some accepted social rule fixes the content of the "
                         "law.",
    "LAWSARERULES": "Every legally valid law is a rule.",
    "SOMEJUDGE": "Some judge exists.",
}

NOTES = {
    "POSITIVISM": "'What the law is' becomes the name 'the content of the law'. 'depends at "
                  "bottom on' is one predicate (grounding, not mere dependence). 'social facts "
                  "alone' becomes 'only social facts'. The colon gloss (moral value matters "
                  "only where an accepted social rule makes it matter) and the label are "
                  "dropped; see RULEOFRECOGNITION.",
    "RULEOFRECOGNITION": "Hidden: PRINCIPLESNOTSOCIAL and DISAGREENOTSOCIAL deny that an "
                         "accepted social rule fixes the content of the law; POSITIVISM says "
                         "the content depends at bottom on social facts only. They clash only "
                         "if positivism brings an accepted social rule that fixes the content "
                         "(Hart's rule of recognition). POSITIVISM's own gloss suggests this "
                         "but does not assert it. Without the bridge, a positivist who grounds "
                         "law in social facts without one fixing rule escapes both Dworkin "
                         "arguments.",
    "PRINCIPLES": "'judges' read as 'every judge'; 'in hard cases' is folded into the verb "
                  "'is legally bound in hard cases by'. 'whose force comes from their moral "
                  "weight, not from their social source' is one predicate of the principle "
                  "(the grammar has no 'whose'). The example (no one may profit from his own "
                  "wrong) is dropped.",
    "PRINCIPLESNOTSOCIAL": "'If so' resolved to PRINCIPLES. 'what the law is' as in POSITIVISM.",
    "RADBRUCH": "The colon gloss (moral value can matter even where no accepted social rule "
                "makes it matter) is dropped; the main clause is the exact negation of "
                "POSITIVISM.",
    "LEXINIUSTA": "The claim asserts both lex iniusta and its 'so' conclusion (atom formula "
                  "¬Lw ∧ ¬Uj). 'whether a rule is law depends on its moral value' is written as "
                  "RADBRUCH's sentence (the content depends at bottom on something non-social). "
                  "ARGUMENTS shows the step is open: an inclusive positivist can hold that no "
                  "unjust rule is law because an accepted social rule makes justice a test. The "
                  "label and sources are dropped.",
    "LAWSARERULES": "Hidden: LEXINIUSTA speaks of unjust rules, UNJUSTLAWS of valid laws. The "
                    "clash needs every valid law to be a rule.",
    "UNJUSTLAWS": "'Some valid laws' becomes 'some legally valid law': 'legally valid' is "
                  "legal validity, not the logical 'valid' already in the lexicon ('valid "
                  "law' would also parse two ways).",
    "THEORYDISAGREE": "'what makes a statement of law true' becomes the opaque 'the grounds of "
                      "law' (Dworkin's term; the grammar has no embedded wh-question). "
                      "'sometimes' becomes 'some judge ... some fellow judge'. The second judge is "
                      "a 'fellow judge' (a separate noun) so that 'that judge' refers to the "
                      "first; with 'some judge' twice, 'that judge' binds to the nearer one. 'while agreeing on all "
                      "the relevant social facts' is a relative clause on the second judge; "
                      "'all the relevant social facts' stays inside the predicate. The label "
                      "is dropped.",
    "DISAGREENOTSOCIAL": "'If so' resolved to THEORYDISAGREE. The reason (such a rule would "
                         "end the disagreement) is dropped: it needs a counterfactual about "
                         "a hypothetical rule.",
    "LAWAUTHORITY": "'says of itself that it has' becomes 'says that that legal system has' "
                    "(de re about the system). 'legitimate authority' is the politics sense.",
    "AUTHORITYSOURCES": "The claim is the conditional from LAWAUTHORITY to the denial of "
                        "PRINCIPLES. The middle steps (it must be able to have authority; so "
                        "its laws must be identifiable without moral reasoning) and the label "
                        "are dropped. 'judges are not legally bound by principles' becomes "
                        "'no judge is legally bound ... by some moral principle ...'.",
    "SOMEJUDGE": "Hidden: PRINCIPLES binds every judge and AUTHORITYSOURCES binds no judge; "
                 "they clash only if some judge exists.",
    "NEW": "NEW conflict [AUTHORITYSOURCES, LAWAUTHORITY, PRINCIPLES, THEORYDISAGREE]: "
           "real but trivial. THEORYDISAGREE says some judge disagrees, so it supplies the "
           "judge that SOMEJUDGE supplies otherwise. It is the atom conflict "
           "[AUTHORITYSOURCES, LAWAUTHORITY, PRINCIPLES] with a different source of "
           "existence.",
}
