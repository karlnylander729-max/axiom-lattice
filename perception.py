"""Perceptual experience cluster: the argument from hallucination and the
transparency argument. Encodes disjunctivism (naive realism), sense-datum
theory, representationalism and qualia theory.

Shares atom Q with mind (QUALIA): the inverted spectrum presupposes
phenomenal consciousness, so illusionism must deny it.
Run: uv run perception.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Hn", "Ck", "Nk", "Pm", "Sj", "Tx", "Rh", "Iv", "Q")

AXIOMS = [
    Axiom("HALLUCINATION", "Some hallucination is, for its subject, indistinguishable from a "
          "veridical perception.", "Hn", lambda w: w["Hn"],
          sources="Robinson 1994"),
    Axiom("COMMONFACTOR", "If so, the perception and the hallucination are experiences of one "
          "fundamental kind.", "Hn → Ck", lambda w: not w["Hn"] or w["Ck"],
          sources="Robinson 1994; denied by Hinton 1967 and Martin 2004",
          proof="lean/AuditMind.lean: PerceptAudit.COMMONFACTOR"),
    Axiom("NAIVEREALISM", "In veridical perception, the perceived objects themselves partly make "
          "up the experience.", "Nk", lambda w: w["Nk"],
          sources="Campbell 2002; Martin 2004; Brewer 2011"),
    Axiom("NAIVEDISJUNCTION", "If perceived objects partly make up a perception, a hallucination, "
          "which lacks them, is an experience of another kind.", "Nk → ¬Ck",
          lambda w: not w["Nk"] or not w["Ck"],
          sources="Martin 2004",
          proof="lean/AuditMind.lean: PerceptAudit.NAIVEDISJUNCTION"),
    Axiom("PHENOMENALPRINCIPLE", "If something appears to have sensible qualities, something the "
          "subject is conscious of has them.", "Pm", lambda w: w["Pm"],
          sources="Broad 1923; Robinson 1994"),
    Axiom("FROMHALLUCINATION", "In a hallucination nothing ordinary has the qualities that "
          "appear, so by the phenomenal principle a mind-dependent object has them; by the common "
          "factor, the same holds in veridical perception.", "Pm ∧ Hn ∧ Ck → Sj",
          lambda w: not (w["Pm"] and w["Hn"] and w["Ck"]) or w["Sj"],
          sources="Ayer 1940; Robinson 1994",
          proof="lean/AuditMind.lean: PerceptAudit.FROMHALLUCINATION"),
    Axiom("NOSENSEDATA", 'In some perceptual experiences, what we are directly conscious of is not a mind-dependent object (a sense datum).', "¬Sj", lambda w: not w["Sj"]),
    Axiom("NAIVENOSENSEDATA", "If perceived objects partly make up veridical perception, then in "
          "that perception we are directly conscious of them, not of sense data.", "Nk → ¬Sj",
          lambda w: not w["Nk"] or not w["Sj"],
          sources="Martin 2004",
          proof="lean/Experience.lean: Perception.NAIVENOSENSEDATA"),
    Axiom("TRANSPARENCY", "On introspection, an experience shows only the qualities its objects "
          "appear to have.", "Tx", lambda w: w["Tx"],
          sources="Harman 1990; Tye 1995"),
    Axiom("TRANSPARENTCONTENT", "If experience is transparent, its phenomenal character is fixed "
          "by what it represents.", "Tx → Rh", lambda w: not w["Tx"] or w["Rh"],
          sources="Harman 1990; Tye 2000",
          proof="lean/AuditMind.lean: TranspAudit.TRANSPARENTCONTENT"),
    Axiom("INVERTEDSPECTRUM", "Two experiences could represent exactly the same things and yet "
          "differ in phenomenal character.", "Iv", lambda w: w["Iv"],
          sources="Shoemaker 1982; Block 1990"),
    Axiom("INVERTEDQUALIA", "If so, phenomenal character is not fixed by what experience "
          "represents.", "Iv → ¬Rh", lambda w: not w["Iv"] or not w["Rh"],
          proof="lean/Experience.lean: Qualia.INVERTEDQUALIA"),
    Axiom("INVERTEDNEEDSQ", "If two experiences could differ in phenomenal character, phenomenal "
          "consciousness exists.", "Iv → Q", lambda w: not w["Iv"] or w["Q"]),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"COMMONFACTOR"}): "disjunctivism: perception and hallucination differ in kind "
                                 "(Hinton 1967; Snowdon 1980; McDowell 1982; Martin 2004)",
    frozenset({"HALLUCINATION"}): "no hallucination is truly indistinguishable from perception",
    frozenset({"NAIVEDISJUNCTION"}): "naive realism with a common kind of experience",
    frozenset({"NAIVEREALISM", "NOSENSEDATA"}): "sense-datum theory (Russell 1912; Jackson "
                                                "1977; Robinson 1994)",
    frozenset({"NAIVEREALISM", "FROMHALLUCINATION"}): "the qualities that appear in hallucination "
                                                      "belong to nothing mind-dependent, e.g. "
                                                      "uninstantiated properties (Johnston 2004)",
    frozenset({"NAIVEREALISM", "PHENOMENALPRINCIPLE", "INVERTEDSPECTRUM"}):
        "representationalism: phenomenal character is fixed by content (Harman 1990; Tye 1995; "
        "Dretske 1995)",
    frozenset({"NAIVEREALISM", "PHENOMENALPRINCIPLE", "INVERTEDQUALIA"}):
        "representationalism: inverted experiences differ in what they represent",
    frozenset({"NAIVEREALISM", "PHENOMENALPRINCIPLE", "TRANSPARENCY"}):
        "qualia theory: experiences have qualities beyond their content (Peacocke 1983; Block "
        "1990)",
    frozenset({"NAIVEREALISM", "PHENOMENALPRINCIPLE", "TRANSPARENTCONTENT"}):
        "qualia theory that accepts transparency",
}
MODIFIERS = {
    "PHENOMENALPRINCIPLE": "no phenomenal principle",
    "NOSENSEDATA": "with sense data",
    "NAIVENOSENSEDATA": "perceived objects and sense data both make up perception",
    "FROMHALLUCINATION": "hallucinated qualities belong to nothing mind-dependent",
    "TRANSPARENCY": "experience is not transparent",
    "TRANSPARENTCONTENT": "transparency without representationalism",
    "INVERTEDSPECTRUM": "no inverted spectrum",
    "INVERTEDQUALIA": "inverted experiences differ in what they represent",
    "INVERTEDNEEDSQ": "an inverted spectrum without phenomenal consciousness",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop: what perception is, then phenomenal character.
CORES = {frozenset(k): v for k, v in [
    ({"COMMONFACTOR"}, LABELS[frozenset({"COMMONFACTOR"})]),
    ({"NAIVEREALISM", "NOSENSEDATA"}, LABELS[frozenset({"NAIVEREALISM", "NOSENSEDATA"})]),
    ({"NAIVEREALISM", "FROMHALLUCINATION"}, LABELS[frozenset({"NAIVEREALISM", "FROMHALLUCINATION"})]),
    ({"INVERTEDSPECTRUM"}, "representationalism: phenomenal character is fixed by content (Harman 1990; "
                           "Tye 1995; Dretske 1995)"),
    ({"INVERTEDQUALIA"}, "representationalism: inverted experiences differ in what they represent"),
    ({"TRANSPARENCY"}, "qualia theory: experiences have qualities beyond their content (Peacocke "
                       "1983; Block 1990)"),
    ({"TRANSPARENTCONTENT"}, "qualia theory that accepts transparency"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
