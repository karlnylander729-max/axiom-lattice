"""Ideal and non-ideal theory cluster: must a theory of a perfectly just
society come first? Encodes the comparative challenge, the ideology
critique and the feasibility constraint.

Imports OIC (atom Oi) from ought implies can: the feasibility constraint
is ought-implies-can applied to principles of justice. Run: uv run ideal.py
"""
import ought_can
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

OIC = next(a for a in ought_can.AXIOMS if a.id == "OIC")

ATOMS = atoms("Iq", "Jc", "Fq", "Oi")

AXIOMS = [
    Axiom("IDEALFIRST", "To choose a path of reform toward a more just society, we first need to "
          "know what a perfectly just society is like (ideal theory comes first).", "Iq",
          lambda w: w["Iq"],
          sources="Rawls 1971; Simmons 2010"),
    Axiom("COMPARATIVE", "We can judge which of two societies is more just without knowing what "
          "a perfectly just society is like.", "Jc", lambda w: w["Jc"],
          sources="Sen 2006; Sen 2009"),
    # Independent: Sen 2009 holds it, Simmons 2010 denies it (choosing a path of reform needs
    # the ideal, comparing two societies does not).
    Axiom("NEEDIDEAL", "If ideal theory comes first, judging which of two societies is more just "
          "also needs the ideal.",
          "Iq → ¬Jc", lambda w: not w["Iq"] or not w["Jc"],
          sources="Sen 2009",
          proof="lean/AuditSocial.lean: Ideal.NEEDIDEAL"),
    Axiom("IDEOLOGY", "Ideal theory assumes away oppression and its history, so it hides the "
          "injustices that matter most now and cannot come first.", "¬Iq",
          lambda w: not w["Iq"],
          sources="Mills 2005"),
    Axiom("COMPLIANCE", "Ideal theory assumes that everyone will comply with its principles. "
          "People as they are will not, so if principles of justice must be achievable by "
          "people as they are, ideal theory cannot come first.", "Fq → ¬Iq",
          lambda w: not w["Fq"] or not w["Iq"],
          sources="Farrelly 2007",
          proof="lean/AuditSocial.lean: Ideal.COMPLIANCE"),
    Axiom("OICFEASIBLE", "If ought implies can, principles of justice must be achievable by "
          "people as they are (feasibility constraint).", "Oi → Fq",
          lambda w: not w["Oi"] or w["Fq"],
          proof="lean/AuditSocial.lean: Ideal.OICFEASIBLE"),
    OIC,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"IDEALFIRST"}): "non-ideal theory: start from present injustice (Sen 2009; "
                               "Mills 2005; Farrelly 2007)",
    frozenset({"IDEOLOGY"}): "ideal theory comes first: it sets the standard for correcting "
                             "oppression (Rawls 1971; Simmons 2010; Shelby 2016)",
}
MODIFIERS = {
    "NEEDIDEAL": "comparisons need no ideal, but choosing a path of reform does (Simmons 2010)",
    "COMPARATIVE": "comparisons of justice need the ideal",
    "OICFEASIBLE": "principles of justice are not directives, so they need not be achievable "
                   "(Cohen 2003; Cohen 2008)",
    "COMPLIANCE": "that people will not comply does not show that they cannot (Estlund 2020)",
    "OIC": "ought does not imply can",
}
NAME = namer(LABELS, MODIFIERS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"IDEOLOGY"}, "ideal theory comes first: it sets the standard for correcting oppression "
                   "(Rawls 1971; Simmons 2010; Shelby 2016)"),
    # Sen 2009 reads Rawls 1971 as "transcendental": comparisons need the ideal.
    ({"IDEOLOGY", "COMPARATIVE"}, "ideal theory comes first: comparisons of justice need the ideal "
                                  "(transcendental institutionalism: see Rawls 1971)"),
    ({"NEEDIDEAL"}, "comparisons need no ideal, but choosing a path of reform does "
                    "(Simmons 2010)"),
    ({"OICFEASIBLE"}, "principles of justice are not directives, so they need not be achievable "
                      "(Cohen 2003; Cohen 2008)"),
    ({"COMPLIANCE"}, "that people will not comply does not show that they cannot (Estlund 2020)"),
    ({"OIC"}, "ought does not imply can (Sinnott-Armstrong 1984; Graham 2011)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
