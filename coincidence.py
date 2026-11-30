"""Coincidence cluster: the statue and the lump of clay. Are they one
object or two? Encodes the argument from a modal difference and the
indiscernibility of identicals, counterpart theory's reply, and the
objection to two objects made of the same matter in one place.

Imports COUNTERPARTNOTSELF and DERE (atoms Wb, Hu) from modality; shares
atom Oc (composite objects) with composition, and atom Tp (temporal
parts) with persistence: on perdurance, the statue and the lump are two
worms that share their present temporal parts.
Run: uv run coincidence.py
"""
import modality
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

COUNTERPARTNOTSELF = next(a for a in modality.AXIOMS if a.id == "COUNTERPARTNOTSELF")
DERE = next(a for a in modality.AXIOMS if a.id == "DERE")

ATOMS = atoms("Se", "St", "Sm", "Oc", "Wb", "Hu", "Tp")

AXIOMS = [
    Axiom("STATUELUMP", "The statue and the lump of clay both exist.", "Se", lambda w: w["Se"]),
    Axiom("STATUECOMPOSITE", "If so, some composite objects exist.", "Se → Oc",
          lambda w: not w["Se"] or w["Oc"],
          proof="lean/Metaphysics.lean: Mereology.STATUECOMPOSITE"),
    Axiom("MODALDIFFERENCE", "The lump of clay could survive being squashed into a ball, but the "
          "statue could not.", "Sm", lambda w: w["Sm"],
          sources="Gibbard 1975; Wiggins 1968"),
    Axiom("MODALINDISCERNIBLE", 'If the statue and the lump of clay are one and the same object, and the lump could survive being squashed into a ball but the statue could not, then individuals exist in only one world and have counterparts in others.', "St ∧ Sm → Wb",
          lambda w: not (w["St"] and w["Sm"]) or w["Wb"],
          sources="Lewis 1971; Lewis 1986, sec. 4.5",
          proof="lean/AuditMetaphysics.lean: MetaAudit.MODALINDISCERNIBLE"),
    COUNTERPARTNOTSELF,
    DERE,
    Axiom("NOCOINCIDENCE", "If the statue and the lump both exist, they are not two objects: "
          "two distinct material objects cannot be made of the same clay in the same place at "
          "once, since nothing could ground their different modal properties.", "Se → St",
          lambda w: not w["Se"] or w["St"],
          sources="Zimmerman 1995; Burke 1992; Olson 2001; grounding problem named in Bennett 2004, who resists it",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOCOINCIDENCE"),
    Axiom("OVERLAPPINGWORMS", "If objects persist by having temporal parts, the statue and the "
          "lump, if both exist, are two objects: the lump existed before the statue, so they are "
          "two worms that share their present temporal parts, as two roads share a stretch.",
          "Tp ∧ Se → ¬St", lambda w: not (w["Tp"] and w["Se"]) or not w["St"],
          sources="Heller 1990; Lewis 1986, sec. 4.4-4.5 (worm theory, not Sider's stage view)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.OVERLAPPINGWORMS"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "STATUELUMP": "eliminativism: the statue or the lump does not exist (van Inwagen 1990; "
                  "Merricks 2001)",
    "STATUECOMPOSITE": "statue and lump without composite objects",
    "MODALDIFFERENCE": "monism: one object, which could not survive squashing (dominant kinds: "
                       "Burke 1994)",
    "MODALINDISCERNIBLE": "monism: the indiscernibility of identicals fails for modal properties "
                          "(one object, but 'could survive squashing' is true of it as lump and "
                          "false of it as statue)",
    "COUNTERPARTNOTSELF": "monism by counterpart theory: modal predicates differ with the "
                          "description (Lewis 1971)",
    "DERE": "monism, with de re modality not about the object itself (sortal-relative "
            "modality: Gibbard 1975)",
    "NOCOINCIDENCE": "pluralism: two objects in one place, the statue made of the lump, or, "
                     "given temporal parts, two worms that share their present stage "
                     "(constitution view: Wiggins 1968; Baker 2000; Fine 2003; Thomson 1998; "
                     "overlapping worms: Lewis 1986)",
    "OVERLAPPINGWORMS": "perdurance with one object: the statue and the lump are one worm",
}.items()}
NAME = namer(LABELS)
# Few defend denying the indiscernibility of identicals for modal properties: a label, not a view.
UNNAMED = {frozenset({"MODALINDISCERNIBLE"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
