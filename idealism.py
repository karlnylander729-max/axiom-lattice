"""External world cluster: idealism, skepticism or realism. Encodes the veil
of perception: if we are directly conscious only of mind-dependent
objects, a mind-independent world is beyond our knowledge, so either we
lack that knowledge (skepticism), or objects are not mind-independent
(idealism), or the veil or the inference fails (realism). Idealism then
needs something to keep unperceived objects in existence.

Shares atom Kw (EXTKNOW) with epistemology and atom Sj (sense data) with
perception. Yp: some mind that is not a creature perceives what no
creature perceives; PERCEIVERISGOD (a premise) says that mind is God
(Yp → Y), so theistic idealism meets theology's arguments from evil; shares GODNONNAT
and NATONLY (atoms Y, Z) with theology and the hub.
Run: uv run idealism.py
"""
import epistemology
import theology
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

EXTKNOW = next(a for a in epistemology.AXIOMS if a.id == "EXTKNOW")
GODNONNAT = next(a for a in theology.AXIOMS if a.id == "GODNONNAT")

ATOMS = atoms("Kw", "Sj", "Oo", "Up", "Yp", "Y", "Z")

AXIOMS = [
    EXTKNOW,
    Axiom("VEILOFIDEAS", "In perception we are directly conscious only of mind-dependent objects: "
          "ideas or sense data.", "Sj", lambda w: w["Sj"],
          sources="Locke 1690, IV.i.1; Berkeley 1710"),
    Axiom("MINDINDEPENDENCE", "Ordinary physical objects exist independently of minds.", "Oo",
          lambda w: w["Oo"]),
    Axiom("VEILSKEPTIC", "If objects are mind-independent and we are directly conscious only of "
          "mind-dependent ones, we cannot know ordinary facts about objects: no inference from "
          "ideas to what lies beyond them gives knowledge.", "Oo ∧ Sj → ¬Kw",
          lambda w: not (w["Oo"] and w["Sj"]) or not w["Kw"],
          sources="Berkeley 1710, §18-20; Hume 1748, §12",
          proof="lean/AuditEpistemology.lean: AEKnow.VEILSKEPTIC"),
    Axiom("UNPERCEIVED", "Physical objects go on existing when no human or animal perceives them.",
          "Up", lambda w: w["Up"]),
    Axiom("PERCEIVEDBYGOD", "If objects are not mind-independent but exist when no creature "
          "perceives them, some mind that is not a creature perceives them.", "¬Oo ∧ Up → Yp",
          lambda w: w["Oo"] or not w["Up"] or w["Yp"],
          sources="Berkeley 1713",
          proof="lean/AuditEpistemology.lean: AEKnow.PERCEIVEDBYGOD"),
    Axiom("NOPERCEIVER", "No mind that is not a creature perceives the objects that no creature "
          "perceives.", "¬Yp",
          lambda w: not w["Yp"]),
    Axiom("PERCEIVERISGOD", "If a mind that is not a creature perceives every object that no "
          "creature perceives, that mind is God, so God exists: only an omniscient mind could "
          "perceive them all.", "Yp → Y",
          lambda w: not w["Yp"] or w["Y"],
          sources="Berkeley 1713",
          proof="lean/AuditEpistemology.lean: AEKnow.PERCEIVERISGOD"),
    GODNONNAT,
    NATONLY,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"EXTKNOW"}): "external-world skepticism: the veil hides the world",
    frozenset({"VEILOFIDEAS"}): "direct realism: we perceive objects themselves (Reid 1785; "
                                "disjunctivism: McDowell 1982)",
    frozenset({"VEILSKEPTIC"}): "indirect realism: we know the world by inference from our ideas "
                                "(Locke 1690; Russell 1912)",
    frozenset({"MINDINDEPENDENCE"}): "idealism: objects are collections of ideas (Berkeley 1710)",
}
MODIFIERS = {
    "UNPERCEIVED": "objects stop existing when no one perceives them",
    "PERCEIVEDBYGOD": "unperceived objects are possibilities of experience (phenomenalism: "
                      "Mill 1865)",
    "NOPERCEIVER": "a mind beyond all creatures perceives what no creature perceives (theistic "
                   "idealism: Berkeley 1713)",
    "PERCEIVERISGOD": "the perceiver of unperceived objects is not God",
    "GODNONNAT": "God is a natural being",
    "NATONLY": "non-natural facts exist: God is not a natural being",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: the two recognised forms of idealism.
CORES = {frozenset(k): v for k, v in [
    ({"MINDINDEPENDENCE", "NATONLY", "NOPERCEIVER"}, "theistic idealism (Berkeley 1710, 1713)"),
    ({"MINDINDEPENDENCE", "PERCEIVEDBYGOD"}, "phenomenalism (Mill 1865; Ayer 1940)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
