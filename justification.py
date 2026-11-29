"""Epistemic justification cluster: access internalism vs reliabilism.

Shares atom Hr with regress (reliabilism denies that justification needs
reasons the subject has) and atom Ij with induction (a reliabilist
justification of induction). Run: uv run justification.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ji", "Rl", "Nd", "Cv", "Yc", "Hr", "Ij")

AXIOMS = [
    Axiom("ACCESSJ", "Whether a belief is justified depends only on what the subject can know "
          "by reflection.", "Ji", lambda w: w["Ji"],
          sources="Chisholm 1966; BonJour 1985"),
    Axiom("RELIABILISM", "That a reliable process produced a belief is what mainly makes it "
          "justified.",
          "Rl", lambda w: w["Rl"],
          sources="Goldman 1979"),
    Axiom("RIVALJ", "Reflection alone cannot tell whether a process is reliable, so the two "
          "views compete.", "¬(Ji ∧ Rl)", lambda w: not (w["Ji"] and w["Rl"]),
          proof="lean/AuditEpistemology.lean: AEKnow.RIVALJ"),
    Axiom("NEWDEMON", "A victim of a deceiving demon, with experiences just like ours, has "
          "beliefs as justified as ours (new evil demon).", "Nd", lambda w: w["Nd"],
          sources="Lehrer & Cohen 1983; Cohen 1984"),
    Axiom("DEMONREL", "If reliabilism is true, the victim's beliefs are not justified, since "
          "unreliable processes produced them.", "Rl → ¬Nd",
          lambda w: not w["Rl"] or not w["Nd"],
          sources="Cohen 1984",
          proof="lean/AuditEpistemology.lean: AEKnow.DEMONREL"),
    Axiom("CLAIRVOYANT", "A reliable clairvoyant with no reason to trust that ability does not "
          "have justified beliefs from it.", "Cv", lambda w: w["Cv"],
          sources="BonJour 1980"),
    Axiom("CLAIRVOYREL", "If reliabilism is true, a reliable process is enough for justification, "
          "so the clairvoyant's beliefs are justified.",
          "Rl → ¬Cv", lambda w: not w["Rl"] or not w["Cv"],
          sources="BonJour 1980",
          proof="lean/AuditEpistemology.lean: AEKnow.CLAIRVOYREL"),
    Axiom("KIDSJUST", "Young children and animals have justified beliefs.", "Yc",
          lambda w: w["Yc"]),
    Axiom("ACCESSKIDS", "If justification depends only on what reflection can tell, beings "
          "unable to reflect have no justified beliefs.", "Ji → ¬Yc",
          lambda w: not w["Ji"] or not w["Yc"],
          proof="lean/AuditEpistemology.lean: AEKnow.ACCESSKIDS"),
    Axiom("RELNOREASON", "If reliabilism is true, a belief can be justified without the subject "
          "having a reason for it.", "Rl → ¬Hr", lambda w: not w["Rl"] or not w["Hr"],
          sources="Armstrong 1973; Goldman 1979",
          proof="lean/AuditEpistemology.lean: AEKnow.RELNOREASON"),
    Axiom("RELINDUCT", "Inductive inference is reliable, so if reliabilism is true, it is "
          "justified.", "Rl → Ij", lambda w: not w["Rl"] or w["Ij"],
          sources="van Cleve 1984",
          proof="lean/AuditEpistemology.lean: AEKnow.RELINDUCT"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"RELIABILISM"}): "access internalism",
    frozenset({"ACCESSJ"}): "reliabilism: externalism about justification",
    frozenset({"ACCESSJ", "RELIABILISM"}): "neither access nor reliability, e.g. mentalism "
                                          "(Conee & Feldman 2004)",
    frozenset({"RIVALJ"}): "access internalism plus reliabilism: reliability that reflection "
                           "can tell",
}
MODIFIERS = {
    "NEWDEMON": "the deceived victim is not justified",
    "DEMONREL": "reliability in our world counts, not in the victim's (Goldman 1986)",
    "CLAIRVOYANT": "the reliable clairvoyant is justified",
    "CLAIRVOYREL": "a no-defeater condition (Goldman 1979)",
    "KIDSJUST": "young children and animals lack justified beliefs",
    "ACCESSKIDS": "a weak access condition that young children meet",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: refined forms of reliabilism, and access internalism.
CORES = {frozenset(k): v for k, v in [
    ({"ACCESSJ", "CLAIRVOYREL"}, "reliabilism with a no-defeater condition (Goldman 1979)"),
    ({"ACCESSJ", "DEMONREL"}, "normal-worlds reliabilism (Goldman 1986)"),
    ({"RELIABILISM", "ACCESSKIDS"}, "access internalism (Chisholm 1977; BonJour 1985)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
