"""Human genetic engineering cluster: therapy, enhancement, giftedness and
procreative beneficence.

Shares atom Wc (choosing the worse-off child is wrong) with population
ethics. Run: uv run enhancement.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gt", "Ge", "Te", "Bn", "Wc", "Gf", "Dz", "Eg")

AXIOMS = [
    Axiom("THERAPY", "Genetic therapy is permissible.", "Gt", lambda w: w["Gt"]),
    Axiom("NOLINE", "If genetic therapy is permissible and no principled moral distinction "
          "separates it from enhancement, genetic enhancement is permissible too.",
          "Gt ∧ ¬Te → Ge", lambda w: not (w["Gt"] and not w["Te"]) or w["Ge"],
          proof="lean/AuditEthics.lean: EthCore.NOLINE"),
    Axiom("NOPRINCIPLEDLINE", "No principled moral distinction separates genetic therapy from "
          "genetic enhancement.", "¬Te", lambda w: not w["Te"],
          sources="Harris 2007"),
    Axiom("BENEFICENCE", "Parents ought to choose, of the children they could have, the one "
          "expected to have the best life (procreative beneficence).", "Bn", lambda w: w["Bn"],
          sources="Savulescu 2001"),
    Axiom("BENEFICENCEENH", "If so, parents may, and ought to, use genetic enhancement to give "
          "their child the best life.", "Bn → Ge", lambda w: not w["Bn"] or w["Ge"],
          sources="Savulescu 2005; bridge: procreative beneficence concerns which child to "
                  "have, and extending it to enhancement is a further step",
          proof="lean/AuditEthics.lean: EthCore.BENEFICENCEENH"),
    Axiom("BENEFICENCEWC", "If so, choosing to conceive a worse-off child instead of a "
          "better-off one is wrong.", "Bn → Wc", lambda w: not w["Bn"] or w["Wc"],
          proof="lean/AuditEthics.lean: EthCore.BENEFICENCEWC"),
    Axiom("GIFTEDNESS", "We ought to accept our children as gifts, and not seek mastery over "
          "their traits.", "Gf", lambda w: w["Gf"],
          sources="Sandel 2004; Sandel 2007"),
    Axiom("GIFTNOENHANCE", "Genetic enhancement seeks such mastery, so it is not permissible.",
          "Gf → ¬Ge", lambda w: not w["Gf"] or not w["Ge"],
          sources="Sandel 2007",
          proof="lean/AuditEthics.lean: EthCore.GIFTNOENHANCE"),
    Axiom("AUTHORSHIP", "When parents choose a child's genes, the child cannot question or undo "
          "the plans they fixed in its genes as it can question and undo plans made in its "
          "upbringing.", "Dz", lambda w: w["Dz"],
          sources="Habermas 2003"),
    Axiom("AUTHORNOENH", "If so, genetic enhancement wrongs the child, so it is not "
          "permissible.", "Dz → ¬Ge", lambda w: not w["Dz"] or not w["Ge"],
          sources="Habermas 2003",
          proof="lean/AuditEthics.lean: EthCore.AUTHORNOENH"),
    Axiom("EDUCATIONPARITY", "Genetic enhancement does not differ morally from improving "
          "children through education and training.", "Eg", lambda w: w["Eg"],
          sources="Agar 2004; Harris 2007"),
    Axiom("PARITYENH", "Improving children through education is permissible, so if genetic "
          "enhancement does not differ from it, it is permissible too.", "Eg → Ge",
          lambda w: not w["Eg"] or w["Ge"],
          sources="Agar 2004",
          proof="lean/AuditEthics.lean: EthCore.PARITYENH"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "THERAPY": "even genetic therapy is impermissible",
    "NOLINE": "therapy and enhancement stand or fall apart",
    "NOPRINCIPLEDLINE": "a principled line between therapy and enhancement (Sandel 2007)",
    "BENEFICENCE": "no duty to have the best child",
    "BENEFICENCEENH": "best children, but not by enhancement",
    "BENEFICENCEWC": "procreative beneficence without the worse-off child verdict",
    "GIFTEDNESS": "no ethic of giftedness",
    "GIFTNOENHANCE": "giftedness allows enhancement",
    "AUTHORSHIP": "a child can question or undo plans fixed in its genes as much as plans made in its upbringing",
    "AUTHORNOENH": "plans fixed in a child's genes are no bar to enhancement",
    "EDUCATIONPARITY": "genetic enhancement differs from education",
    "PARITYENH": "intensive education wrongs children too (Sandel 2007)",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"AUTHORSHIP", "GIFTEDNESS"}, "procreative beneficence, extended to enhancement "
                                   "(Savulescu 2001; Savulescu 2005)"),
    ({"BENEFICENCE", "PARITYENH"}, "the ethic of giftedness (Sandel 2004; Sandel 2007)"),
    ({"NOPRINCIPLEDLINE"}, "a principled line between therapy and enhancement (Sandel 2007)"),
    ({"BENEFICENCE", "EDUCATIONPARITY", "NOPRINCIPLEDLINE"}, "the argument from authorship "
                                                             "(Habermas 2003)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
