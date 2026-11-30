"""Meaning as use cluster: the rule-following paradox. Encodes the
sceptical argument that no fact fixes what a speaker means (dispositions
fail normativity, inner states face the regress of interpretations, basic
meaning facts face finitude), the community view and its private-language
consequence, and the sceptical solution.

Shares CONTENTDETERMINATE (atom Dy) with intentionality.
Run: uv run rules.py
"""
import intentionality
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

CONTENTDETERMINATE = next(a for a in intentionality.AXIOMS if a.id == "CONTENTDETERMINATE")

ATOMS = atoms("Dy", "Du", "Is", "Ma", "Mp", "Nm", "Iz", "Fz")

AXIOMS = [
    CONTENTDETERMINATE,
    Axiom("MEANINGFIXED", "If meaning is determinate, something fixes what a speaker means: "
          "dispositions to use the word, an inner state, agreement with a community, or a basic "
          "fact about the speaker.", "Dy → Du ∨ Is ∨ Ma ∨ Mp",
          lambda w: not w["Dy"] or w["Du"] or w["Is"] or w["Ma"] or w["Mp"],
          sources="Kripke 1982",
          proof="lean/AuditLanguage.lean: LangRule.MEANINGFIXED"),
    Axiom("NORMATIVITY", "Meaning is normative: what a word means fixes how it ought to be "
          "applied, not how it will be applied.", "Nm", lambda w: w["Nm"],
          sources="Kripke 1982; denied by Hattiangadi 2007"),
    Axiom("NORMDISPOSITION", "If so, dispositions cannot fix meaning: they say only how a speaker "
          "will apply a word, errors included.", "Nm → ¬Du",
          lambda w: not w["Nm"] or not w["Du"],
          sources="Kripke 1982",
          proof="lean/AuditLanguage.lean: LangRule.NORMDISPOSITION"),
    Axiom("INTERPRETREGRESS", "No inner state by itself fixes meaning: any image or feeling can "
          "be interpreted to fit any use, and the interpretation needs fixing in turn.", "¬Is",
          lambda w: not w["Is"],
          sources="Wittgenstein 1953 (§§ 139-201); Kripke 1982"),
    Axiom("ISOLATEDRULES", "A person who lived alone from birth could follow rules and mean "
          "things by signs.", "Iz", lambda w: w["Iz"],
          sources="Blackburn 1984; Baker & Hacker 1984"),
    Axiom("COMMUNITYISOLATED", "If agreement with a community fixes meaning, someone who never had "
          "a community means nothing.", "Ma → ¬Iz", lambda w: not w["Ma"] or not w["Iz"],
          sources="Malcolm 1986; denied by Kripke 1982, p. 110",
          proof="lean/AuditLanguage.lean: LangRule.COMMUNITYISOLATED"),
    Axiom("FINITESTATE", "No state of a finite mind could by itself fix how a word applies to "
          "infinitely many new cases.", "Fz", lambda w: w["Fz"],
          sources="Kripke 1982"),
    Axiom("PRIMITIVEFINITE", "If meaning is a basic state of the speaker, a finite mind's state "
          "fixes infinitely many applications.", "Mp → ¬Fz",
          lambda w: not w["Mp"] or not w["Fz"],
          proof="lean/AuditLanguage.lean: LangRule.PRIMITIVEFINITE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CONTENTDETERMINATE": "the sceptical solution: no fact fixes meaning, but a community licenses "
                          "meaning talk by conditions of assertion (Kripke 1982)",
    "MEANINGFIXED": "nothing needs to fix meaning, or something else does, such as the "
                    "naturalness of properties (quietism: McDowell 1984; reference magnetism: "
                    "Lewis 1983)",
    # Hattiangadi 2007 denies normativity (NORMATIVITY's source) but endorses no account of what
    # fixes meaning, so she is not a holder of this view.
    "NORMATIVITY": "use theory: meaning is not normative, so use dispositions fix it (Horwich "
                   "1998)",
    "NORMDISPOSITION": "dispositions under ideal conditions meet normativity",
    "INTERPRETREGRESS": "an inner state, such as an image, fixes meaning",
    "ISOLATEDRULES": "community view: no one isolated from birth follows rules",
    "COMMUNITYISOLATED": "community view with a merely possible community",
    "FINITESTATE": "primitivism: a finite mind can be in a basic meaning state that covers "
                   "infinitely many cases (McGinn 1984; Boghossian 1989)",
    "PRIMITIVEFINITE": "a basic meaning state that does not fix infinitely many applications",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
