"""Reference cluster: Kripke against descriptivism.

Shares EXTERNALISM (atom Ex) with language: the causal theory of reference
supports externalism about content. Run: uv run reference.py
"""
import language
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

EXTERNALISM = next(a for a in language.AXIOMS if a.id == "EXTERNALISM")

ATOMS = atoms("Ds", "Md", "Ct", "Ex", "Mi", "Fp")

AXIOMS = [
    Axiom("DESCRIPT", "A name means the same as a description its speakers "
          "associate with it.", "Ds",
          lambda w: w["Ds"]),
    Axiom("MODALARG", "If 'Aristotle' meant 'the teacher of Alexander', Aristotle could not "
                      "have failed to teach Alexander.", "Ds → ¬Md",
          lambda w: not w["Ds"] or not w["Md"],
          sources="Kripke 1980",
          proof="lean/AuditLanguage.lean: LangRef.MODALARG"),
    Axiom("MODALINTUIT", "Aristotle might not have taught Alexander.", "Md",
          lambda w: w["Md"]),
    Axiom("CAUSALREF", "If not by descriptions, names refer by causal-historical chains.",
          "¬Ds → Ct", lambda w: w["Ds"] or w["Ct"],
          proof="lean/AuditLanguage.lean: LangRef.CAUSALREF"),
    Axiom("CAUSALEXT", "Causal reference makes content depend on the environment.",
          "Ct → Ex", lambda w: not w["Ct"] or w["Ex"],
          proof="lean/AuditLanguage.lean: LangRef.CAUSALEXT"),
    EXTERNALISM,
    Axiom("CAUSALMEANING", "If reference is causal, a name's meaning is just its referent.",
          "Ct → Mi", lambda w: not w["Ct"] or w["Mi"],
          proof="lean/AuditLanguage.lean: LangRef.CAUSALMEANING"),
    Axiom("INFORMATIVE", "'Hesperus is Phosphorus' is informative; 'Hesperus is Hesperus' is "
          "not.", "Fp", lambda w: w["Fp"]),
    Axiom("MEANINGNOINFO", "If meaning is just the referent, the two sentences cannot differ in "
                   "informativeness (the puzzle of informative identity).", "Mi → ¬Fp",
          lambda w: not w["Mi"] or not w["Fp"],
          sources="Frege 1892",
          proof="lean/AuditLanguage.lean: LangRef.MEANINGNOINFO"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "DESCRIPT": "anti-descriptivism (Kripke 1980)",
    "MODALARG": "rigidified or two-dimensional descriptivism (Plantinga 1978; Jackson 1998; Chalmers 1996)",
    "MODALINTUIT": "Aristotle necessarily taught Alexander",
    "CAUSALREF": "neither descriptions nor causal chains",
    "CAUSALMEANING": "causal reference with a sense beyond the referent (Evans, McDowell)",
    "INFORMATIVE": "the identity is not really informative",
    "MEANINGNOINFO": "the difference is pragmatic: guises (Salmon, Soames)",
}.items()}
NAME = namer(LABELS)
# Named views: anti-descriptivist positions with a recognised name.
CORES = {frozenset(k): v for k, v in [
    ({"DESCRIPT", "MEANINGNOINFO"}, "direct reference theory (Kaplan 1989; Salmon 1986; "
                                    "Soames 2002)"),
    ({"DESCRIPT", "CAUSALMEANING"}, "object-dependent senses (Evans 1982; McDowell 1977)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
