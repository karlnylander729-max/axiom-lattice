"""Philosophy of language cluster: semantic externalism and self-knowledge.

Shares NOBIV (atom X) with epistemology, via Putnam's brains-in-vats
argument. McKinsey's paradox: APRIORIWATER is exactly what lean/Apriori.lean
`mckinsey` proves (a priori known conditional + privileged access → a priori
knowledge that water exists). The step from a priori externalism to the a
priori conditional (WATERCONDITIONAL) is a separate premise, which the Dry
Earth reply denies. Transmission failure (Wright, Davies) is not a separate
premise: closure is built into the relational model, so denying
transmission means dropping APRIORIWATER and its semantics. Run: uv run language.py
"""
import epistemology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOBIV = next(a for a in epistemology.AXIOMS if a.id == "NOBIV")

ATOMS = atoms("Ex", "Pa", "Aw", "Ea", "Wt", "X")

AXIOMS = [
    Axiom("EXTERNALISM", "Thought content depends on the environment.",
          "Ex", lambda w: w["Ex"],
          sources="Putnam 1975; Burge 1979"),
    Axiom("PRIVACCESS", "We know our own thought contents a priori.", "Pa",
          lambda w: w["Pa"]),
    Axiom("EXAPRIORI", "If externalism is true, it is knowable a priori.", "Ex → Ea",
          lambda w: not w["Ex"] or w["Ea"],
          proof="lean/AuditLanguage.lean: LangRef.EXAPRIORI"),
    Axiom("WATERCONDITIONAL", "If externalism is knowable a priori, so is the conditional that "
          "if we have thoughts about water, water exists.", "Ea → Wt",
          lambda w: not w["Ea"] or w["Wt"],
          sources="denied by the Dry Earth reply: Boghossian 1997; McLaughlin & Tye 1998; Brown 2004",
          proof="lean/AuditLanguage.lean: LangRef.WATERCONDITIONAL"),
    Axiom("APRIORIWATER", "A priori knowledge of the water conditional + a priori access give a "
          "priori knowledge that water exists (a priori warrant transmits across a priori known "
          "entailment).", "Wt ∧ Pa → Aw",
          lambda w: not (w["Wt"] and w["Pa"]) or w["Aw"],
          proof="lean/Apriori.lean: mckinsey (closure is built into the relational "
                "semantics; fails if the conditional is merely true: "
                "mckinsey_needs_apriori_externalism)"),
    Axiom("NOAPWATER", "We cannot know a priori that water exists.", "¬Aw",
          lambda w: not w["Aw"]),
    Axiom("SEMANTICNOBIV", "Externalism + a priori access let us know we are not brains in vats.",
          "Ex ∧ Pa → X", lambda w: not (w["Ex"] and w["Pa"]) or w["X"],
          proof="lean/AuditLanguage.lean: LangRef.SEMANTICNOBIV"),
    NOBIV,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "EXTERNALISM": "internalism about content (McKinsey 1991: against strong anti-individualism)",
    "PRIVACCESS": "no a priori self-knowledge",
    "EXAPRIORI": "externalism is known only empirically",
    "WATERCONDITIONAL": "a priori externalism gives no a priori water conditional "
                        "(Dry Earth: Boghossian 1997; McLaughlin & Tye 1998; Brown 2004)",
    "APRIORIWATER": "a priori warrant does not transmit "
                    "(the relational semantics with closure fails; Wright, Davies)",
    "NOAPWATER": "a priori knowledge of the world (bite the bullet)",
    "SEMANTICNOBIV": "the semantic argument against skepticism fails (Brueckner)",
    "NOBIV": "we know we are not brains in vats (Putnam)",
}.items()}
NAME = namer(LABELS)
# Named views: transmission failure blocks both a priori arguments; the Dry Earth reply
# keeps self-knowledge and externalism and blocks the water conditional.
CORES = {frozenset(k): v for k, v in [
    ({"PRIVACCESS"}, "externalism without a priori self-knowledge"),
    ({"APRIORIWATER", "SEMANTICNOBIV"}, "transmission failure (Wright 2000; Davies 2003)"),
    ({"SEMANTICNOBIV", "WATERCONDITIONAL"},
     "compatibilism about self-knowledge: the Dry Earth reply, no a priori water conditional "
     "(McLaughlin & Tye 1998; Brown 2004)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
