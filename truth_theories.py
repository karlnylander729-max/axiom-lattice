"""Theories of truth cluster: correspondence, deflationism and the
epistemic theory. Encodes negative truths against correspondence, the
argument from truth-conditional meaning against deflationism, and the
knowability paradox against epistemic theories.

Shares atom Ts (transparent truth) with truth: deflationism needs the
T-schema, which the liar paradox puts under pressure.
Run: uv run truth_theories.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Co", "Dh", "Eh", "Nf", "Tc", "Kb", "Uz", "Ts")

AXIOMS = [
    Axiom("TRUTHTHEORIES", "Truth is correspondence to fact, or nothing more than the "
          "T-schema, or ideal acceptance.", "Co ∨ Dh ∨ Eh",
          lambda w: w["Co"] or w["Dh"] or w["Eh"],
          proof="lean/AuditLanguage.lean: LangTruth.TRUTHTHEORIES"),
    Axiom("CORRESPONDNEGATIVE", "If truth is correspondence, a negative truth such as 'there are "
          "no unicorns' corresponds to a negative fact.", "Co → Nf",
          lambda w: not w["Co"] or w["Nf"],
          sources="Russell 1918",
          proof="lean/AuditLanguage.lean: LangTruth.CORRESPONDNEGATIVE"),
    Axiom("NONEGATIVEFACTS", "Negative facts do not exist.", "¬Nf", lambda w: not w["Nf"],
          sources="Molnar 2000"),
    Axiom("DEFLATIONTRANSPARENT", "If deflationism is true, truth is transparent: 'S is true' and "
          "S can always replace each other.", "Dh → Ts", lambda w: not w["Dh"] or w["Ts"],
          sources="Field 1994",
          proof="lean/AuditLanguage.lean: LangTruth.DEFLATIONTRANSPARENT"),
    Axiom("TRUTHCONDITIONS", "The meaning of a sentence is given by the conditions under which it "
          "is true.", "Tc", lambda w: w["Tc"],
          sources="Davidson 1967"),
    Axiom("DEFLATIONMEANING", "If deflationism is true, truth conditions cannot explain meaning: "
          "the T-schema already takes the meaning of S for granted.", "Dh → ¬Tc",
          lambda w: not w["Dh"] or not w["Tc"],
          sources="Dummett 1959",
          proof="lean/AuditLanguage.lean: LangTruth.DEFLATIONMEANING"),
    Axiom("EPISTEMICKNOWABLE", "If truth is what ideal inquiry would accept, every truth is "
          "knowable.", "Eh → Kb", lambda w: not w["Eh"] or w["Kb"],
          proof="lean/AuditLanguage.lean: LangTruth.EPISTEMICKNOWABLE"),
    Axiom("KNOWABILITY", "If every truth is knowable, every truth is known: otherwise 'p, and no "
          "finite knower knows p' would be a knowable truth, which it cannot be.", "Kb → ¬Uz",
          lambda w: not w["Kb"] or not w["Uz"],
          sources="Fitch 1963",
          proof="lean/Logic.lean: Fitch.KNOWABILITY"),
    Axiom("UNKNOWNTRUTHS", "Some truths are never known by any human or other finite "
          "knower.", "Uz", lambda w: w["Uz"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "TRUTHTHEORIES": "truth is basic or plural (primitivism: Frege 1918; pluralism: Lynch 2009)",
    "CORRESPONDNEGATIVE": "correspondence: negative truths need no negative facts (totality "
                          "facts: Armstrong 2004)",
    "NONEGATIVEFACTS": "correspondence with negative facts (Russell 1918)",
    "TRUTHCONDITIONS": "deflationism: meaning is use, not truth conditions (Horwich 1998)",
    "DEFLATIONMEANING": "deflationism that keeps truth-conditional meaning",
    "EPISTEMICKNOWABLE": "epistemic: knowability holds only for some truths (Tennant 1997; "
                         "Dummett 2001)",
    "KNOWABILITY": "Fitch's proof fails",
    "UNKNOWNTRUTHS": "epistemic: every truth is in fact known by some finite knower",
    "DEFLATIONTRANSPARENT": "deflationism with a restricted T-schema",
}.items()}
# Fitch's proof is valid (lean/Logic.lean), and no real holder rejects the inference itself.
UNNAMED = {frozenset({"KNOWABILITY"})}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
