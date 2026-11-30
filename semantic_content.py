"""Semantic content cluster: how much does context fix what a sentence
says? Encodes minimalism, moderate contextualism and radical
contextualism, with the context-shifting argument, the instability
argument and the argument from communication.

Shares atom Cx (contextualism about 'knows') with contextualism: minimalism
denies that 'knows' is context-sensitive. Run: uv run semantic_content.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Mn", "Lk", "Ry", "Kh", "Cx")

AXIOMS = [
    Axiom("SEMANTICVIEWS", "Every sentence's semantic content is fixed by obvious indexicals "
          "alone, or by a limited set of context-sensitive expressions, or by context throughout.",
          "Mn ∨ Lk ∨ Ry", lambda w: w["Mn"] or w["Lk"] or w["Ry"],
          proof="lean/AuditLanguage.lean: LangContent.SEMANTICVIEWS"),
    Axiom("CONTEXTSHIFT", "Some sentences with no obvious indexical, such as 'the leaves are "
          "green', say something true in one context and false in another.", "Kh",
          lambda w: w["Kh"],
          sources="Travis 1997"),
    Axiom("SHIFTCONTENT", "If so, semantic content itself differs with context beyond the "
          "obvious indexicals.", "Kh → ¬Mn", lambda w: not w["Kh"] or not w["Mn"],
          sources="Travis 1997; Recanati 2004; denied by Cappelen & Lepore 2005",
          proof="lean/AuditLanguage.lean: LangContent.SHIFTCONTENT"),
    Axiom("INSTABILITY", "Every argument that some expression is context-sensitive works equally "
          "for every expression, so no limited set of context-sensitive expressions is stable.",
          "¬Lk", lambda w: not w["Lk"],
          sources="Cappelen & Lepore 2005"),
    Axiom("COMMUNICATION", "Speakers in very different contexts can say the same thing with the "
          "same sentence, which no radical contextualism allows.", "¬Ry",
          lambda w: not w["Ry"],
          sources="Cappelen & Lepore 2005"),
    Axiom("MINIMALKNOWS", "If minimalism is true, 'knows' is not an obvious indexical, so its "
          "content does not differ with the speaker's context.", "Mn → ¬Cx",
          lambda w: not w["Mn"] or not w["Cx"],
          sources="Cappelen & Lepore 2005"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SEMANTICVIEWS": "many sentences express no complete proposition (propositional radicals: "
                     "Bach 1994)",
    "CONTEXTSHIFT": "minimalism: the cases do not shift truth (Borg 2004)",
    "SHIFTCONTENT": "semantic content stays fixed: what is said differs with context, or only "
                    "the truth value does (speech-act pluralism: Cappelen & Lepore 2005; "
                    "nonindexical contextualism: MacFarlane 2009)",
    "INSTABILITY": "moderate contextualism: the arguments work only for some expressions "
                   "(Stanley 2000; King & Stanley 2005)",
    "COMMUNICATION": "radical contextualism: communication needs only similar content (Travis "
                     "1997; Recanati 2004; Searle 1978)",
    "MINIMALKNOWS": "minimalism with a context-sensitive 'knows'",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
