"""Metaontology cluster: are existence questions deep, easy or empty?
Encodes ontological realism (a privileged meaning of 'there exists'),
quantifier variance, easy ontology and the verificationist case for
anti-realism.

Shares atom Oc (composite objects) with composition: easy ontology
answers the special composition question at once. Run: uv run metaontology.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Hv", "Qv", "Ey", "Ev", "Oc")

AXIOMS = [
    Axiom("JOINTS", "One meaning of 'there exists' carves reality at its joints better than "
          "every other, so existence questions asked with it have true answers that do not "
          "depend on which language we choose to speak.", "Hv", lambda w: w["Hv"],
          sources="Sider 2009; Sider 2011; van Inwagen 2009"),
    Axiom("VARIANCE", "Many meanings of 'there exists' are equally good, and none is privileged; "
          "so which things exist depends on which of these languages we speak.", "Qv ∧ ¬Hv",
          lambda w: w["Qv"] and not w["Hv"],
          sources="Putnam 1987; Hirsch 2002; Hirsch 2011",
          proof="lean/AuditMetaphysics.lean: MetaAudit.VARIANCE"),
    Axiom("EASY", "Existence questions can be answered by trivial inferences from ordinary "
          "truths (there is a table, so there is an object), so their answers come from the rules "
          "of use of our terms and depend on our language.", "Ey ∧ ¬Hv",
          lambda w: w["Ey"] and not w["Hv"],
          sources="Thomasson 2015; Schiffer 2003",
          proof="lean/AuditMetaphysics.lean: MetaAudit.EASY"),
    Axiom("EASYCOMPOSITES", 'If existence questions can be answered by trivial inferences from ordinary truths, some composite objects exist.', "Ey → Oc", lambda w: not w["Ey"] or w["Oc"],
          sources="Thomasson 2007",
          proof="lean/AuditMetaphysics.lean: MetaAudit.EASYCOMPOSITES"),
    Axiom("UNOBSERVABLE", "No possible observation could tell us whether composite objects "
          "exist: the world looks the same either way.", "Ev", lambda w: w["Ev"],
          sources="Carnap 1950; Bennett 2009"),
    Axiom("VERIFICATION", "If so, questions such as whether composite objects exist have no "
          "true answers, deep or easy: none that holds whatever language we speak, and none "
          "that a trivial inference from ordinary truths gives.", "Ev → ¬Hv ∧ ¬Ey",
          lambda w: not w["Ev"] or (not w["Hv"] and not w["Ey"]),
          sources="Ayer 1936 (verificationism); not Carnap 1950, who keeps easy answers to "
                  "internal questions",
          proof="lean/AuditMetaphysics.lean: MetaAudit.VERIFICATION"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"VARIANCE", "EASY", "VERIFICATION"}): "heavyweight realism: existence questions "
        "are deep; observation cannot answer them, so theory choice must, or we may never know "
        "(theory choice: Sider 2011; van Inwagen 2009; epistemicism: Bennett 2009)",
    frozenset({"VARIANCE", "EASY", "UNOBSERVABLE"}): "heavyweight realism: existence questions "
        "are deep, and observation helps to answer them",
    frozenset({"JOINTS", "UNOBSERVABLE"}): "deflationary realism: existence questions have easy "
        "answers, fixed by our language and what we observe (Thomasson 2015; Hirsch 2011)",
    frozenset({"JOINTS", "VERIFICATION"}): "deflationary realism: existence questions have easy "
        "answers, though no observation could tell (internal questions: Carnap 1950)",
    frozenset({"JOINTS", "EASY"}): "anti-realism: existence questions have no true answers "
        "(Ayer 1936; cf. Chalmers 2009)",
}
MODIFIERS = {
    "EASYCOMPOSITES": "easy answers without composite objects",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
