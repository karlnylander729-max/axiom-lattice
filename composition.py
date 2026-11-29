"""Composition cluster: the special composition question.

Shares ANIMAL (atom Ab) with personal identity. Run: uv run composition.py
"""
import identity
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ANIMAL = next(a for a in identity.AXIOMS if a.id == "ANIMAL")

ATOMS = atoms("Oc", "Rs", "Ve", "Ab")

AXIOMS = [
    Axiom("COMPOSITES", "Some composite objects exist.", "Oc", lambda w: w["Oc"]),
    Axiom("RESTRICTED", "Arbitrary sums (my nose + the Eiffel Tower) do not exist.", "Rs",
          lambda w: w["Rs"]),
    Axiom("VAGUECOMP", "If composition is restricted but happens, it must sometimes be vague.",
          "Rs ∧ Oc → Ve", lambda w: not (w["Rs"] and w["Oc"]) or w["Ve"],
          sources="Lewis 1986; Sider 2001",
          proof="lean/AuditMetaphysics.lean: MetaAudit.VAGUECOMP"),
    Axiom("NOVAGUE", "Composition, and so existence, cannot be vague.", "¬Ve", lambda w: not w["Ve"]),
    Axiom("ANIMALCOMP", "If we are animals, composite objects exist.", "Ab → Oc",
          lambda w: not w["Ab"] or w["Oc"],
          proof="lean/Metaphysics.lean: Mereology.ANIMALCOMP"),
    ANIMAL,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "COMPOSITES": "mereological nihilism (Unger 1979; Rosen & Dorr 2002; Sider 2013)",
    "RESTRICTED": "universalism (Lewis 1986; Sider 2001)",
    "VAGUECOMP": "sharp restricted composition (brutal composition: Markosian 1998)",
    "NOVAGUE": "vague composition (van Inwagen 1990)",
    "ANIMALCOMP": "animals without composites",
    "ANIMAL": "we are not animals",
}.items()}
NAME = namer(LABELS)

# Nihilists deny that we are animals (animals would be composites). Nihilism that keeps us
# animals (dropping ANIMALCOMP) has no familiar holder and stays unnamed.
CORES = {frozenset(k): v for k, v in [
    ({"COMPOSITES", "ANIMAL"}, "mereological nihilism (Unger 1979; Rosen & Dorr 2002; Sider 2013)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
