"""Interlevel metaphysics cluster: which relation states how higher-level
facts depend on lower-level ones? Each candidate meets an objection:
supervenience is not asymmetric and does not explain; identity fails for
multiply realized properties; realization covers only functional roles;
a general grounding relation does no work that the specific relations
do not already do.

Shares atom Dp with mind.py (NOIDENTITY): if identity alone states the
dependence, mental properties are physical ones. Multiple realizability
is stated generally here.
Run: uv run interlevel.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


ATOMS = atoms("Vs", "Vd", "Vz", "Vn", "Ms", "Nz", "Dp")

AXIOMS = [
    Axiom("ONERELATION", "Some single relation, among supervenience, identity, realization and "
          "grounding, can state how higher-level facts depend on lower-level facts.",
          "Vs ∨ Vd ∨ Vz ∨ Vn", lambda w: w["Vs"] or w["Vd"] or w["Vz"] or w["Vn"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.ONERELATION"),
    Axiom("SUPERVENIENCEWEAK", "Supervenience alone cannot state that dependence: it is not "
          "asymmetric, it does not explain, and every necessary fact supervenes on every other "
          "fact.", "¬Vs", lambda w: not w["Vs"],
          sources="Kim 1993; Wilson 2005"),
    Axiom("IDENTITYREDUCES", "If identity alone states it, higher-level properties are lower-level "
          "properties, so no higher-level property is realized by different lower-level ones.",
          "Vd → ¬Ms", lambda w: not w["Vd"] or not w["Ms"]),
    Axiom("MULTIPLEREALIZATION", "Some higher-level properties, e.g. pain, are realized by "
          "different lower-level properties in different systems.", "Ms", lambda w: w["Ms"],
          sources="Putnam 1967; Fodor 1974"),
    Axiom("REALIZATIONROLES", "If realization alone states it, every higher-level property is a "
          "functional role, since only roles are realized.", "Vz → ¬Nz",
          lambda w: not w["Vz"] or not w["Nz"],
          sources="Kim 1998; Shoemaker 2007",
          proof="lean/AuditMetaphysics.lean: MetaAudit.REALIZATIONROLES"),
    Axiom("NONFUNCTIONAL", "Some higher-level properties, e.g. moral properties, are not "
          "functional roles.", "Nz", lambda w: w["Nz"]),
    Axiom("GROUNDINGIDLE", "A general relation of grounding does no work that identity, "
          "realization, part and whole and the other particular relations do not already do.",
          "¬Vn", lambda w: not w["Vn"],
          sources="Wilson 2014; Koslicki 2015"),
    Axiom("IDENTITYMIND", "If identity alone states that dependence, mental properties are "
          "physical properties.", "Vd → ¬Dp", lambda w: not w["Vd"] or not w["Dp"],
          sources="Smart 1959",
          proof="lean/AuditMetaphysics.lean: MetaAudit.IDENTITYMIND"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "ONERELATION": "pluralism: particular relations for particular cases, no single one (Wilson "
                   "2014)",
    "SUPERVENIENCEWEAK": "supervenience: higher-level facts depend on lower-level ones just in "
                         "that they supervene on them (Jackson 1998)",
    # Lewis 1980 accepts multiple realization and identifies pain locally (per kind or population).
    "IDENTITYREDUCES": "identity despite multiple realization (disjunctive or local properties; Lewis 1980; cf. Kim 1992)",
    "MULTIPLEREALIZATION": "identity: higher-level properties are lower-level properties (Smart 1959)",
    "REALIZATIONROLES": "realization of properties that are not functional roles",
    "NONFUNCTIONAL": "realization: every higher-level property is a functional role that lower-level "
                     "properties fill (Kim 1998; Shoemaker 2007)",
    "GROUNDINGIDLE": "grounding: a general relation of metaphysical dependence (Fine 2001; "
                     "Schaffer 2009; Rosen 2010)",
    "IDENTITYMIND": "identity for other levels, but not for the mind",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
